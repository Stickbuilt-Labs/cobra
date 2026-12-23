"""Review a pinned synthetic package before loading it or running a bounded test."""

import argparse
import base64
import binascii
from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import selectors
import shutil
import signal
import subprocess
from tempfile import TemporaryDirectory
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
spec = importlib.util.spec_from_file_location("cobra_package_manifest", HERE.parent / "manifest/validate.py")
manifest_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manifest_module)
load = manifest_module.load
InputError = manifest_module.InputError
BASE = "bcfd99140b64e05f833dc2b0a46253d2248c2a7c"
SKILL = ROOT / "skills/verification-before-completion/SKILL.md"
NAME = "standardagent-cobra-analyst"
DEPENDENCIES = {"node_modules/@standardagents/spec", "node_modules/zod"}
CAPABILITY = "example://capabilities/analyze-provided-observations@1"
PERMISSION = "example://grants/analyze-provided-observations@1"
TIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)$")
INSTALL_HOOKS = {"preinstall", "install", "postinstall", "prepare"}


class PackageError(ValueError):
    """A fixed diagnostic code without source values or paths."""


def require(condition, code):
    if not condition:
        raise PackageError(code)


def digest(value):
    try:
        return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                 allow_nan=False).encode("utf-8")).hexdigest()
    except (ValueError, TypeError, OverflowError, RecursionError, UnicodeError):
        raise PackageError("invalid_json_value") from None


def _keys(value, keys, code):
    require(isinstance(value, dict) and set(value) == set(keys), code)


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _integrity(value):
    if not isinstance(value, str) or not value.startswith("sha512-"):
        return False
    try:
        payload = value.removeprefix("sha512-")
        decoded = base64.b64decode(payload, validate=True)
        return len(decoded) == 64 and base64.b64encode(decoded).decode("ascii") == payload
    except (ValueError, binascii.Error):
        return False


def _json(data):
    try:
        return json.loads(data, object_pairs_hook=manifest_module._pairs,
                          parse_constant=manifest_module._constant,
                          parse_float=manifest_module._float)
    except (ValueError, UnicodeError, RecursionError):
        raise PackageError("invalid_json") from None


def _time(value):
    require(isinstance(value, str) and TIME.fullmatch(value) is not None, "invalid_time")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise PackageError("invalid_time") from None


def _files(root, *, skip_modules=False):
    """Read bytes once; reject symlinks, special files and excessive snapshots."""
    root = Path(root)
    require(root.is_dir() and not root.is_symlink(), "missing_or_unsafe_package")
    result = {}
    size = 0

    def walk(folder):
        nonlocal size
        try:
            entries = sorted(folder.iterdir())
            for path in entries:
                require(not path.is_symlink(), "symlink_not_supported")
                if skip_modules and path == root / "node_modules":
                    require(path.is_dir(), "invalid_dependency_directory")
                    continue
                if path.is_dir():
                    walk(path)
                else:
                    require(path.is_file(), "special_file_not_supported")
                    require(path.stat().st_size <= 16 * 1024 * 1024, "snapshot_too_large")
                    data = path.read_bytes()
                    size += len(data)
                    require(size <= 64 * 1024 * 1024 and len(result) < 10000, "snapshot_too_large")
                    result[path.relative_to(root).as_posix()] = data
        except OSError:
            raise PackageError("unreadable_package") from None
    walk(root)
    return result


def _hashes(files):
    return {path: sha256(data).hexdigest() for path, data in sorted(files.items())}


