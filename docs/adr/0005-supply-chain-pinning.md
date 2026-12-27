# ADR 0005: Supply-chain pinning and reviewed sync

**Status:** Accepted (2026-12-22)

## Context

`sources.json` used the movable `ref: "main"` for every source and persisted no upstream commit or tree hash. The weekly sync workflow had `contents: write` and pushed directly to `main` without review. Workflows ran only on `ubuntu-latest` with actions pinned to floating tags (`actions/checkout@v4`, `astral-sh/setup-uv@v5`). Only 1 of 18 skill folders shipped a `LICENSE`, and two skills lacked `agents/openai.yaml`. In December 2026 JFrog reported a campaign of roughly 10,000 malicious skills distributed through auto-running install scripts, including a spoofed trending skill.

## Decision

- Pin each `sources.json` ref to a full commit SHA and record upstream tree hashes in `sources.lock.json`.
- Weekly sync opens a human-reviewed PR (or equivalent review gate) instead of auto-pushing `main`; the PR records upstream SHAs and the diff.
- CI matrix covers `ubuntu-latest`, `macos-latest`, `windows-latest`; actions are pinned to full commit SHAs; CI runs verify plus an installer smoke test and a normalized tree-parity check.
- Ship per-skill `LICENSE` files matching upstream terms; add missing `agents/openai.yaml` metadata for bundled skills.
- Add an explicit copy-only supply-chain warning to `README.md`; reject `skills.sh`/`npx` distribution and auto-run skill install scripts.
- Release bookkeeping: `CHANGELOG.md` at 0.3.0, plugin version aligned, rebuilt zip, fresh plain-agent rating after verification.

## Consequences

- Every bundled file is traceable to an immutable upstream commit and tree hash.
- Upstream updates cannot reach users without human review.
- SHA-pinned actions do not get Dependabot alerts; the pinned tag/SHA must be recorded and updated on a schedule.
- Single-folder copies retain licence notices.
- Sync needs write permission only to open PRs/branches, not push to protected main.

## Links

- `memory-bank/plans/2026-12-22-mega-improvement/research/primary-sources-2026-12-22.md` (findings 16, 17)
- `memory-bank/plans/2026-12-22-mega-improvement/research/repo-audit-2026-12-22.md` (gaps 21, 22, 24, 25, 26)
- JFrog LeaderboardCoup: <https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/>
- GitHub Actions hardening: <https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions>
