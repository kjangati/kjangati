# Compliance monitoring demonstration

Independent portfolio example using fictional records. Not an employer system.

Run `python monitor.py` from this folder. The script produces a deterministic overdue-action summary and prioritised exceptions as of 2026-01-15. Closed actions are excluded; actions due today are not overdue. The output is suitable for a scheduled reporting workflow or BI ingestion.

Business value: consistent exception detection and prioritised follow-up. Production integration, email delivery and Power BI visuals are not included.

Architecture: fictional actions → validation → overdue rules → summary and exception JSON.