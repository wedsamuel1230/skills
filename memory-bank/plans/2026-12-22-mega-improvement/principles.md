# Principles

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22

Non-negotiables every later stage is evaluated against.

| # | Principle | Machine check | Manual check |
|---|---|---|---|
| P1 | Stdlib-only tooling (Python >=3.9); no `uv`, network or `/tmp` required for local checks | `scripts/verify.py` imports only stdlib and runs offline; static import scan | Review new scripts for third-party imports |
| P2 | Copy-only distribution; never run skill-provided scripts or `npx`/`skills.sh` | Verify scans install paths for `npx`/`skills.sh`; installer tests assert copied files only | README warning present |
| P3 | Upstream skill bodies are immutable snapshots; local descriptions only via documented overrides | Sync `--check` + body hash check against upstream/override map | NOTICE documents adaptation |
| P4 | Gates fail closed on missing, blank, pending or malformed artifacts | `verify_feature.py` fails on `passes:false`/missing gate; validator rejects blank artifacts | Review gate behavior |
| P5 | No unqualified `done`: every status flip names command + result | `features.json` evidence in `verification.md`; SESSION `Verified` field check | Fresh-context reviewer against exact commit |
| P6 | Live/parked questions are not claimed as verified | Results file lists parked live runs; docs mark unverified claims | Review S/A-grade claims |
| P7 | One implementation, thin wrappers; no shell-only cross-platform logic | Verify checks wrappers delegate; CI runs 3 OSes | Review wrapper contents |
| P8 | Human review for plans, sync diffs and merges; no remote push without Wed | Sync workflow opens PR; no direct push to main | Confirm before any push |
