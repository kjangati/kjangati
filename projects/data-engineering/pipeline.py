import sqlite3
import json

def run():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE bronze(id INTEGER, project TEXT, result TEXT);
    INSERT INTO bronze VALUES (1,'Alpha','pass'),(2,'Alpha','fail'),(3,'Beta','pass'),(4,'Beta','unknown');
    CREATE TABLE silver AS SELECT * FROM bronze WHERE result IN ('pass','fail');
    CREATE TABLE quarantine AS SELECT * FROM bronze WHERE result IS NULL OR result NOT IN ('pass','fail');
    CREATE TABLE gold AS SELECT project, COUNT(*) AS inspections,
        SUM(CASE WHEN result='fail' THEN 1 ELSE 0 END) AS failures
        FROM silver GROUP BY project;
    """)
    assert db.execute("SELECT COUNT(*) FROM quarantine").fetchone()[0] == 1
    db.row_factory = sqlite3.Row
    return [dict(r) for r in db.execute("SELECT * FROM gold ORDER BY project")]

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
