"""Example 1: define and print a Pydantic schema for incident summaries."""

from incident_schema import IncidentSummary, Severity, now_iso


def main() -> None:
    incident = IncidentSummary(
        title="Disk full on web-04",
        severity=Severity.HIGH,
        status="open",
        summary="The /var partition on web-04 reached 100% capacity, causing 5xx errors.",
        affected_host="web-04",
        detected_at=now_iso(),
        remediation="Free up logs and expand the volume.",
    )

    print("Python object:")
    print(incident)
    print("\nJSON schema:")
    print(incident.model_json_schema())
    print("\nJSON output:")
    print(incident.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