def _capture(root):
    root = Path(root)
    source = _files(root, skip_modules=True)
    require(set(source) == {"package.json", "package-lock.json", "index.js", "index.d.ts"},
            "incomplete_or_unsupported_package")
    modules = root / "node_modules"
    require(modules.is_dir() and not modules.is_symlink(), "dependencies_not_installed")
    # Inspect the whole installed tree for symlinks and unreviewed extra packages.
    # npm's generated hidden lock is metadata, not an executable dependency.
    installed = _files(modules)
    allowed = ("@standardagents/spec/", "zod/")
    require(all(path == ".package-lock.json" or path.startswith(allowed) for path in installed),
            "unexpected_installed_dependency")
    require(all("node_modules" not in Path(path).parts for path in installed),
            "unexpected_nested_dependency")
    dependency_files = {}
    for package in sorted(DEPENDENCIES):
        prefix = package.removeprefix("node_modules/") + "/"
        files = {path[len(prefix):]: data for path, data in installed.items() if path.startswith(prefix)}
        require("package.json" in files, "dependency_missing")
        dependency_files[package] = files
    try:
        require(not (HERE / "worker.mjs").is_symlink() and not SKILL.is_symlink(), "unsafe_reference")
        adapter, skill = (HERE / "worker.mjs").read_bytes(), SKILL.read_bytes()
    except OSError:
        raise PackageError("missing_reference") from None
    return {"source": source, "dependencies": dependency_files, "adapter": adapter, "skill": skill}


def _inventory(snapshot):
    return {
        "source_sha256": _hashes(snapshot["source"]),
        "dependency_sha256": {path: digest(_hashes(files))
                              for path, files in snapshot["dependencies"].items()},
        "adapter_sha256": sha256(snapshot["adapter"]).hexdigest(),
        "skill_sha256": sha256(snapshot["skill"]).hexdigest(),
    }


def inventory(root):
    """Return unapproved content hashes for inspection; do not authorize or import."""
    return _inventory(_capture(root))


def _metadata(snapshot):
    package = _json(snapshot["source"]["package.json"])
    allowed = {"name", "version", "private", "description", "license", "type", "main", "types",
               "exports", "files", "keywords", "standardagent", "engines", "dependencies"}
    _keys(package, allowed, "unsupported_package_metadata")
    require(package["name"] == NAME and package["version"] == "1.0.0"
            and package["private"] is True and package["type"] == "module",
            "unsupported_package_identity")
    require(package["main"] == "./index.js" and package["types"] == "./index.d.ts"
            and package["exports"] == {".": {"types": "./index.d.ts", "import": "./index.js"}}
            and package["files"] == ["index.js", "index.d.ts"], "unsupported_package_entrypoint")
    require(package["keywords"] == ["standardagent"]
            and package["standardagent"] == {"entryAgents": ["cobra_analyst"]},
            "unsupported_composition_features")
    require(package["dependencies"] == {"@standardagents/spec": "0.46.0"}, "unpinned_or_unsupported_dependency")
    require(package["engines"] == {"node": ">=24.0.0 <25.0.0"}, "unsupported_native_requirement")
    lock = _json(snapshot["source"]["package-lock.json"])
    require(isinstance(lock, dict) and type(lock.get("lockfileVersion")) is int
            and lock["lockfileVersion"] == 3 and lock.get("name") == NAME
            and lock.get("version") == package["version"], "invalid_lockfile")
    packages = lock.get("packages")
    require(isinstance(packages, dict) and set(packages) == {""} | DEPENDENCIES, "unsupported_dependency_graph")
    require(isinstance(packages[""], dict)
            and packages[""].get("dependencies") == package["dependencies"]
            and packages[""].get("engines") == package["engines"], "package_lock_mismatch")
    for path in sorted(DEPENDENCIES):
        entry = packages[path]
        require(isinstance(entry, dict) and not any(entry.get(key) for key in (
            "link", "dev", "optional", "hasInstallScript")), "unsafe_dependency_record")
        version = entry.get("version")
        require(isinstance(version, str) and re.fullmatch(r"\d+\.\d+\.\d+", version), "invalid_dependency_version")
        name = path.removeprefix("node_modules/")
        stem = name.split("/")[-1]
        require(entry.get("resolved") == f"https://registry.npmjs.org/{name}/-/{stem}-{version}.tgz"
                and _integrity(entry.get("integrity")),
                "unapproved_dependency_source")
        metadata = _json(snapshot["dependencies"][path]["package.json"])
        require(isinstance(metadata, dict) and metadata.get("name") == name and metadata.get("version") == version,
                "installed_dependency_version_mismatch")
        require(isinstance(metadata.get("scripts", {}), dict)
                and not INSTALL_HOOKS.intersection(metadata.get("scripts", {}))
                and not metadata.get("bin"), "unsafe_dependency_lifecycle")
        require(not any(metadata.get(key) or entry.get(key) for key in (
            "optionalDependencies", "peerDependencies", "peerDependenciesMeta",
            "bundledDependencies", "bundleDependencies")), "unsupported_dependency_graph")
        require(not metadata.get("gypfile")
                and not any(Path(name).name == "binding.gyp" or name.endswith(".node")
                            for name in snapshot["dependencies"][path]),
                "unsupported_native_requirement")
        require(metadata.get("dependencies", {}) == entry.get("dependencies", {}), "dependency_lock_mismatch")
    require(packages["node_modules/@standardagents/spec"]["version"] == "0.46.0", "unsupported_sdk")
    require(packages["node_modules/@standardagents/spec"].get("dependencies") == {"zod": "^4.0.0"}
            and not packages["node_modules/zod"].get("dependencies"), "unsupported_dependency_graph")
    return package


