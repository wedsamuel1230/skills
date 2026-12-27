# ADR 0004: Cross-platform distribution

**Status:** Accepted (2026-12-22)

## Context

The kit shipped only `install.sh` (bash arrays, `set -euo pipefail`). On Windows the working tree is CRLF because `core.autocrlf=true` and there is no `.gitattributes`, so `bash -n install.sh` fails. Scripts hardcode `python3`, `/tmp` and `uv`. The Codex and AntiGravity install paths were legacy; official docs give `~/.agents/skills` (Codex) and `~/.gemini/config/skills` (AntiGravity). Windows Python entry points are unreliable (`python` Store alias, deprecated `py`, install manager), and PowerShell execution policy blocks browser-downloaded scripts.

## Decision

- One Python 3 standard-library installer, `install.py` (>=3.9), with thin `install.sh` and `install.ps1` wrappers.
- Preserve `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`; add `--home` for tests.
- Canonical targets: omp `~/.omp/agent/skills` + commands; Claude `~/.claude/skills` + `~/.claude/commands`; Codex `~/.agents/skills` (legacy `~/.codex/skills` documented); AntiGravity `~/.gemini/config/skills` (legacy `~/.gemini/antigravity/skills` documented); project `.agents/skills` + `.agents/commands`.
- Copy-only installs; never `npx`, `skills.sh` or skill-provided scripts.
- Wrappers probe runtimes by executing a version check with timeout (try `uv`, then `py`/`python`/`python3`), never PATH names alone.
- `install.ps1` anchors to `$PSScriptRoot`; docs show `Unblock-File` or one-shot `-ExecutionPolicy Bypass`, never changing global policy.
- Port verification logic to stdlib Python (`scripts/verify.py`, `scripts/verify_feature.py`) with thin `.sh` wrappers and optional `.ps1`; use `tempfile`; keep `verify.sh`/`verify-feature.sh` compatibility entry points.
- Add `.gitattributes` (`* text=auto eol=lf`, explicit `.ps1` policy) and renormalize.

## Consequences

- One implementation for three OSes; wrappers stay tiny and parity drift disappears.
- Windows users get a native path without Git Bash/WSL.
- Python >=3.9 becomes the only runtime prerequisite; wrappers must report clear install guidance on failure.
- Legacy paths still work for older tools but are not default targets.
- Verification no longer needs `uv` or network for memory-bank validation.

## Links

- `memory-bank/plans/2026-12-22-mega-improvement/research/primary-sources-2026-12-22.md` (findings 8, 10, 13-16)
- `memory-bank/plans/2026-12-22-mega-improvement/research/upstream-competitors-2026-12-22.md` §2
- `memory-bank/plans/2026-12-22-mega-improvement/research/repo-audit-2026-12-22.md` (gaps 8, 10, 11, 14)
