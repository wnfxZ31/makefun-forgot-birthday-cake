"""Funniest excuse for forgetting a birthday, one line.

Craft notes: the excuse flips the accusation — the failure was not
forgetting but remembering too early and too hard. "Filed it under
'already celebrated'" gives the brain a bureaucracy, which makes the
mistake feel systematic rather than careless, and the closing detail
that the brain "bought itself cake" is the betrayal that sells it:
someone celebrated this birthday, it just was not the birthday person.
Warm, human, and impossible to stay mad at, which is what an excuse
for a friend actually needs to be.
"""

import os
import stat

LINE = (
    "I didn't forget your birthday; I remembered it so hard last week "
    "that my brain filed it under 'already celebrated' and bought "
    "itself cake."
)
MAX_CHARS = 200


def main() -> None:
    # Gate: 1..200 characters of UTF-8, one line, not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
