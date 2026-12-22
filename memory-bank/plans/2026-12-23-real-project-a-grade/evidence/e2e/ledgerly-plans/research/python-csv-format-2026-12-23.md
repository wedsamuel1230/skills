# Python `csv` and RFC 4180 findings

**Date:** 2026-12-23
**Question:** How should Ledgerly produce RFC 4180-style CSV with LF line endings, quoting, and embedded newlines using only the Python standard library?
**Owner:** discovery agent (facts), Wed (decision)

## Findings

1. Python's `csv` module implements reader and writer objects for CSV data and references RFC 4180 as an attempt to standardize the format. Source: https://docs.python.org/3/library/csv.html
2. `csv.writer` defaults to the `excel` dialect: delimiter `,`, quotechar `"`, `doublequote=True`, and `lineterminator='\r\n'`. Source: https://docs.python.org/3/library/csv.html#dialects-and-formatting-parameters
3. `csv.QUOTE_MINIMAL` quotes only fields containing the delimiter, quotechar, `\r`, `\n`, or characters in `lineterminator`. With `doublequote=True`, a quotechar inside a quoted field is doubled. Source: https://docs.python.org/3/library/csv.html#csv.QUOTE_MINIMAL
4. The `csv` documentation says a file object passed to `reader` or `writer` should be opened with `newline=''`. Source: https://docs.python.org/3/library/csv.html#csv.reader
5. `Dialect.lineterminator` is the string used to terminate lines produced by the writer and defaults to `'\r\n'`; the reader is hard-coded to recognize `'\r'` or `'\n'` as end-of-line and ignores `lineterminator`. Source: https://docs.python.org/3/library/csv.html#dialects-and-formatting-parameters
6. `csv.writer` converts non-string values with `str()` before writing, so amount formatting must be explicit rather than relying on numeric formatting. Source: https://docs.python.org/3/library/csv.html#csv.writer
7. RFC 4180 section 2 specifies comma-separated fields, optional header, quoting of fields containing line breaks, double quotes, or commas, and doubling of embedded double quotes. Source: https://www.rfc-editor.org/rfc/rfc4180.html#section-2
8. RFC 4180 section 2 describes CRLF record separators, while section 3 notes that some implementations use other line-break values. Ledgerly's feature request explicitly chooses `\n` line endings, so the contract follows RFC 4180 quoting rules but deliberately uses LF record terminators. Source: https://www.rfc-editor.org/rfc/rfc4180.html#section-3
9. RFC 4180 registers the `text/csv` media type and lists `charset` as an optional parameter; common usage is US-ASCII, with other charsets allowed through `charset`. Source: https://www.rfc-editor.org/rfc/rfc4180.html#section-3
10. `[INFERENCE]` Writing through `csv.writer(io.StringIO(newline=""), lineterminator="\n", quoting=csv.QUOTE_MINIMAL)`, writing the header row and each data row, then calling `getvalue()` yields a string whose records end in `\n`, including a header-only result, with no BOM unless one is written explicitly.
11. `[INFERENCE]` Because `csv.writer` quotes fields containing `\n` under `QUOTE_MINIMAL` and `csv.reader` recognizes `\n` as end-of-line, a description containing commas, double quotes, and `\n` round-trips through `csv.reader` without loss.
12. `[INFERENCE]` Normalizing `\r\n` and `\r` to `\n` in descriptions before storage keeps stored descriptions free of carriage returns, so LF-terminated CSV output never needs to represent a stray `\r` inside a field.

## Recommendation

Use one service formatter with `io.StringIO(newline="")` and `csv.writer(buffer, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)`. Write the exact header tuple, then one row per transaction with the amount rendered as an unsigned major-unit decimal string. Return `buffer.getvalue()` directly; do not add a BOM.
