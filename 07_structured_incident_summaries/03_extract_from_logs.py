"""Example 3: chain that extracts an incident summary from raw logs and alerts."""

import json
import os

from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

from incident_schema import IncidentSummary, Severity, now_iso

load_dotenv()


def _simulate(parser: PydanticOutputParser) -> IncidentSummary:
    """Return a realistic extraction result when no LLM key is available."""
    payload = {
        "title": "API gateway timeout burst",
        "severity": Severity.CRITICAL.value,
        "status": "open",
        "summary": "api-gateway logged 847 504 errors between 14:12 and 14:18 UTC.",
        "affected_host": "api-gateway",
        "detected_at": now_iso(),
        "remediation": "Check upstream latency and rollout status.",
    }
    return parser.invoke(json.dumps(payload))


def main() -> None:
    raw_input = """ALERT: service=api-gateway, severity=critical
LOGS:
- 14:12:01 504 Gateway Timeout
- 14:12:03 504 Gateway Timeout
- 14:15:00 504 Gateway Timeout (count=847 in 6 minutes)
NOTES: upstream latency spike after canary rollout"""

    parser = PydanticOutputParser(pydantic_object=IncidentSummary)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("No OPENAI_API_KEY found; using simulated extracted fields.\n")
        incident = _simulate(parser)
    else:
        from langchain_openai import ChatOpenAI

        model = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=api_key,
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are an infrastructure log parser. "
                    "Extract a structured incident summary from the user's raw alert text.\n"
                    "{format_instructions}",
                ),
                ("human", "{input}"),
            ]
        ).partial(format_instructions=parser.get_format_instructions())

        chain = prompt | model | parser
        incident = chain.invoke({"input": raw_input})

    print(json.dumps(incident.model_dump(), indent=2))


if __name__ == "__main__":
    main()
