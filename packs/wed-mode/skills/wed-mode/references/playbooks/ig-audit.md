# IG audit playbook

Use for an Instagram profile, content or performance audit and its action
plan. Do not use for automatic posting, buying followers or scraping behind a
login without exact Wed confirmation.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Access and scope | Account handle, audience, date range and data source/exports are recorded | Unclear account, date range or unconfirmed login/scrape |
| G1 Metric definitions | Each metric has a formula and source; sample is stated | Undefined or invented numbers |
| G2 Profile/positioning | Profile fields reviewed from current evidence (bio, link, highlights, pinned) | Profile reviewed from memory only |
| G3 Content audit | Top/bottom posts, formats, hooks and cadence analyzed with sample and dates | Cherry-picked or undated screenshots |
| G4 Benchmark and plan | Prioritized experiments with owner, metric and review date | Vague advice with no measurable action |
| G5 Measurement/guardrail | Baseline and review date recorded; no auto publish/ad/purchase | Ungated login, publish, ad spend or purchase |

## Owner

- **Wed**: account access/login, brand decisions, publishing, ad spend,
  purchases and data sharing.
- **Agent**: data extraction from provided exports, calculations, audit
  findings and experiment plan.

## Steps (copy verbatim into todo)

1. Record handle, niche/goal, audience, date range and available data sources (exports, screenshots, analytics).
2. Confirm access method; require exact-item Wed confirmation before login, connecting an account or scraping.
3. Define metrics and formulas (for example engagement rate = interactions / reach) and state sample size.
4. Review profile evidence: name, bio, link, highlights, pinned posts and visual consistency with dated captures.
5. Audit content: rank top/bottom posts, formats, hooks, posting cadence and saves/shares; label each observation.
6. Separate verified data from inference and unknown; do not fill gaps with guessed numbers.
7. Produce 3-7 prioritized experiments, each with hypothesis, action, metric, owner and review date.
8. Record baseline values and the date to re-check results; avoid promising outcomes.
9. Require exact-item Wed confirmation before publish, ad spend, purchase, login or remote write.
10. Report PASS/FAIL/BLOCKED, data limitations and what would change the conclusion.

## Verification surface

- Dated analytics exports or screenshots; every number traceable to a source.
- Reproducible metric calculations from exported values with formulas.
- Profile fields verified by current capture/readback.
- Action plan with measurable metrics and review date.
- No account changes or publishing without recorded Wed confirmation.

## What must be logged

- Handle, date range, data sources and capture/export dates.
- Metric definitions/formulas, sample size and calculation results.
- Verified facts vs inference vs unknown for each finding.
- Top/bottom post evidence and any content omitted from the sample.
- Experiment plan with owner, metric and review date.
- Exact dangerous-operation confirmations/blockers.

## Routing hints

Use research/explain skills only per their invocation type. Label sources per
`explain-wed-skills` rules (`VERIFIED`, `INFERENCE`, `UNKNOWN`) and record
receipts per
[../contracts/verification-receipts.md](../contracts/verification-receipts.md).
