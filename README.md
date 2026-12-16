# Task 03 – Review Intentionally Vulnerable Lab

## Purpose
Review the supplied fictional practice observations and prepare defensive findings for a simulated authorized lab.

## Included files
- `input_practice_data.csv`: supplied 24-record, 6-field practice dataset.
- `data_dictionary.csv`: field descriptions.
- `defensive_findings.csv`: evidence-led findings, recommendations and limitations.
- `asset_event_summary.csv`, `severity_summary.csv`, `decision_summary.csv`: supporting summaries.
- `validate_input.py`: local input validation script.
- `validation_results.csv`, `validation-template_completed.csv`: three validation cases.
- `validation_log.txt`: execution output.
- `task3_source_instructions.pdf`: original task instructions.

## Workflow
Preserve input; review records by asset/severity/event type/decision; prioritize high-severity allow records for contextual review; prepare findings; validate input.

## Assumptions and limitations
All data is fictional. The input contains event-style observations, not actual configuration snapshots or detailed vulnerability evidence. Allow/deny/review values are recorded decisions, not proof that a control worked correctly. No owner names, timestamps, identities, IP addresses or detailed change payloads are supplied. Findings are review leads, not confirmed vulnerabilities. Confirm only in the authorized local lab. No production systems or real accounts were accessed.

## Reproduction
Requires Python 3. Run `python validate_input.py` in this folder. Standard library only.
