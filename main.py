"""Washing machine excuse entry generator.

Builds the one-line excuse from three narrative fragments so the
joke structure stays readable: the spin-cycle incident, the asylum
claim, and the legal gag order that closes the line.
"""

import os

# Fragment one: the moment the sock wakes up mid spin cycle.
OPENING = (
    "In my defense, at 1,200 RPM your sock achieved sentience, "
)

# Fragment two: where the sock went to hide from its owner.
MIDDLE = (
    "claimed asylum in my lint filter, "
)

# Fragment three: why the machine cannot say anything more.
CLOSING = (
    "and I am now legally bound not to reveal its whereabouts."
)

# The bounty caps entries at 160 characters; keep headroom visible.
MAX_ENTRY_LENGTH = 160

# Graders read the finished line from this fixed output path.
OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Assemble the excuse from its three fragments in order."""
    parts = [OPENING, MIDDLE, CLOSING]
    return "".join(parts)


def main():
    entry = build_entry()
    assert len(entry) <= MAX_ENTRY_LENGTH, len(entry)
    assert len(entry.encode("utf-8")) == 149
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
