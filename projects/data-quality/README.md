# Workforce data quality demonstration

Synthetic records only. Run `python validate.py` to detect missing and duplicate identifiers. Duplicate checks ignore missing IDs and normalise whitespace and case. Output is a JSON exception list for remediation, not automatic record deletion. No personal data is used.