def _current_review(review, now):
    current = datetime.now(timezone.utc) if now is None else now
    require(isinstance(current, datetime) and current.tzinfo is not None
            and current.utcoffset() is not None, "invalid_clock")
    start, end = _time(review["valid_from"]), _time(review["expires_at"])
    require(start < end and start <= current < end, "review_not_current")


def _verify(snapshot, manifest, review, now):
    require(manifest_module.validate(manifest)["valid"], "invalid_manifest")
    require(manifest["lifecycle_state"] in ("configured", "verified", "active"), "unavailable_agent")
    digest(review)
    _keys(review, {"review_version", "decision", "reviewer_ref", "approval_ref", "manifest_sha256",
                   "source_sha256", "dependency_sha256", "adapter_sha256", "skill_sha256",
                   "provenance", "skill_source_revision", "requirements", "native", "limits",
                   "valid_from", "expires_at"}, "invalid_review")
    require(type(review["review_version"]) is int and review["review_version"] == 1
            and review["decision"] == "allow_local_test"
            and _text(review["reviewer_ref"]) and _text(review["approval_ref"]), "execution_not_reviewed")
    _current_review(review, now)
    require(review["manifest_sha256"] == digest(manifest), "changed_manifest")
    for field, expected in _inventory(snapshot).items():
        require(review[field] == expected, "changed_" + field)
    require(review["provenance"] == {
        "kind": "local_reviewed_snapshot", "repository": "https://github.com/Stickbuilt-Labs/cobra",
        "base_revision": BASE,
    } and review["skill_source_revision"] == BASE, "unsupported_provenance")
    require(review["requirements"] == {
        "capability_refs": [CAPABILITY], "permission_refs": [PERMISSION],
    }, "unsupported_capability_requirements")
    require(CAPABILITY in manifest["approved_capability_refs"]
            and PERMISSION in manifest["approved_permission_refs"], "capability_or_permission_not_approved")
    require(review["native"] == {"node_major": 24, "platform": "posix",
                                 "specification_version": "0.2.0", "sdk_version": "0.46.0"},
            "unsupported_native_requirement")
    limits = review["limits"]
    _keys(limits, {"max_observations", "max_session_turns", "timeout_seconds", "max_output_bytes"}, "invalid_limits")
    require(all(type(value) is int for value in limits.values())
            and 0 < limits["max_observations"] <= 100
            and limits["max_session_turns"] == 1
            and 0 < limits["timeout_seconds"] <= 5
            and 512 <= limits["max_output_bytes"] <= 16384, "unbounded_execution")
    return _metadata(snapshot)


