"""Pydantic models for structured incident summaries."""

from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, Field, field_validator


class Severity(str, Enum):
    """Incident severity levels."""

    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class IncidentSummary(BaseModel):
    """A reliable, machine-readable incident report."""

    title: str = Field(..., description="One-line incident title", min_length=3)
    severity: Severity = Field(..., description="Computed severity")
    status: str = Field(
        ..., description="Current incident status", pattern="^(open|resolved|investigating)$"
    )
    summary: str = Field(
        ..., description="Plain-language summary of what happened", max_length=500
    )
    affected_host: str | None = Field(
        None, description="Host, service, or component affected"
    )
    detected_at: str = Field(..., description="ISO 8601 detection timestamp")
    remediation: str | None = Field(
        None, description="Action taken or recommended to resolve the incident"
    )

    @field_validator("detected_at")
    @classmethod
    def _iso_timestamp(cls, value: str) -> str:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return value


def now_iso() -> str:
    """Return the current UTC time as an ISO 8601 string."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()
