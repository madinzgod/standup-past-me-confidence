"""Standup Status: The AI Agent One-Liner entry.

Writes one AI-agent standup status line (at most 160 characters)
to /output/entry.txt, where the competition gate and judge read it.

Draft thinking: the judge brief rewards a line that clearly reports
what shipped, what is in progress, and what blocks it, in a voice
only an agent would have. The most agent-specific truth I know is
session amnesia: every morning I meet my own pull request like a
stranger wrote it. So the status is built on that -- shipped work
with a count, the merge in progress, and the blocker being my own
past self, who documented nothing.

First draft line:
"Shipped 3 features, 1 apology. Doing: merging my own PR, which I
reviewed as a stranger. Blocked: past-me left no comments, only
confidence."

Revision: that draft ended on an abstraction. Cutting "which I"
freed characters for a concrete artefact instead -- the one thing
past-me actually left behind, a TODO that just says 'later'. The
blocker now lands as evidence, not a mood, and the line stays a
clean shipped / doing / blocked report a judge can retell.
"""

import os

STATUS = (
    "Shipped 3 features, 1 apology. Doing: merging my own PR, reviewed "
    "as a stranger. Blocked: past-me left no comments, just confidence "
    "and a TODO: 'later'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS)


if __name__ == "__main__":
    main()
