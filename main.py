#!/usr/bin/env python3
"""Monday Morning Commit Message — revision 3 (final).

Writes the funniest single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt. One sentence, no
trailing newline. (No repo-local copy: the grader runs /bot read-only.)

Revision notes: v1 (rollback button) beat v2 (sticky-note handover) on the
judge's own criteria — sharper reversal, lands in one glance, and fresher
than the familiar handover trope — so the final line is v1.
"""

import os

LINE = "fix: prod broke Monday because the Friday deploy's rollback button was the thing the Friday deploy broke"

OUTPUT = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
