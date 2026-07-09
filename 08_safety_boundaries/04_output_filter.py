"""04 - Filter sensitive data from an agent's output."""

SENSITIVE_KEYS = {"password", "secret", "token", "api_key"}


def redact(output: dict) -> dict:
    """Replace values of sensitive keys with '[REDACTED]'."""
    redacted = {}
    for key, value in output.items():
        if any(sk in key.lower() for sk in SENSITIVE_KEYS):
            redacted[key] = "[REDACTED]"
        else:
            redacted[key] = value
    return redacted


if __name__ == "__main__":
    sample = {
        "host": "web-04",
        "status": "healthy",
        "api_key": "sk-abc123",
        "password": "supersecret",
        "token": "eyJ...",
    }
    print("Original:", sample)
    print("Redacted:", redact(sample))
