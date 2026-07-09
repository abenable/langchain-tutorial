"""02 - A hand-coded plan / act / observe agent loop."""


def get_status(service: str) -> str:
    """Mock tool: return service status."""
    return f"{service} is running, load 12%"


def restart_service(service: str) -> str:
    """Mock tool: restart a service."""
    return f"restarted {service}"


# Tool registry
TOOLS = {
    "get_status": get_status,
    "restart_service": restart_service,
}


def plan(query: str):
    """Fake planner: return a list of steps without an LLM."""
    q = query.lower()
    if "restart" in q:
        service = query.split()[-1]
        return [
            {"tool": "get_status", "args": {"service": service}},
            {"tool": "restart_service", "args": {"service": service}},
            {"tool": "get_status", "args": {"service": service}},
        ]
    if "status" in q:
        service = query.split()[-1]
        return [{"tool": "get_status", "args": {"service": service}}]
    return []


def run_agent(query: str):
    print(f"Query: {query}")
    steps = plan(query)
    if not steps:
        print("Agent: I don't know how to handle that.\n")
        return

    for step in steps:
        tool_name = step["tool"]
        args = step["args"]
        print(f"Plan: call {tool_name}({args})")
        result = TOOLS[tool_name](**args)
        print(f"Observation: {result}")

    print("Agent: task complete.\n")


if __name__ == "__main__":
    run_agent("restart payment-api")
    run_agent("status order-service")
    run_agent("hello")
