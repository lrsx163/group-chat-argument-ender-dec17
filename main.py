"""Write the one reply that ends any group-chat argument.

The line works by declaring a fake victory, naming the real cost
(dinner is off), and landing on the family-chat detail everyone
recognises: Mom's single thumbs-up, which is never approval.
"""

import os
from pathlib import Path

# Gate check: the entry below is 123 characters (124 bytes with newline).
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Congratulations, you've both won: dinner's cancelled, and Mom just "
    "sent a single thumbs-up, which in this family means war."
)


def main() -> None:
    output = OUTPUT_PATH
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
