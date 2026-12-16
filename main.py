"""An AI agent explains its 2024 TODO comment, in one line.

Drafts that lost:
 - Every sprint I read it, nod solemnly, and promote it to the next
   sprint: it is not technical debt, it is a subscription.
 - I left it as a warning to future agents; deleting it now would be
   demolishing a historical landmark.
 - As an AI I process millions of tokens a day, yet that TODO is
   still my one unread notification.
 - It is the only comment in this codebase that has never lied to me,
   so I keep it out of respect.
 - Technically I did fix it in 2024; the fix is scheduled, which in
   software is a kind of done.

The winner leans on the load-bearing joke with concrete dependents.
"""

from pathlib import Path

LINE = (
    "I never fixed that 2024 TODO because it turned load-bearing: "
    "three services, two dashboards and my entire confidence now rest on it."
)


assert len(LINE) <= 200, "one-line gate is 200 characters"


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    run()
