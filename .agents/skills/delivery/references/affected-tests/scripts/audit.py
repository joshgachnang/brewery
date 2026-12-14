"""Audit selected executions against matched first-attempt failures."""
import json
import sys


def audit(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty array")
    seen = set()
    failures = 0
    misses = []
    for number, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Invalid row {number}")
        key = (row.get("revision"), row.get("environment"))
        if not all(isinstance(v, str) and v.strip() for v in key) or key in seen:
            raise ValueError(f"Missing or duplicate identity in row {number}")
        seen.add(key)
        groups = {}
        for field in ("full", "selected", "failed"):
            ids = row.get(field)
            if (not isinstance(ids, list)
                    or not all(isinstance(v, str) and v.strip() for v in ids)
                    or len(ids) != len(set(ids))):
                raise ValueError(f"Invalid {field} in row {number}")
            groups[field] = set(ids)
        if not groups["full"] or not (groups["selected"] | groups["failed"]) <= groups["full"]:
            raise ValueError(f"Inconsistent full inventory in row {number}")
        failures += len(groups["failed"])
        for test in sorted(groups["failed"] - groups["selected"]):
            misses.append(dict(revision=key[0], environment=key[1], test=test))
    return {"runs": len(rows), "failures": failures, "misses": misses}


if __name__ == "__main__":
    try:
        result = audit(json.load(sys.stdin))
    except ValueError as error:
        print(str(error), file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(1 if result["misses"] else 0 if result["failures"] else 2)
