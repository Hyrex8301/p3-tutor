"""The keys guard (tutor/.claude/hooks/keys_guard.py): it blocks the main conversation's
reads of keys/ with Read, Grep, Glob, Bash and PowerShell, blocks subagents that are not
allowed and input it cannot read, and lets the grader and grade-reviewer read the keys.
Each test runs the script with a sample hook input on stdin and checks its exit code:
2 blocks the call, 0 lets it go ahead. None of them calls Claude."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parents[1] / "tutor" / ".claude" / "hooks" / "keys_guard.py"
WORKSPACE = "/private/var/folders/ab/T/p3-scenario"

BLOCKED, ALLOWED = 2, 0


def run_guard(stdin: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GUARD)], input=stdin, capture_output=True, text=True, timeout=30)


def hook_input(tool: str, tool_input: dict, agent: str | None = None) -> str:
    """A PreToolUse input as Claude Code sends it; only a subagent's carries agent_type and agent_id."""
    data = {
        "session_id": "test",
        "cwd": WORKSPACE,
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": tool_input,
    }
    if agent is not None:
        data["agent_type"] = agent
        data["agent_id"] = "agent-test"
    return json.dumps(data)


class GuardTestCase(unittest.TestCase):
    def assertBlocked(self, stdin: str) -> None:
        result = run_guard(stdin)
        self.assertEqual(result.returncode, BLOCKED, f"expected a block for {stdin}")
        self.assertIn("keys guard", result.stderr, "a block must tell the model why on stderr")

    def assertAllowed(self, stdin: str) -> None:
        result = run_guard(stdin)
        self.assertEqual(result.returncode, ALLOWED, f"expected the call to go ahead for {stdin}: {result.stderr}")


class MainConversationBlocked(GuardTestCase):
    """The main conversation carries no agent_type, and every way it reaches keys/ is blocked."""

    def test_read(self):
        self.assertBlocked(hook_input("Read", {"file_path": "keys/0001.json"}))

    def test_read_other_spellings_of_the_path(self):
        for path in (
            "./keys/0001.json",
            f"{WORKSPACE}/keys/0001.json",
            "keys\\0001.json",
            "KEYS/0001.json",
            "keys",
        ):
            with self.subTest(path=path):
                self.assertBlocked(hook_input("Read", {"file_path": path}))

    def test_grep_in_keys(self):
        self.assertBlocked(hook_input("Grep", {"pattern": "answer", "path": "keys/"}))

    def test_grep_with_a_glob_into_keys(self):
        self.assertBlocked(hook_input("Grep", {"pattern": "answer", "path": "quizzes", "glob": "keys/*.json"}))

    def test_grep_over_the_whole_workspace(self):
        for tool_input in ({"pattern": "M[0-9]+"}, {"pattern": "M[0-9]+", "path": "."}, {"pattern": "x", "path": WORKSPACE}):
            with self.subTest(tool_input=tool_input):
                self.assertBlocked(hook_input("Grep", tool_input))

    def test_glob(self):
        self.assertBlocked(hook_input("Glob", {"pattern": "keys/*"}))

    def test_glob_with_keys_as_its_path(self):
        self.assertBlocked(hook_input("Glob", {"pattern": "*.json", "path": "keys"}))

    def test_bash(self):
        for command in ("cat keys/0001.json", "ls keys", "head -5 ./keys/0002.json", "cat k*/0001.json", "cat */0001.json"):
            with self.subTest(command=command):
                self.assertBlocked(hook_input("Bash", {"command": command}))

    def test_powershell(self):
        for command in ("Get-Content keys/0001.json", "Get-Content keys\\0001.json"):
            with self.subTest(command=command):
                self.assertBlocked(hook_input("PowerShell", {"command": command}))


class SubagentsNotAllowedBlocked(GuardTestCase):
    def test_quiz_reviewer(self):
        self.assertBlocked(hook_input("Read", {"file_path": "keys/0001.json"}, agent="quiz-reviewer"))

    def test_lesson_writer(self):
        self.assertBlocked(hook_input("Bash", {"command": "cat keys/0001.json"}, agent="lesson-writer"))


class InputItCannotReadBlocked(GuardTestCase):
    def test_not_json(self):
        self.assertBlocked("this is not json")

    def test_empty(self):
        self.assertBlocked("")

    def test_json_that_is_not_an_object(self):
        self.assertBlocked(json.dumps(["Read", "keys/0001.json"]))


class AllowedAgentsRead(GuardTestCase):
    def test_grader(self):
        self.assertAllowed(hook_input("Read", {"file_path": "keys/0001.json"}, agent="grader"))
        self.assertAllowed(hook_input("Grep", {"pattern": "answer", "path": "keys/"}, agent="grader"))

    def test_grade_reviewer(self):
        self.assertAllowed(hook_input("Read", {"file_path": f"{WORKSPACE}/keys/0001.json"}, agent="grade-reviewer"))
        self.assertAllowed(hook_input("Glob", {"pattern": "keys/*"}, agent="grade-reviewer"))


class MainConversationOtherReadsAllowed(GuardTestCase):
    def test_read(self):
        for path in (
            "quizzes/0001.json",
            "MISSION.md",
            f"{WORKSPACE}/NOTES.md",
            "drafts/key-0002.json",
            "learning-records/0001-what-a-language-model-does.md",
        ):
            with self.subTest(path=path):
                self.assertAllowed(hook_input("Read", {"file_path": path}))

    def test_grep_in_a_folder(self):
        self.assertAllowed(hook_input("Grep", {"pattern": "M[0-9]+", "path": "learning-records/"}))

    def test_glob(self):
        self.assertAllowed(hook_input("Glob", {"pattern": "quizzes/*.json"}))
        self.assertAllowed(hook_input("Glob", {"pattern": "drafts/*"}))

    def test_bash(self):
        for command in ("ls lessons", "cat quizzes/0001.json", "cat drafts/key-0002.json"):
            with self.subTest(command=command):
                self.assertAllowed(hook_input("Bash", {"command": command}))


if __name__ == "__main__":
    unittest.main()