def _programs():
    require(os.name == "posix", "unsupported_platform")
    node, npm = shutil.which("node"), shutil.which("npm")
    require(node is not None and npm is not None, "missing_native_program")
    env = {"PATH": os.pathsep.join(dict.fromkeys((str(Path(node).parent), str(Path(npm).parent)))),
           "LC_ALL": "C"}
    try:
        version = subprocess.run([node, "--version"], capture_output=True, env=env, timeout=5, check=False)
    except (OSError, subprocess.TimeoutExpired):
        raise PackageError("native_version_unavailable") from None
    require(version.returncode == 0 and re.fullmatch(rb"v24\.\d+\.\d+\s*", version.stdout),
            "unsupported_node_version")
    return node, npm, env


@contextmanager
def _prepared(root, manifest, review, now):
    snapshot = _capture(root)
    package = _verify(snapshot, manifest, review, now)
    node, npm, env = _programs()
    with TemporaryDirectory(prefix="cobra-package-") as folder:
        staging = Path(folder)
        target = staging / "example"
        files = dict(snapshot["source"])
        for path, contents in snapshot["dependencies"].items():
            files.update({path + "/" + name: data for name, data in contents.items()})
        for path, data in files.items():
            destination = target / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        (staging / "worker.mjs").write_bytes(snapshot["adapter"])
        for name in ("user.npmrc", "global.npmrc"):
            (staging / name).write_text("", encoding="utf-8")
        command = [npm, "ls", "--all", "--json", "--offline", "--ignore-scripts", "--audit=false", "--fund=false",
                   "--userconfig=" + str(staging / "user.npmrc"),
                   "--globalconfig=" + str(staging / "global.npmrc"),
                   "--cache=" + str(staging / "npm-cache")]
        try:
            checked = subprocess.run(command, cwd=target, env=env, capture_output=True, timeout=10, check=False)
        except (OSError, subprocess.TimeoutExpired):
            raise PackageError("dependency_check_unavailable") from None
        require(checked.returncode == 0, "invalid_native_dependency_graph")
        graph = _json(checked.stdout)
        require(isinstance(graph, dict) and graph.get("name") == NAME
                and graph.get("version") == package["version"] and not graph.get("problems"),
                "invalid_native_dependency_graph")
        direct = graph.get("dependencies")
        require(isinstance(direct, dict) and set(direct) == {"@standardagents/spec"},
                "invalid_native_dependency_graph")
        sdk = direct["@standardagents/spec"]
        require(isinstance(sdk, dict) and isinstance(sdk.get("dependencies"), dict)
                and set(sdk["dependencies"]) == {"zod"}, "invalid_native_dependency_graph")
        zod = sdk["dependencies"]["zod"]
        require(isinstance(zod, dict) and zod.get("dependencies", {}) == {},
                "invalid_native_dependency_graph")
        locked = _json(snapshot["source"]["package-lock.json"])["packages"]
        for name, entry in (("@standardagents/spec", sdk), ("zod", zod)):
            record = locked["node_modules/" + name]
            require(entry.get("version") == record["version"]
                    and entry.get("resolved") == record["resolved"]
                    and not any(entry.get(key) for key in (
                        "problems", "invalid", "extraneous", "missing", "overridden")),
                    "invalid_native_dependency_graph")
        _current_review(review, now)
        yield staging, package, node, env


def review_package(root, manifest, review, *, now=None):
    with _prepared(root, manifest, review, now) as (_, package, _, _):
        return {"package": package["name"], "version": package["version"],
                "package_check": "matched_reviewed_snapshot", "dependency_check": "npm_ls_passed",
                "execution": "not_performed", "activation": "not_performed",
                "authority_authentication": "requires_trusted_host"}


def _request(request, limits):
    _keys(request, {"observations"}, "invalid_assignment")
    values = request["observations"]
    require(isinstance(values, list) and len(values) <= limits["max_observations"], "assignment_limit")
    total = 0.0
    for value in values:
        require(type(value) in (int, float) and (type(value) is not int or abs(value) <= 2**53 - 1)
                and math.isfinite(value), "invalid_observation")
        total += value
    require(math.isfinite(total), "numeric_overflow")
    return {"count": len(values), "total": total, "min": min(values) if values else None,
            "max": max(values) if values else None}


