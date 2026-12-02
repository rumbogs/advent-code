#!/usr/bin/env python3
"""PreToolUse hook that enforces read-only access on solution files under src/."""

import json
from pathlib import Path
import sys


def main() -> None:
    payload = json.load(sys.stdin)
    args = payload.get("toolCall", {}).get("args", {})
    cwd = Path(payload.get("cwd", ".")).resolve()
    src_dir = (cwd / "src").resolve()

    raw_path = (
        args.get("Path")
        or args.get("TargetFile")
        or args.get("path")
        or args.get("file_path")
    )

    if isinstance(raw_path, str) and raw_path:
        target = Path(raw_path)
        if not target.is_absolute():
            target = (cwd / target).resolve()
        else:
            target = target.resolve()

        if target == src_dir or src_dir in target.parents:
            print(
                json.dumps(
                    {
                        "decision": "deny",
                        "reason": (
                            "Read-only tutor mode: solution files under src/ "
                            "cannot be modified by the agent. Guide the user "
                            "with questions instead."
                        ),
                    }
                )
            )
            return

        if target != cwd and cwd not in target.parents:
            print(json.dumps({"decision": "ask"}))
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
