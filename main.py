# SPDX-License-Identifier: MIT
"""Session Expired entry.

Writes a single one-line rewrite of the "your session has expired,
please log in again" notice to ``entry.txt`` in the harness output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The entry
text is fixed: it must stay verbatim, so edits here should only touch
structure/documentation, never the wording of ``ENTRY``.

Gate: the submitted text must be exactly one line of at most 199
characters, with no embedded newline. On run, ``main()`` creates the
output directory if needed and writes ``ENTRY`` as UTF-8 to
``entry.txt`` inside it, with no trailing newline added.
"""

import os
from pathlib import Path

# Gate: exactly one line of at most 199 characters. ENTRY is 104
# characters, comfortably inside that limit; keep any future wording
# change (if ever approved) under the same cap.
MAX_ENTRY_CHARS = 199
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

ENTRY = "Please log in again: you checked 'Remember me,' so we remembered to forget you—and everything you typed."


def main() -> None:
    # Fail fast before writing anything if the one-line / 199-character
    # gate is ever broken: MAX_ENTRY_CHARS caps the length, and the
    # newline check guarantees the file stays a single line.
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, "entry exceeds 199-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
