"""02 - Only allow specific tool names."""

ALLOWED_TOOLS = {"get_status", "get_logs", "restart_service", "list_services"}


def invoke_tool(tool_name: str, args: dict) -> str:
    if tool_name not in ALLOWED_TOOLS:
        return f"BLOCKED: tool '{tool_name}' is not in the allowlist"
    return f"MOCK: invoked {tool_name}({args})"


if __name__ == "__main__":
    requests = [
        ("get_status", {"service": "api"}),
        ("delete_database", {"database": "prod"}),
        ("restart_service", {"service": "api"}),
    ]

    for name, args in requests:
        print(f"{name}({args}) -> {invoke_tool(name, args)}")