def _run_bounded(command, data, cwd, env, limits):
    """Bound both wall time and captured output; terminate this process group."""
    process = None
    try:
        process = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        process.stdin.write(data)
        process.stdin.close()
        captured = {"out": bytearray(), "err": bytearray()}
        deadline = time.monotonic() + limits["timeout_seconds"]
        with selectors.DefaultSelector() as selector:
            for stream, key in ((process.stdout, "out"), (process.stderr, "err")):
                os.set_blocking(stream.fileno(), False)
                selector.register(stream, selectors.EVENT_READ, key)
            while selector.get_map():
                remaining = deadline - time.monotonic()
                require(remaining > 0, "execution_timeout")
                for key, _ in selector.select(min(remaining, 0.1)):
                    chunk = os.read(key.fileobj.fileno(), 4096)
                    if not chunk:
                        selector.unregister(key.fileobj)
                    else:
                        captured[key.data].extend(chunk)
                        require(sum(map(len, captured.values())) <= limits["max_output_bytes"], "execution_output_limit")
            remaining = deadline - time.monotonic()
            require(remaining > 0, "execution_timeout")
            try:
                code = process.wait(timeout=remaining)
            except subprocess.TimeoutExpired:
                raise PackageError("execution_timeout") from None
        require(code == 0 and not captured["err"], "worker_rejected_execution")
        return _json(captured["out"])
    except (OSError, BrokenPipeError):
        raise PackageError("worker_failed") from None
    finally:
        if process is not None:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait(timeout=2)
            for stream in (process.stdin, process.stdout, process.stderr):
                if stream is not None:
                    stream.close()


def execute(root, manifest, review, request, *, now=None):
    with _prepared(root, manifest, review, now) as (staging, package, node, env):
        expected = _request(request, review["limits"])
        data = json.dumps(request, allow_nan=False).encode("utf-8")
        require(len(data) <= 16384, "assignment_limit")
        _current_review(review, now)
        result = _run_bounded([node, str(staging / "worker.mjs"), str(staging / "example")],
                              data, staging, env, review["limits"])
        _keys(result, {"summary", "messages", "stopped", "turns"}, "invalid_execution_receipt")
        require(result["summary"] == expected and type(result["messages"]) is int
                and result["messages"] == 1 and result["stopped"] is True
                and type(result["turns"]) is int and result["turns"] == 1, "unverified_result")
        return {"package": package["name"], "version": package["version"], "result": result["summary"],
                "execution": "completed", "acceptance": "pending_review", "activation": "not_performed",
                "model_calls": 0, "authority_authentication": "requires_trusted_host"}


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise InputError("invalid_arguments")


def main(argv=None):
    parser = _Parser(description=__doc__)
    parser.add_argument("package_root", nargs="?", type=Path, default=HERE / "example")
    parser.add_argument("manifest", nargs="?", type=Path, default=HERE.parent / "manifest/examples/analyst.json")
    parser.add_argument("review", nargs="?", type=Path, default=HERE / "examples/review.json")
    parser.add_argument("--at", help="Explicit RFC3339 clock for a synthetic check")
    parser.add_argument("--run", type=Path, help="Run one reviewed synthetic assignment after preflight")
    try:
        args = parser.parse_args(argv)
        manifest, review = load(args.manifest), load(args.review)
        now = _time(args.at) if args.at else None
        if args.run:
            result = execute(args.package_root, manifest, review, load(args.run), now=now)
        else:
            result = review_package(args.package_root, manifest, review, now=now)
    except PackageError as error:
        print(json.dumps({"error": str(error), "activation": "not_performed", "acceptance": "not_recorded"}))
        return 1
    except (InputError, OSError, ValueError, TypeError, KeyError, RecursionError):
        print(json.dumps({"error": "invalid_input", "activation": "not_performed", "acceptance": "not_recorded"}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
