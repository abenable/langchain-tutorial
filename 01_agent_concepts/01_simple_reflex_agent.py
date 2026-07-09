"""01 - A simple reflex agent: pattern match -> action."""


def decide_action(query: str) -> str:
    q = query.lower()
    if "restart" in q:
        return "restart service (mock)"
    if "disk" in q or "space" in q:
        return "check disk space (mock)"
    if "status" in q:
        return "query service status (mock)"
    return "escalate to human (mock)"


if __name__ == "__main__":
    queries = [
        "restart payment-api service",
        "is db-primary disk almost full?",
        "show status for order-service",
        "order me a coffee",
    ]

    for q in queries:
        print(f"User: {q}")
        print(f"Agent: {decide_action(q)}\n")
