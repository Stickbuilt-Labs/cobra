"""Optional check against a local copy of the A2A v1.0.1 generated schema."""

import argparse
import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from coordinator import invoke, setup, step

DIGEST = "ba4b702b5edbdcbfe972c272484eb38e1fcd72af3c0b7eaa114b50e97455d8dd"


def check(bundle):
    if sha256(bundle).hexdigest() != DIGEST:
        raise SystemExit("Use the unmodified v1.0.1 bundle linked in the README.")
    definitions = json.loads(bundle)["definitions"]
    # The bundle retains relative filenames for references. Resolve locally.
    registry = Registry()
    for title, schema in definitions.items():
        namespace = "google.protobuf" if title in ("Struct", "Value", "Timestamp") else "lf.a2a.v1"
        name = title.replace(" ", "")
        uri = f"{namespace}.{name}.jsonschema.json"
        registry = registry.with_resource(uri, Resource.from_contents(schema))

    def validate(title, body):
        Draft202012Validator(definitions[title], registry=registry).validate(body)

    def exchange(root, operation, body):
        if operation == "GetTask":
            validate("Get Task Request", body)
            task = invoke(root, operation, body)
            validate("Task", task)
            return task
        validate("Send Message Request", body)
        reply = invoke(root, operation, body)
        validate("Send Message Response", reply)
        if "taskId" in body["message"]:
            raise TimeoutError("simulate a lost completion")
        return reply

    with TemporaryDirectory() as folder:
        root = Path(folder)
        setup(root)
        for expected in ("input", "reconcile", "review"):
            if step(root, exchange)["next"] != expected:
                raise SystemExit("Unexpected handoff result")
    print("Six operation bodies matched the A2A v1.0.1 generated schema.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    check(parser.parse_args().bundle.read_bytes())
