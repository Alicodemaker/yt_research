"""UserPromptSubmit hook: nudge Claude to hand off to a fresh session when this one is big.

Reads the hook input (JSON on stdin), checks the size of the session transcript and,
above LIMIT bytes, adds a reminder to Claude's context. Prints nothing below the limit.
"""
import json
import os
import sys

LIMIT = 2_000_000   # bytes of transcript; roughly the point where every step re-sends a large context

try:
    data = json.load(sys.stdin)
    size = os.path.getsize(data.get("transcript_path") or "")
except Exception:
    sys.exit(0)

if size < LIMIT:
    sys.exit(0)

mb = size / 1_000_000
note = (
    f"CONTEXT CHECK: this session's transcript is {mb:.1f} MB, so every step re-sends a large "
    "context (the main token cost). Follow AGENTS.md 'Fresh sessions': if the user's message starts "
    "a new task, don't do it here. Write a handoff to docs/handoffs/, commit and push it, then start a "
    "fresh cloud session with mcp__claude-code-remote__create_session (this repo, branch main) whose "
    "prompt is: 'Read the latest handoff in docs/handoffs/, then: <the user's request>'. Give the user "
    "the link and tell them to continue there. If the message only finishes the current task, finish "
    "it first, then do the same."
)
print(json.dumps({
    "systemMessage": f"Session is large ({mb:.1f} MB): Claude will hand off to a fresh session.",
    "hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": note},
}))
