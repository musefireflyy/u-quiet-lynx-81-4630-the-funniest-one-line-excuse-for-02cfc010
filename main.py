#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

One run writes one excuse — a single line, 91 characters, well under the
120-character cap — to /output/entry.txt, exactly as the rules require.
"""

from pathlib import Path

EXCUSE = "I was ready on time, but my dog fell asleep on my lap and moving him felt like a war crime."
# The humour is the guilt: the narrator was punctual, the dog was innocent,
# and getting up anyway would have been a moral atrocity, not a commute.
# No traffic, no alarm, no weather — the delay is a hostage negotiation
# with a sleeping animal, which is why it reads as a confession, not a lie.


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, f"excuse is {len(line)} chars, must be 1-120"
    assert "\n" not in line, "excuse must be a single line"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
