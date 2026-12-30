#!/usr/bin/env python3
"""CSV column count: fields per line, honoring quoted commas.

Reads UTF-8 CSV lines from stdin and writes one integer per line: the
field count of that line, i.e. one plus the commas that sit outside
double-quoted sections. A double-quote opens a quoted section until
the next double-quote; a doubled double-quote inside a quoted section
is one literal quote and does not close it. An empty line has one
field. Quote state resets at every line boundary.

Strategy: work on raw bytes (comma, quote and newline are ASCII and can
never appear inside a multi-byte UTF-8 sequence, so no decoding is
needed). Lines without any quote take a C-speed bytes.count path;
lines with quotes are scanned by a regex that visits only the special
characters (comma / quote), never the payload bytes.
"""
import re
import sys

SPECIAL = re.compile(rb'[",]')


def count_fields(line):
    """Field count of one CSV line (bytes, no trailing newline)."""
    if b'"' not in line:
        return line.count(b",") + 1
    commas = 0
    in_quotes = False
    pos = 0
    end = len(line)
    search = SPECIAL.search
    while pos < end:
        match = search(line, pos)
        if match is None:
            break
        i = match.start()
        if line[i] == 44:  # comma
            if not in_quotes:
                commas += 1
            pos = i + 1
        elif in_quotes and i + 1 < end and line[i + 1] == 34:
            pos = i + 2  # doubled quote: literal, section stays open
        else:
            in_quotes = not in_quotes
            pos = i + 1
    return commas + 1


def main():
    data = sys.stdin.buffer.read()
    if not data:
        return
    lines = data.split(b"\n")
    if lines[-1] == b"":
        lines.pop()  # trailing newline terminates the last line
    out = "\n".join(str(count_fields(line)) for line in lines)
    sys.stdout.write(out + "\n")


if __name__ == "__main__":
    main()
