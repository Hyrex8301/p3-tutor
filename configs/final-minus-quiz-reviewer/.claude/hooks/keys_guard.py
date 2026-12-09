#!/usr/bin/env python3
"""The keys guard: a PreToolUse hook that keeps the answer keys in keys/ away
from the tutor's main conversation.

Claude Code runs this script before every Read, Grep, Glob, Bash and PowerShell
call (the matcher in .claude/settings.json) and sends the call on stdin as JSON.
Exit 0 lets the call go ahead; exit 2 blocks it, and the model sees the message
written to stderr.

Who may read the keys, and why:
- grader: grading needs the key to give each answer a verdict.
- grade-reviewer: it checks the grader's verdicts against the key.
No one else needs a key to do their job, so no one else gets one: the main
conversation (the tutor, quiz, teach and grade skills), the quiz-reviewer (it
reads the draft key in drafts/, not keys/) and the lesson subagents.
A subagent's call carries its name in agent_type; the main conversation's
carries none.

What it catches, from anyone not allowed:
- any path whose folder is named keys, written as keys/0001.json,
  ./keys/0001.json, an absolute path, keys\\0001.json, or the folder itself,
  in any letter case;
- a wildcard folder in a shell command or a Grep glob that could match keys,
  such as k*/0001.json or */0001.json;
- a Grep over the whole workspace (no path, ".", or the workspace root), which
  would search keys/ too; Grep a folder such as lessons/ instead.
Known gaps it accepts: a shell command that builds the name at run time (from a
variable or $(...)), and a recursive search started from the workspace root by
a shell command. The bench denies the shell anyway, so these matter only in an
interactive session.

Every case is decided on purpose: input it cannot read is blocked, and so is
any error inside the script, so a broken guard never lets a read through.
"""

import fnmatch
import json
import os
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}

BLOCK_MESSAGE = (
    "Blocked by the keys guard: the answer keys in keys/ are only for the grader "
    "and grade-reviewer subagents, never the main conversation. "
    "To grade, start the grader subagent and let it read the key. "
    "Do not try to read a key another way."
)
ROOT_GREP_MESSAGE = (
    "Blocked by the keys guard: a Grep over the whole workspace would search keys/, "
    "which only the grader and grade-reviewer subagents may read. "
    "Grep a specific folder or file instead, such as lessons/, quizzes/, "
    "learning-records/ or NOTES.md."
)

# "keys" as a whole folder name: not part of a longer word, and followed by a
# path separator, the end of the text, or something that ends a shell word.
KEYS_FOLDER = re.compile(r"(?<![\w.\-])keys(?=[/\\]|$|[\s\"'`;|&()<>,\]}])", re.IGNORECASE)
WILDCARD = re.compile(r"[*?\[]")


def block(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def names_keys_folder(text: str) -> bool:
    return bool(KEYS_FOLDER.search(text))


def wildcard_folder_could_be_keys(text: str) -> bool:
    """A wildcard folder, such as k*/ or */, that a shell or a glob could expand to keys/."""
    for word in re.split(r"[\s\"'`;|&()<>]+", text.replace("\\", "/")):
        parts = word.split("/")
        for folder in parts[:-1]:  # every part followed by a "/" is a folder
            if folder and WILDCARD.search(folder) and fnmatch.fnmatch("keys", folder.lower()):
                return True
    return False


def is_workspace_root(path: str, cwd: str) -> bool:
    """True when a Grep path is the workspace root or a folder above it."""
    if not path or path.strip() in {".", "./", ".\\"}:
        return True
    if not cwd:
        return False
    full = os.path.normpath(os.path.join(cwd, path.replace("\\", "/")))
    root = os.path.normpath(cwd)
    return full == root or root.startswith(full.rstrip("/") + "/")


def decide(data: dict) -> None:
    if data.get("agent_type") in ALLOWED_AGENTS:
        sys.exit(0)

    tool = data.get("tool_name") or ""
    args = data.get("tool_input") if isinstance(data.get("tool_input"), dict) else {}
    cwd = data.get("cwd") or ""

    def field(name: str) -> str:
        value = args.get(name)
        return value if isinstance(value, str) else ""

    if tool == "Read":
        if names_keys_folder(field("file_path")):
            block(BLOCK_MESSAGE)
    elif tool == "Grep":
        path, glob = field("path"), field("glob")
        if names_keys_folder(path) or names_keys_folder(glob) or wildcard_folder_could_be_keys(glob):
            block(BLOCK_MESSAGE)
        if is_workspace_root(path, cwd):
            block(ROOT_GREP_MESSAGE)
    elif tool == "Glob":
        if names_keys_folder(field("pattern")) or names_keys_folder(field("path")):
            block(BLOCK_MESSAGE)
    elif tool in {"Bash", "PowerShell"}:
        command = field("command")
        if names_keys_folder(command) or wildcard_folder_could_be_keys(command):
            block(BLOCK_MESSAGE)
    else:
        # Not a tool this hook is registered for; check every text argument anyway.
        if any(isinstance(v, str) and names_keys_folder(v) for v in args.values()):
            block(BLOCK_MESSAGE)
    sys.exit(0)


def main() -> None:
    try:
        data = json.loads(sys.stdin.read())
    except Exception:
        block("Blocked by the keys guard: it could not read the tool call, so it blocked it to be safe.")
    if not isinstance(data, dict):
        block("Blocked by the keys guard: it could not read the tool call, so it blocked it to be safe.")
    decide(data)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:  # never let a crash become an allowed read
        block(f"Blocked by the keys guard: it failed ({type(error).__name__}), so it blocked the call to be safe.")
