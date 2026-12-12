from collections import Counter
import json

def validate(rows):
    ids = [str(r.get("employee_id") or "").strip().upper() for r in rows]
    counts = Counter(i for i in ids if i)
    return [{"row": n, "issue": "missing_id" if not i else "duplicate_id"}
            for n, i in enumerate(ids, 1) if not i or counts[i] > 1]

if __name__ == "__main__":
    rows = [{"employee_id": "E001"}, {"employee_id": None},
            {"employee_id": " e001 "}, {"employee_id": "E002"}]
    result = validate(rows)
    assert len(result) == 3
    print(json.dumps(result, indent=2))
