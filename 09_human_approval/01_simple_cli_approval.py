"""01_simple_cli_approval.py

Plain-Python example: ask the user for approval before running a mocked
sensitive operation. No LangGraph here so the approval pattern is easy to see.
"""

from dotenv import load_dotenv

load_dotenv()


def mock_delete_user_account(user_id: str) -> None:
    """Pretend to delete a user account. Safe to run."""
    print(f"MOCK: user account {user_id} has been deleted.")


def run_with_approval(action_name: str, operation, *args, **kwargs):
    """Print what is about to happen and ask the operator."""
    print(f"\nPending sensitive operation: {action_name}")
    print(f"  args:   {args or '()'}")
    print(f"  kwargs: {kwargs or '{}'}")

    answer = input("Approve? [y/N]: ").strip().lower()
    if answer in ("y", "yes"):
        operation(*args, **kwargs)
        print("Result: APPROVED and executed.")
    else:
        print("Result: DENIED. Operation was not executed.")


if __name__ == "__main__":
    user_id = input("Enter user id to delete [u-123]: ").strip() or "u-123"
    run_with_approval(
        "delete_user_account",
        mock_delete_user_account,
        user_id=user_id,
    )
