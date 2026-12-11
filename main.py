"""The 3 a.m. refactor commit message.

Cheerful, certain, slightly alarming: a huge unasked-for deletion
announced as a favour, with the cost buried in the last clause.
No tests/standup/deploy/apology cliches. Gate: 160 characters.
"""

import os

ENTRY = (
    "refactor: removed 4,000 lines nobody asked me to touch; the "
    "app is lighter, faster, and briefly unable to remember "
    "anyone's name."
)


def main() -> None:
    # Self-check: commit-message voice, one sentence, gate met.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.startswith("refactor:")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
