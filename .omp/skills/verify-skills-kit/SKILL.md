---
name: verify-skills-kit
description: Prove the portable skills kit works before claiming a change is done — runs the kit's deterministic verify script, installs into a throwaway HOME, and drives one shipped skill in a real host. Use when a change touches install.sh, scripts/, a SKILL.md, MANIFEST.md, NOTICE.md, or memory-bank/plans/.
---

# Verify the skills kit

A generated skill that was never executed is a draft. Run Doctor, then at least one Drive probe, and
name the output you saw.

## Launch

This repo ships skills; nothing runs as a service. "Launch" means install the kit somewhere clean and
prove the host sees the skills.

```bash
tmp_home=$(mktemp -d)
HOME="$tmp_home" ./install.sh --target omp --commands "$tmp_home/commands"
find "$tmp_home/.omp/agent/skills" -maxdepth 2 -name SKILL.md | wc -l   # expect 28 (21 core + 7 wed-mode pack + 12 wrappers if --target project)
find "$tmp_home/commands" -maxdepth 1 -name '*.md' | wc -l             # expect 12
rm -rf "$tmp_home"
```

Counts come from `install.sh`'s `SKILLS` array and `.opencode/commands/`. If a count differs, the
installer drifted from the tree — fix the array, never the expected number. The Launch block needs no
credentials; the Drive block below does.

## Doctor

Deterministic, ~2 s, no model call:

```bash
./scripts/verify.sh
```

Expect `N passed, 0 failed`, ending with the named checks including `features.json gates`. A single
`FAIL` line names the file and the mismatch. For the plan-level gates only:

```bash
python scripts/verify_feature.py 2027-01-01-wed-mode-system
```

Python >= 3.9 standard library is sufficient; no `uv` is required.

## Drive

Real host, one model call, cheap model. Proves a shipped skill is discoverable and routable.

```bash
tmp_home=$(mktemp -d)
mkdir -p "$tmp_home/.omp/agent"
for f in agent.db agent.db-wal agent.db-shm; do
  [ -e "$HOME/.omp/agent/$f" ] && ln -s "$HOME/.omp/agent/$f" "$tmp_home/.omp/agent/$f"
done
HOME="$tmp_home" ./install.sh --target omp >/dev/null
HOME="$tmp_home" omp -p --model opencode-go/deepseek-v4.1-flash \
  "Which loaded skills could stress-test a plan? Name them, then stop."
rm -rf "$tmp_home"
```

Expect `grilling` and `grill-with-docs` named. The `agent.db` symlink carries credentials into the
throwaway HOME; without it the run stops at `/login`. A skill absent from the list is either not in
`install.sh`'s `SKILLS` array or its `SKILL.md` is nested deeper than one level.

For a routing probe on content, point the prompt at a real file:

```bash
HOME="$tmp_home" omp -p --model opencode-go/deepseek-v4.1-flash \
  "Review scripts/verify.sh for correctness. Name the skill you used first."
```

Expect `code-review`. Record host, model, exact prompt, observed route, output excerpt, and what you
did not test — a clean route is not proof the body was followed.

## Evidence

Put in the SESSION entry's `Verified` field:

- the `N passed, 0 failed` line from `./scripts/verify.sh`;
- your Launch counts and Drive probe's named skills;
- anything you could not test, named as untested rather than omitted.

## Cleanup

Every probe uses `mktemp -d`; delete it. Nothing writes into the repo. `scripts/verify.sh` leaves only
`/tmp/mb-validate.log`.

## Helpers

```bash
./scripts/verify.sh                                  # full kit gate
./scripts/verify-feature.sh [plan-dir]               # features.json gates only
./install.sh --target omp --dry-run                  # what would be installed
grep -c '' NOTICE.md                                 # notice size
ls templates/*.md | wc -l; ls .opencode/commands/*.md | wc -l
```
