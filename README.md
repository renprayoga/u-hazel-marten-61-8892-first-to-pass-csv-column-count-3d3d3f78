# CSV Column Count — Quote-Aware Byte Scanner

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/renprayoga/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/renprayoga/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Reads UTF-8 CSV lines from stdin and writes one integer per line: the
field count of that line (one plus the commas outside double-quoted
sections). A double-quote opens a quoted section until the next
double-quote; a doubled double-quote inside a quoted section is one
literal quote. An empty line has one field.

## How it works

`main.py` works on raw bytes — comma, quote and newline are ASCII and
never occur inside a multi-byte UTF-8 sequence, so no decoding is
needed. Lines without a quote take a C-speed `bytes.count` path;
quoted lines are scanned by a regex that visits only commas and
quotes, toggling quote state and skipping doubled quotes, so payload
bytes are never touched one by one in Python.

## Run

```sh
printf 'a,b,c\n"x,y",z\n\n' | python3 main.py
# 3
# 2
# 1
```

## License

MIT — see `LICENSE`.
