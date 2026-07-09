"""04 - Strict whitelists for filter/sort parameters."""

from pydantic import BaseModel, Field, field_validator
from langchain.tools import tool


class ListLogsRequest(BaseModel):
    service: str = Field(..., pattern=r"^[a-z0-9-]+$")
    level: str = Field(default="info")
    sort: str = Field(default="timestamp")

    @field_validator("level")
    @classmethod
    def level_must_be_allowed(cls, v):
        if v not in {"info", "warn", "error", "debug"}:
            raise ValueError(f"level must be one of info/warn/error/debug, got {v}")
        return v

    @field_validator("sort")
    @classmethod
    def sort_must_be_allowed(cls, v):
        if v not in {"timestamp", "level", "message"}:
            raise ValueError(f"sort must be one of timestamp/level/message, got {v}")
        return v


@tool(args_schema=ListLogsRequest)
def list_logs(service: str, level: str = "info", sort: str = "timestamp") -> str:
    """List logs for a service, filtered by level and sorted by sort."""
    return f"MOCK: {level} logs for {service} sorted by {sort}"


if __name__ == "__main__":
    print(list_logs.invoke({"service": "web-04", "level": "error", "sort": "timestamp"}))

    try:
        print(list_logs.invoke({"service": "web-04", "level": "foo", "sort": "timestamp"}))
    except Exception as e:
        print(f"Validation error (expected): {e}")
