"""02 - Separate read tools from write tools."""

from langchain.tools import tool


@tool
def list_users(scope: str = "active") -> str:
    """List users. Read-only."""
    return f"MOCK: listing {scope} users: alice, bob, carol"


@tool
def disable_user(user_id: str, reason: str) -> str:
    """Disable a user. Write operation."""
    return f"MOCK: disabled user {user_id} (reason: {reason})"


READ_TOOLS = [list_users]
WRITE_TOOLS = [disable_user]


if __name__ == "__main__":
    print(list_users.invoke({"scope": "active"}))
    print(disable_user.invoke({"user_id": "u-42", "reason": "offboarding"}))
