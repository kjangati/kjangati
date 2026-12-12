import json

def compare(before, after):
    return {
        "added": sorted(after.keys() - before.keys()),
        "removed": sorted(before.keys() - after.keys()),
        "changed": [{"id": k, "before": before[k], "after": after[k]}
                    for k in sorted(before.keys() & after.keys()) if before[k] != after[k]]
    }

if __name__ == "__main__":
    old = {"E01": "Team A", "E02": "Team B", "E03": "Team A"}
    new = {"E01": "Team B", "E03": "Team A", "E04": "Team C"}
    result = compare(old, new)
    assert result["added"] == ["E04"] and result["removed"] == ["E02"]
    assert len(result["changed"]) == 1
    print(json.dumps(result, indent=2))
