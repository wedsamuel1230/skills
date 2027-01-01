---
name: setup-wed-skills
description: "Manual. Configure one wed-mode repo config: tracker, labels, docs, model roles and dangerous boundaries. Do not use for running the pipeline or triage. 廣東話：一次過設定 wed-mode。"
disable-model-invocation: true
---

# Setup wed-mode skills

Configure a repo once for the `wed-mode` pack. This skill is manual: Wed runs
it. It writes **one** file, `docs/agents/wed-config.json`, after inspecting
the repo and confirming every value with Wed.

Do not use this skill to run the pipeline, triage issues, install skills,
write code or create a second config. Other wed-mode skills read only
`docs/agents/wed-config.json`.

## Process

### 1. Inspect the repo

Read what exists; do not assume:

- `git remote -v` and `.git/config`: GitHub, GitLab or no remote?
- `AGENTS.md`, `CLAUDE.md`, `README.md`: project conventions and agent notes.
- `GLOSSARY.md`, `docs/adr/` or `docs/decisions/`, `CONTEXT.md` or
  `docs/agents/domain.md`: existing domain-doc layout.
- `docs/agents/`: an existing `wed-config.json`? Treat it as the file to edit,
  never duplicate it.
- Issue tracker hints: `.github/`, existing labels, `.scratch/`, issue links
  in docs.
- `docs/agents/wed-config.json` values already present (if any).
- The repo template `templates/wed-config.json` and defaults from
  `python scripts/wed_config.py --show-defaults` (read-only).

Summarize what exists and what is missing. Do not write yet.

### 2. Confirm with Wed

Present one compact proposed config covering:

- **Tracker**: a non-empty tracker string (for example `local`,
  `github:<owner>/<repo>` or `gitlab:<project>`).
- **Labels**: a non-empty mapping of label role to tracker label string (the
  repo default is `wed/discipline`, `wed/stage`, `wed/risk`; match existing
  labels when the repo uses others).
- **Docs**: relative paths for `adr`, `glossary` and `domain`.
- **Model roles**: confirmed model slugs for `code`, `judgment` and `review`.
- **Dangerous boundaries**: operations that always require exact-item Wed
  confirmation - include `install`, `delete`, `purchase`, `login`, `publish`,
  `register`, `order`, `push` and `remote_write`.
- **Jev auto policy** (`jev_auto`): default `enabled: false`, scope
  `[playbook_pick, level_classify]`. Enable only when Wed explicitly approves
  after a recorded live shadow promotion gate; require non-empty
  `approved_by`, `approved_at` (`YYYY-MM-DD`) and `evidence`.

Ask Wed to confirm the proposal and, separately, each model slug. **Never
write a model slug you have not confirmed with Wed.** The validator rejects
placeholder slugs (`<model>`, `TBD`, `todo`, `placeholder`, etc.) and
secret-looking values. If a value is unknown or ambiguous, ask; low
confidence goes to Wed, not to a guess. Do not store secrets, API keys, tokens
or passwords in the config or in the chat summary.

### 3. Write or edit the single config

- Path: `docs/agents/wed-config.json` (relative to repo root). Nothing else.
- If it does not exist, start from the repo template
  `templates/wed-config.json` (or inspect the write-template CLI described
  below) and fill in the confirmed values.
- If it exists, read it and edit **in place**. Preserve Wed-confirmed values
  that have not changed. Show Wed the diff; never overwrite silently and never
  write a second config beside it.
- **Idempotent default**: if the existing config already has the confirmed
  values, make no change and report "no changes". Re-running setup must not
  churn the file.
- Remove any unconfirmed placeholder before finishing; leave no placeholder
  or `null` model slug in the saved repo config.

The canonical template is `templates/wed-config.json` and the canonical
validator is `scripts/wed_config.py`, both at the repo root. They are shared
kit support, not duplicated inside this skill folder.

### 4. Validate

Run the stdlib-only validator (Python 3.9+) from the repo root:

```bash
python scripts/wed_config.py --validate docs/agents/wed-config.json
```

`--validate` with no path validates the default `docs/agents/wed-config.json`.
The script exits `0` when valid and `1` on a missing file, invalid JSON or
invalid config, printing concrete errors. Fix and re-run; record the fresh
command output as the verification receipt.

The template itself validates cleanly; other CLI forms include
`python scripts/wed_config.py --show-defaults` and
`python scripts/wed_config.py --write-template PATH` (use `--force` only when
Wed has confirmed replacing an existing file). Prefer editing the existing
config in place rather than regenerating it.

### 5. Report

Report the config path, the values written (no secrets), the validation
command and result, and status `PASS` / `FAIL` / `BLOCKED`. If validation
failed or Wed has not confirmed a value, report `FAIL` or `BLOCKED` - never
claim success without the fresh validation output.

## Config fields

| Field | Shape | Notes |
|---|---|---|
| `version` | `1` | Fixed schema version (`schema_version` is not used) |
| `tracker` | non-empty string | For example `local`, `github:<owner>/<repo>` or `gitlab:<project>` |
| `labels` | non-empty object of name -> label string | Default mapping: `discipline` -> `wed/discipline`, `stage` -> `wed/stage`, `risk` -> `wed/risk` |
| `docs` | `{adr, glossary, domain}` | Relative paths such as `docs/adr`, `docs/glossary.md`, `docs/domain` |
| `model_roles` | `{code, judgment, review}` | Confirmed model slugs; placeholders and unconfirmed values fail validation |
| `dangerous_boundaries` | non-empty array of unique strings | Include `install`, `delete`, `purchase`, `login`, `publish`, `register`, `order`, `push`, `remote_write` |
| `jev_auto` | optional `{enabled, scope, approved_by?, approved_at?, evidence?}` | Scope only `playbook_pick` + `level_classify`; when `enabled: true`, approval fields and `YYYY-MM-DD` date are required |

No secrets, tokens, passwords, API keys or credentials anywhere in the file;
the validator rejects secret-looking keys and values.

## Hard rules

- Confirm with Wed before writing; never write an unconfirmed model slug.
- One config path only: `docs/agents/wed-config.json`.
- Idempotent default: unchanged values mean no file churn.
- Edit an existing config; do not duplicate it.
- No secrets in config, logs or chat.
- Other skills read only this config; they do not create another.
- Do not run the pipeline, triage or install skills from here.
- If validation cannot run or fails, report `BLOCKED`/`FAIL`, not `PASS`.
