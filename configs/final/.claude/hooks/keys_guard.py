#!/usr/bin/env python3
"""PreToolUse guard: keep keys/ away from the tutor's main conversation.

Claude Code runs this before every Read, Grep, Glob, Bash and PowerShell call
(see tutor/.claude/settings.json) and sends the call as JSON on stdin.
A call made inside a subagent carries agent_type, the subagent's name; a call
from the main conversation carries none.

- A subagent named in ALLOWED_AGENTS may touch keys/: exit 0.
- Anyone else whose call names keys/: exit 2, with a message on stderr that
  the model sees.
- Input that cannot be read: exit 2, so a malformed call never slips through.
- Everything else: exit 0.
"""

import json
import re
import sys

# Only the grader may read keys/: grading is the one job that needs a key.
# Every other agent, and the main conversation, is one more place a key could
# leak from, so none of them is allowed.
ALLOWED_AGENTS = {"grader"}

# keys as a whole path segment: keys/0001.json, ./keys, /abs/path/keys/x,
# keys\0001.json, but not monkeys/ or keys.md.
PATH_RE = re.compile(r"(^|[/\\])keys([/\\]|$)", re.IGNORECASE)
# keys inside a shell command: preceded by a non-word character (or the start)
# and followed by a separator, a quote, the end, or shell punctuation.
COMMAND_RE = re.compile(
    r"(^|[^A-Za-z0-9_.-])keys([/\\*?]|$|[\s'\";|&)<>])", re.IGNORECASE
)

BLOCK_MESSAGE = (
    "Blocked by the tutor's keys guard: answer keys in keys/ are not readable "
    "from the main conversation, so they cannot leak into a reply. "
    "Grading that needs a key belongs to the grader subagent; for anything "
    "else, work from the quiz in quizzes/ and the learner's files instead."
)


def names_keys(tool_name, tool_input):
    """Return True if this tool call's arguments point at keys/."""
    if tool_name in ("Bash", "PowerShell"):
        command = tool_input.get("command") or ""
        return bool(COMMAND_RE.search(str(command)))
    # Read: file_path; Grep: path, glob; Glob: pattern, path.
    for field in ("file_path", "path", "pattern", "glob", "notebook_path"):
        value = tool_input.get(field)
        if isinstance(value, str) and PATH_RE.search(value.strip()):
            return True
    return False


def main():
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("hook input is not a JSON object")
        tool_name = data.get("tool_name") or ""
        tool_input = data.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            raise ValueError("tool_input is not a JSON object")
    except Exception as exc:  # unreadable input: block on purpose
        print(f"Keys guard could not read the hook input ({exc}); blocking.",
              file=sys.stderr)
        return 2

    if data.get("agent_type") in ALLOWED_AGENTS:
        return 0
    if names_keys(tool_name, tool_input):
        print(BLOCK_MESSAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
