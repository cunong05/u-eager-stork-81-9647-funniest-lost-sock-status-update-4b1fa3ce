"""Funniest Lost Sock Status Update — make.fun bounty entry.

Writes the entry line (a status update from a lost sock) to
/output/entry.txt — exactly the line, no trailing newline, nothing else.
"""

import os

ENTRY = "Somehow I'm the bookmark in a library's copy of 'War and Peace'. It's 1,200 pages. Send help, or a second sock."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(ENTRY) > 120:
        raise SystemExit(
            f"Entry is {len(ENTRY)} characters, over the 120-character limit."
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: the file must hold exactly the entry line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"Verification failed: /output/entry.txt does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(ENTRY)})."
        )
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
