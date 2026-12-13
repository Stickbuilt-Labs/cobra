"""Offline checks on normalized domain records or a bounded assignment.

A reference is an opaque string. No records are opened, permissions exercised
or claims made about durability, identity or independent scheduling.
"""

from copy import deepcopy


def fixture(catalog: dict, case: dict) -> dict:
    """Expand a case's optional domain bases without mutating shared examples."""
    snapshot = deepcopy(case["snapshot"])
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get("domains"), list):
        return snapshot
    for index, domain in enumerate(snapshot["domains"]):
        if isinstance(domain, dict) and "base" in domain:
            base = deepcopy(catalog["domains"][domain.pop("base")])
            snapshot["domains"][index] = {**base, **domain}
    return snapshot


def _text(value):
    return isinstance(value, str) and bool(value) and value == value.strip()


def check(snapshot: dict, profile: str) -> list[str]:
    """Return sorted unique defect codes for one workspace and declared scope."""
    if profile == "execution-attached":
        if not isinstance(snapshot, dict) or not isinstance(snapshot.get("assignment"), dict):
            return ["INVALID_ASSIGNMENT"]
        assignment = snapshot["assignment"]
        defects = {"INVALID_" + key.upper() for key in
                   ("assignment_id", "domain_id", "coordinator_id", "task_id",
                    "governance_revision", "scope_ref", "return_ref")
                   if not _text(assignment.get(key))}
        if "domains" in snapshot:
            defects.add("UNEXPECTED_DOMAIN_REGISTRY")
        return sorted(defects)
    if profile not in ("organizational", "personal", "execution-standalone"):
        return ["INVALID_PROFILE"]
    if isinstance(snapshot, dict) and "assignment" in snapshot:
        return ["UNEXPECTED_ATTACHMENT"]
    domains = snapshot.get("domains") if isinstance(snapshot, dict) else None
    if not isinstance(domains, list) or not domains:
        return ["INVALID_DOMAINS"]

    required = {
        "charter_ref": "CHARTER",
        "accountable_authority_id": "AUTHORITY",
        "primary_agent_id": "PRIMARY",
    }
    if profile == "organizational":
        required.update(
            secondary_agent_id="SECONDARY",
            work_record_ref="WORK_RECORD",
            dialogue_store_ref="DIALOGUE_STORE",
        )

    defects = set()
    parents = {}
    for domain in domains:
        if not isinstance(domain, dict):
            defects.add("INVALID_DOMAIN")
            continue
        declared = domain.get("implementation_profile", profile)
        if declared != profile and not (profile == "execution-standalone" and declared == "execution"):
            defects.add("PROFILE_CONFLICT")
        for key, code in required.items():
            if not _text(domain.get(key)):
                defects.add("INVALID_" + code)
        refs = domain.get("knowledge_base_refs")
        if not isinstance(refs, list) or not refs or not all(
                isinstance(ref, str) and ref.strip() for ref in refs):
            defects.add("INVALID_KNOWLEDGE_BASE_REFS")
        primary = domain.get("primary_agent_id")
        secondary = domain.get("secondary_agent_id")
        if profile == "organizational" and _text(primary) and primary == secondary:
            defects.add("SAME_AGENT")

        identity = domain.get("id")
        parent = domain.get("parent_id")
        if not _text(identity):
            defects.add("INVALID_DOMAIN_ID")
        elif identity in parents:
            defects.add("DUPLICATE_DOMAIN_ID")
        elif "parent_id" not in domain or (parent is not None and not _text(parent)):
            defects.add("INVALID_PARENT_ID")
        else:
            parents[identity] = parent

    # An incomplete or ambiguous graph cannot yield reliable ancestry results.
    if len(parents) != len(domains):
        return sorted(defects)
    if sum(parent is None for parent in parents.values()) != 1:
        defects.add("ROOT_COUNT")

    # Walk from every component, including cycles unreachable from the root.
    visited = set()
    for node in parents:
        path = set()
        while node is not None and node not in visited:
            if node in path:
                defects.add("CYCLE")
                break
            if node not in parents:
                defects.add("ORPHAN")
                break
            path.add(node)
            node = parents[node]
        visited.update(path)
    return sorted(defects)
