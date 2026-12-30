# First to pass: CSV column count

[![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) [![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/renprayoga/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) [![](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/renprayoga/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty
[first-to-pass-csv-column-count](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

`main.py` reads one UTF-8 CSV text file and writes one integer per
line: the number of fields in that line. A comma only separates
fields when it sits outside a double-quoted section; a double-quote
opens a quoted section until the next double-quote, and a doubled
double-quote inside a quoted section stands for one literal quote.
The field count is one more than the outside-quote commas, so an
empty line has one field.

The scan runs on raw bytes (comma and quote are ASCII and never occur
inside a multi-byte UTF-8 sequence). Lines without quotes take a
`bytes.count` fast path; lines with quotes have their quoted sections
removed by one compiled regex before counting, and an unterminated
quoted section swallows the rest of its line.

Run it with:

```sh
python3 main.py < input.csv
```
