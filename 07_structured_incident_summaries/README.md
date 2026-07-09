# Structured Incident Summaries

Turn raw alerts, logs, and human notes into a reliable incident report with a fixed schema.

## Why structured output?

- **Consistency**: every incident summary has the same fields.
- **Validation**: Pydantic rejects nonsense values early.
- **Automation**: downstream tools can consume JSON without guessing.

## Key techniques

- Define a `BaseModel` with typed fields (`title`, `severity`, `status`, ...).
- Use `langchain.output_parsers.PydanticOutputParser` with a format instruction.
- Wrap the parser in a chain: `prompt | llm | parser`.
- When no LLM key is available, fall back to a template-based extractor.

## Running the examples

```bash
cd 07_structured_incident_summaries
python 01_schema.py
python 02_prompted_llm.py
python 03_extract_from_logs.py
```

If `OPENAI_API_KEY` is set, examples 2 and 3 call the model. Otherwise they use a rule-based mock extractor.

## Practice exercises

### Exercise 1: Add a field

Add a `timeline` field (a list of strings) to `IncidentSummary` and update `03_extract_from_logs.py` to populate it from log lines that contain timestamps.

### Exercise 2: Validate severity

Create a custom Pydantic validator that rejects strings like `Severity.critical` if the summary is empty.
