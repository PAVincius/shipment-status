"""PreToolUse hook: migrations that are already on main must not change.

Exit 0 lets the edit continue. Exit 2 blocks it and sends stderr to Claude.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MIGRATIONS_DIR = "migrations"


def block(message):
    print(message, file=sys.stderr)
    sys.exit(2)


def files_on_main():
    """List every file on main, locally and on origin; None if neither exists."""
    found = None
    for ref in ("main", "origin/main"):
        result = subprocess.run(
            ["git", "ls-tree", "-r", "-z", "--name-only", ref],
            cwd=REPO, capture_output=True, text=True, check=False,
        )
        if result.returncode == 0:
            found = (found or set()) | set(result.stdout.split("\0"))
    return found


def main():
    try:
        path = json.load(sys.stdin)["tool_input"]["file_path"]
    except (ValueError, KeyError, TypeError):
        block("Blocked: the hook couldn't read a file path from this edit. "
              "Stop and report this to the developer.")

    path = "/" + os.path.normpath(path).replace("\\", "/").lstrip("/")
    if MIGRATIONS_DIR not in path.lower().split("/")[:-1]:
        sys.exit(0)

    existing = files_on_main()
    if existing is None:
        block("Blocked: can't read main, so can't tell whether this migration "
              "is already there. Ask the developer to fetch main.")

    for name in existing:
        if name and path.lower().endswith("/" + name.lower()):
            block(f"Blocked: {name} is already on main, so it must not change. "
                  "Instead, leave it as it is and add a new migration file in "
                  "the same folder, named as CONVENTIONS.md says.")
    sys.exit(0)


if __name__ == "__main__":
    main()
