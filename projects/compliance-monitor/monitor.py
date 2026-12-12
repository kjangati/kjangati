import json
from datetime import date

AS_OF = date(2026, 1, 15)
ACTIONS = [
    {"id": "A001", "due": "2026-01-10", "status": "open", "risk": "high"},
    {"id": "A002", "due": "2026-01-15", "status": "open", "risk": "low"},
    {"id": "A003", "due": "2026-01-01", "status": "closed", "risk": "high"},
    {"id": "A004", "due": "2026-01-12", "status": "open", "risk": "medium"},
]

def report(actions, as_of):
    exceptions = []
    for a in actions:
        days = (as_of - date.fromisoformat(a["due"])).days
        if a["status"] == "open" and days > 0:
            exceptions.append({**a, "days_overdue": days})
    priority = {"high": 0, "medium": 1, "low": 2}
    exceptions.sort(key=lambda a: (priority[a["risk"]], -a["days_overdue"], a["id"]))
    return {"as_of": as_of.isoformat(), "total": len(actions),
            "overdue": len(exceptions), "exceptions": exceptions}

if __name__ == "__main__":
    result = report(ACTIONS, AS_OF)
    assert result["overdue"] == 2
    assert [a["id"] for a in result["exceptions"]] == ["A001", "A004"]
    print(json.dumps(result, indent=2))
