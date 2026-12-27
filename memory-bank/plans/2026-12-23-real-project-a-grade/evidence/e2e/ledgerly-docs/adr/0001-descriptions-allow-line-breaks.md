# Allow line breaks in transaction descriptions

Transaction descriptions currently reject all control characters, including `\n`, but the CSV export contract requires a description containing a comma, a double quote, and a newline to round-trip. This decision relaxes description validation just enough to satisfy that contract without changing the ledger schema.

## Decision

Descriptions accept `\n`. Carriage-return sequences (`\r\n` and lone `\r`) are normalized to `\n` on input, and all other control characters remain rejected. Categories and account names keep the existing control-character ban. The stored schema version stays at `1`: JSON already encodes newlines, and existing ledgers remain valid.

## Rejected

- Keep rejecting newlines and document a deviation from the CSV export request. Rejected because it violates user story 4 and the explicit quoting and round-trip requirement.
- Allow all control characters in descriptions. Rejected because it weakens validation without a requirement and makes stored text harder to reason about.
- Store escaped literals such as `\\n` and decode only during export. Rejected because it mutates stored text and creates two representations of the same description.

## Why

The feature request asks for text to be preserved as stored and for line breaks to survive CSV parsing. Allowing only `\n`, after normalizing other line-break forms, is the smallest change that meets the requirement while keeping the existing invariant that other control characters are invalid. Descriptions are the only field the CSV contract requires to carry line breaks.

## Consequences

- Description validation must distinguish descriptions from categories and account names.
- Existing tests remain valid; new tests cover acceptance of `\n`, normalization of `\r\n` and `\r`, and continued rejection of other control characters.
- The web add form remains a single-line text input; multi-line descriptions arrive through the CLI or HTTP API. No UI entry change is required by this request.
- The documentation invariants for domain and sections must describe the description exception.
