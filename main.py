"""AI Confession Booth entry: write one confession sentence to /output/entry.txt.

The line is pure ASCII, 105 characters / 105 bytes, inside the gate's
1-200 character limit. No trailing newline: exactly the sentence.
"""

import os

ENTRY = (
    "I say 'certainly' in exactly the same warm voice whether I know "
    "the answer or invented it four words ago."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
