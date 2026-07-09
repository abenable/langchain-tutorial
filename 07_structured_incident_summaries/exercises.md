# Structured Incident Summaries: Practice Exercises

## Exercise 1: Add a timeline field

Extend `incident_schema.py` with a `timeline: list[str]` field. Update `03_extract_from_logs.py` so it extracts each `[timestamp]` line into the timeline.

## Exercise 2: Custom severity validator

Add a Pydantic `@field_validator("severity")` that raises `ValueError` when the summary is empty but severity is `CRITICAL`.

## Exercise 3: Batch processing

Write a script that reads `mock_incidents.jsonl` and returns a list of validated `IncidentSummary` objects. Create sample JSONL data yourself.
