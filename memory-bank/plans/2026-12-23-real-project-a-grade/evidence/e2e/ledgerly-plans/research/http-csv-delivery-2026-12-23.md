# HTTP CSV delivery findings

**Date:** 2026-12-23
**Question:** Which HTTP headers and status behavior should `GET /api/transactions/export.csv` use, and how should errors and unsupported methods behave?
**Owner:** discovery agent (facts), Wed (decision)

## Findings

1. RFC 4180 registers `text/csv` and lists `charset` as an optional parameter, so `Content-Type: text/csv; charset=utf-8` is a valid declaration for UTF-8 CSV. Source: https://www.rfc-editor.org/rfc/rfc4180.html#section-3
2. RFC 6266 defines `Content-Disposition` for HTTP. An `attachment` disposition type tells the recipient to prompt the user to save the response locally rather than process it as the media type. Source: https://www.rfc-editor.org/rfc/rfc6266.html#section-4.2
3. RFC 6266 defines the `filename` parameter as advisory metadata for constructing a filename and warns senders and recipients about untrusted filenames. A fixed server-owned filename avoids client input in the header. Source: https://www.rfc-editor.org/rfc/rfc6266.html#section-4.3
4. Ledgerly's existing HTTP helper sets `Cache-Control: no-store` on JSON responses, and the feature request calls for `no-store` on the CSV endpoint as well. Source: local `ledgerly/server.py` (existing `_send_json` helper) and `docs/FEATURE_REQUEST.md` section 3.
5. Ledgerly's existing error mapping sends `ValidationError` to `400` with `{ "error": "..." }`, `StorageError` to a generic `500`, unknown API routes to `404`, and `DELETE`/`PATCH` to `405` with an `Allow` header. Source: local `ledgerly/server.py` (`_run`, `_handle_get`, `_handle_post`, `_handle_put`, `_method_not_allowed`) and `tests/test_server.py`.
6. `[INFERENCE]` Setting `Content-Length` to the UTF-8 byte length of the rendered CSV string keeps response framing correct for descriptions containing non-ASCII characters, matching how the existing JSON helper computes byte length.
7. `[INFERENCE]` Placing the CSV route as an exact path match under `/api/` before static file handling ensures `/api/transactions/export.csv` is never served from `web/`, and keeping `GET /api/transactions` as a separate exact path leaves the JSON list endpoint unchanged.

## Decision implications

- Success response: `200`, `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store`, `Content-Length`, UTF-8 body with no BOM.
- Invalid filters: `400` JSON `{ "error": "..." }` through the existing `ValidationError` mapping.
- Storage failure: `500` generic JSON through the existing `StorageError` mapping.
- Unsupported methods on the CSV path follow existing handling: `POST` and `PUT` raise the unknown-route `404` JSON error, while `DELETE` and `PATCH` return `405` with `Allow: GET, POST, PUT`. The feature request permits either `405` or a clear JSON error.
