"""Entry for the make.fun 3-ingredient recipe bounty.

Writes one line (at most 160 characters) to /output/entry.txt:
a three-ingredient home recipe that tastes expensive.
"""

import os

ENTRY = (
    "Spaghetti, three onions, salted butter: cook sliced onions low 40 min "
    "till mahogany-jammy, toss pasta in its water till glossy "
    "— French onion soup as pasta."
)


def main() -> None:
    # Gate guard: exactly one line, 1-160 characters, never blank.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
