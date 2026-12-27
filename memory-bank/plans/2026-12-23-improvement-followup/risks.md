# Risks: improvement follow-up

| ID | Risk | Likelihood | Impact | Mitigation / status |
|---|---|---|---|---|
| R1 | Stale claims recur after docs/evidence edits | High | Medium | T01 adds docs-claims check; keep historical/raw untouched; rerun full suite after every ticket |
| R2 | Description trimming breaks trigger/outcome evals | Medium | High | Only edit `overrides/descriptions.json`; run static 66/66 and outcome 7/0/0; keep trigger phrases and measure tokens |
| R3 | `export-ignore` changes archive size/parity or breaks install docs | Medium | High | Test `git archive` in temp; update parity/sidecar rules; verify payload and fresh clone; keep evidence in repo |
| R4 | Verifier split changes check behavior | Medium | High | Move code verbatim, preserve imports/CLI, run full suite before/after each extraction; file-length allowlist |
| R5 | Free models unavailable/rate-limited | High | Medium | Check availability before run; use local/free only; park with exact evidence if unavailable; never fabricate |
| R6 | Eval tasks biased or non-deterministic | Medium | High | 20 executable tasks from real failure history; fixed seeds/temp clones; code verifiers; record prompt hash/model/date |
| R7 | Rating inflation or overfit to rater | Medium | High | Fresh-context reviewer; honest limits; no Grade A claim; record criteria/evidence and model boundaries |
| R8 | Push/remote side effects | Low | High | No push without Wed confirmation; temp dirs only for installs/evals |
| R9 | Repo bloat worsens while adding plan artifacts | Medium | Medium | Keep new plan concise; T03 layers evidence; update metrics; avoid duplicate rating prose |
