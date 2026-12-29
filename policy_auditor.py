from __future__ import annotations

import json
import pathlib
import sys


def audit_policy(file_path: str) -> list[str]:
    raw = pathlib.Path(file_path).read_text(encoding="utf-8")
    policy = json.loads(raw)
    issues = []

    for stmt in policy.get("Statement", []):
        if stmt.get("Effect") != "Allow":
            continue
        actions = stmt.get("Action", [])
        resources = stmt.get("Resource", [])
        if isinstance(actions, str):
            actions = [actions]
        if isinstance(resources, str):
            resources = [resources]

        if any(a == "*" or a.endswith(":*") for a in actions):
            issues.append("BLOCK: Overbroad wildcard Action detected")
        if "*" in resources:
            issues.append("BLOCK: Unrestricted wildcard Resource (*) detected")

    return issues


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("FAIL-CLOSED: No policy file provided")
        sys.exit(2)
    try:
        findings = audit_policy(sys.argv[1])
    except (OSError, json.JSONDecodeError, TypeError) as err:
        print(f"FAIL-CLOSED: Unable to audit policy ({err})")
        sys.exit(2)

    if findings:
        for item in findings:
            print(item)
        sys.exit(1)

    print("PASS: IAM policy follows least-privilege rules")
    sys.exit(0)
