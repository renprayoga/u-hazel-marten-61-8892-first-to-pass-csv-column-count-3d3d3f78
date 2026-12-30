"""CSV column count: one integer per input line.

A field separator is a comma that sits outside double-quoted sections.
A double-quote opens a quoted section until the next double-quote, and
a doubled double-quote inside a quoted section is one literal quote
(it does not close the section).  An unterminated quoted section runs
to the end of its line, so commas after it are not separators.  The
field count of a line is one more than its outside-quote commas, so
an empty line has one field.

The scan works on raw bytes: comma and double-quote are ASCII and can
never appear inside a multi-byte UTF-8 sequence, so byte scanning is
exact for UTF-8 input and immune to decoding surprises.
"""

import os
import re
import sys

# One quoted section: an opening quote, then any mix of non-quote
# bytes and doubled (escaped) quotes, then the closing quote.  The
# second alternative is an unterminated section, which swallows the
# rest of the line.  Removing every quoted section from a line leaves
# exactly the outside-quote text, whose commas are the separators.
QUOTED_SECTION = re.compile(rb'"(?:[^"]|"")*"|".*$')


def field_count(line: bytes) -> int:
    """Return the number of CSV fields in one line (no newline)."""
    if b'"' not in line:
        # Fast path: no quoted sections, every comma separates.
        return line.count(b",") + 1
    outside = QUOTED_SECTION.sub(b"", line)
    return outside.count(b",") + 1


def counts_for(data: bytes) -> list[int]:
    """Return the field count of every line in *data*, in order."""
    if not data:
        return []
    lines = data.split(b"\n")
    if lines[-1] == b"":
        # A trailing newline terminates the last line; it does not
        # start an extra empty one.
        lines.pop()
    return [field_count(line) for line in lines]


def read_input() -> bytes:
    """Read the test file: stdin, or a file path given as argv[1].

    The harness feeds the file on stdin.  The argv and /input
    fallbacks only fire when stdin is empty, so a genuinely empty
    test file still produces no output when no file is present.
    """
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        with open(sys.argv[1], "rb") as handle:
            return handle.read()
    data = sys.stdin.buffer.read()
    if not data:
        try:
            with open("/input", "rb") as handle:
                return handle.read()
        except OSError:
            pass
    return data


def main() -> None:
    counts = counts_for(read_input())
    if counts:
        sys.stdout.write("\n".join(map(str, counts)) + "\n")


if __name__ == "__main__":
    main()
