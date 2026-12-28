"""Compare an expected tool sequence with the ordered calls from one run."""
import argparse
import json
from pathlib import Path
import sys
from difflib import SequenceMatcher


def names(items):
    if not isinstance(items, list):
        raise ValueError("Expected a list")
    values = []
    for item in items:
        name = item.get("name") if isinstance(item, dict) else item
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each call needs a nonempty name")
        values.append(name.strip())
    if len(values) > 500:
        raise ValueError("Use at most 500 calls per list")
    return values


def compare(expected, actual):
    a, b = names(expected), names(actual)
    changes = []
    for op, i, j, k, m in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            changes.append({"expected_at": i + 1, "actual_at": k + 1,
                            "expected": a[i:j], "observed": b[k:m]})
    return {"status": "FAIL" if changes else "PASS", "changes": changes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, help="UTF-8 JSON with expected and actual arrays")
    args = parser.parse_args()
    try:
        if args.run.stat().st_size > 1_000_000:
            raise ValueError("Input over 1 MB")
        data = json.loads(args.run.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict) or set(data) != {"expected", "actual"}:
            raise ValueError("File must contain exactly expected and actual")
        result = compare(data["expected"], data["actual"])
    except (OSError, ValueError, RecursionError) as exc:
        print("Input error:", exc, file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(result["status"] == "FAIL")


if __name__ == "__main__":
    sys.exit(main())
