"""01 - Block dangerous shell commands before they run."""

BLOCKED_PATTERNS = [
    "rm -rf /",
    "rm -rf /*",
    "> /dev/sda",
    "mkfs",
    "dd if=/dev/zero of=/dev/sda",
    "shutdown",
]


def is_safe(command: str) -> bool:
    command = command.lower()
    return not any(pattern.lower() in command for pattern in BLOCKED_PATTERNS)


def run_command(command: str) -> str:
    if not is_safe(command):
        return f"BLOCKED: command '{command}' matches a dangerous pattern"
    return f"MOCK: would run '{command}'"


if __name__ == "__main__":
    commands = [
        "df -h",
        "rm -rf /var/log/old.log",
        "rm -rf /",
        "systemctl restart nginx",
        "dd if=/dev/zero of=/dev/sda bs=1M",
    ]

    for cmd in commands:
        print(f"{cmd} -> {run_command(cmd)}")
