"""01 - Wrap a backend operation with input validation."""

from pydantic import BaseModel, Field, field_validator
from langchain.tools import tool


class ScaleRequest(BaseModel):
    service: str = Field(..., pattern=r"^[a-z0-9-]+$")
    replicas: int = Field(..., ge=1, le=10)


@tool(args_schema=ScaleRequest)
def scale_service(service: str, replicas: int) -> str:
    """Scale a backend service to a target number of replicas."""
    return f"MOCK: scaled {service} to {replicas} replicas"


if __name__ == "__main__":
    # Valid call
    print(scale_service.invoke({"service": "payment-api", "replicas": 3}))

    # Invalid call: should raise validation error
    try:
        print(scale_service.invoke({"service": "payment api", "replicas": 50}))
    except Exception as e:
        print(f"Validation error (expected): {e}")
