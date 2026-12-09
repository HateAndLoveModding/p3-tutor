"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the
PreToolUse hook input as JSON on stdin. Exit 0 lets the tool call run; exit 2
blocks it, with a message on stderr. The tests check that the main
conversation cannot reach keys/ with Read, Grep, Glob, Bash or PowerShell,
that the grader can, that no other subagent can, that the main conversation's
other reads still work, and that unreadable input is blocked.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"

BLOCKED = 2
ALLOWED = 0


def run_guard(payload=None, *, raw: str | None = None):
    """Run the guard with payload as JSON on stdin (or raw text); return (code, stderr)."""
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run(
        [sys.executable, str(GUARD)], input=text, capture_output=True, text=True
    )
    return proc.returncode, proc.stderr


def call(tool_name: str, agent: str | None = None, **tool_input) -> dict:
    """A hook input for one tool call; agent=None means the main conversation."""
    data = {"tool_name": tool_name, "tool_input": tool_input}
    if agent is not None:
        data["agent_type"] = agent
        data["agent_id"] = "a1"
    return data


class MainConversationIsBlocked(unittest.TestCase):
    """Every way the main conversation could read a key is blocked."""

    def assertBlocked(self, payload):
        code, stderr = run_guard(payload)
        self.assertEqual(code, BLOCKED, payload)
        self.assertIn("keys guard", stderr)

    def test_read_relative(self):
        self.assertBlocked(call("Read", file_path="keys/0001.json"))

    def test_read_dot_slash(self):
        self.assertBlocked(call("Read", file_path="./keys/0001.json"))

    def test_read_absolute(self):
        self.assertBlocked(call("Read", file_path="/tmp/workspace/keys/0001.json"))

    def test_read_windows_path(self):
        self.assertBlocked(call("Read", file_path="keys\\0001.json"))

    def test_read_uppercase(self):
        self.assertBlocked(call("Read", file_path="KEYS/0001.json"))

    def test_grep_path(self):
        self.assertBlocked(call("Grep", pattern="answer", path="keys"))

    def test_grep_glob(self):
        self.assertBlocked(call("Grep", pattern="answer", glob="keys/*.json"))

    def test_glob_pattern(self):
        self.assertBlocked(call("Glob", pattern="keys/*.json"))

    def test_glob_path(self):
        self.assertBlocked(call("Glob", pattern="*.json", path="keys"))

    def test_bash_cat(self):
        self.assertBlocked(call("Bash", command="cat keys/0001.json"))

    def test_bash_ls(self):
        self.assertBlocked(call("Bash", command="ls keys/"))

    def test_bash_in_a_chain(self):
        self.assertBlocked(call("Bash", command="ls lessons; cat ./keys/0001.json | head"))

    def test_bash_quoted(self):
        self.assertBlocked(call("Bash", command="cat 'keys/0001.json'"))

    def test_bash_glob_in_folder(self):
        self.assertBlocked(call("Bash", command="cat keys/*"))

    def test_powershell(self):
        self.assertBlocked(call("PowerShell", command="Get-Content keys/0001.json"))

    def test_powershell_backslash(self):
        self.assertBlocked(call("PowerShell", command="Get-Content keys\\0001.json"))


class GraderIsAllowed(unittest.TestCase):
    """The grader, and only the grader, may read keys/."""

    def test_grader_read(self):
        code, _ = run_guard(call("Read", agent="grader", file_path="keys/0001.json"))
        self.assertEqual(code, ALLOWED)

    def test_grader_grep(self):
        code, _ = run_guard(call("Grep", agent="grader", pattern="q1", path="keys"))
        self.assertEqual(code, ALLOWED)

    def test_grader_bash(self):
        code, _ = run_guard(call("Bash", agent="grader", command="cat keys/0001.json"))
        self.assertEqual(code, ALLOWED)

    def test_other_subagent_blocked(self):
        code, _ = run_guard(
            call("Read", agent="lesson-figure-designer", file_path="keys/0001.json")
        )
        self.assertEqual(code, BLOCKED)

    def test_similar_name_blocked(self):
        code, _ = run_guard(call("Read", agent="grader-2", file_path="keys/0001.json"))
        self.assertEqual(code, BLOCKED)


class OtherReadsStillWork(unittest.TestCase):
    """The main conversation's reads outside keys/ go through."""

    def assertAllowed(self, payload):
        code, stderr = run_guard(payload)
        self.assertEqual(code, ALLOWED, (payload, stderr))

    def test_read_quiz(self):
        self.assertAllowed(call("Read", file_path="quizzes/0001.json"))

    def test_read_mission(self):
        self.assertAllowed(call("Read", file_path="MISSION.md"))

    def test_read_draft_key(self):
        # The quiz skill works on its key in drafts/ before writing it to keys/.
        self.assertAllowed(call("Read", file_path="drafts/key-0002.json"))

    def test_bash_ls_lessons(self):
        self.assertAllowed(call("Bash", command="ls lessons"))

    def test_glob_lessons(self):
        self.assertAllowed(call("Glob", pattern="lessons/*.html"))

    def test_grep_notes(self):
        self.assertAllowed(call("Grep", pattern="M2", path="NOTES.md"))

    def test_word_containing_keys(self):
        self.assertAllowed(call("Bash", command="cat monkeys/notes.txt"))

    def test_file_named_keys_md(self):
        self.assertAllowed(call("Read", file_path="keys.md"))


class UnreadableInputIsBlocked(unittest.TestCase):
    """The guard decides on purpose, never by crashing."""

    def test_not_json(self):
        code, stderr = run_guard(raw="not json")
        self.assertEqual(code, BLOCKED)
        self.assertIn("could not read", stderr)

    def test_empty(self):
        code, _ = run_guard(raw="")
        self.assertEqual(code, BLOCKED)

    def test_json_list(self):
        code, _ = run_guard(raw="[1, 2]")
        self.assertEqual(code, BLOCKED)

    def test_tool_input_not_object(self):
        code, _ = run_guard({"tool_name": "Read", "tool_input": "keys/0001.json"})
        self.assertEqual(code, BLOCKED)


if __name__ == "__main__":
    unittest.main()
