"""Example 2: prompt an LLM to return a structured incident summary."""

import json
import os

from dotenv import load_dotenv

from incident_schema import IncidentSummary, Severity, now_iso

load_dotenv()


def _simulate() -> IncidentSummary:
    """Return a realistic summary when no LLM key is available."""
    return IncidentSummary(
        title="High memory pressure on db-primary",
        severity=Severity.HIGH,
        status="investigating",
        summary="db-primary memory usage spiked to 94%, causing query latency >2s.",
        affected_host="db-primary",
        detected_at=now_iso(),
        remediation="Investigate slow queries and consider scaling memory.",
    )


def main() -> None:
    narrative = (
        "At 14:03 UTC the monitoring system paged because database host db-primary "
        "reported memory usage of 94%. Query latency climbed above 2 seconds and "
        "three replication alarms fired. The on-call engineer restarted a runaway "
        "analytics job and is now investigating whether memory should be scaled."
    )

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("No OPENAI_API_KEY found; using a simulated LLM response.\n")
        incident = _simulate()
    else:
        from langchain_openai import ChatOpenAI

        model = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=api_key,
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )
        structured = model.with_structured_output(IncidentSummary)
        incident = structured.invoke(narrative)

    print(json.dumps(incident.model_dump(), indent=2))


if __name__ == "__main__":
    main()
