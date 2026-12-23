# Executed command runbook (reconstructed)

**Provenance note:** These are the commands actually executed during the 2026-12-23 `implement-spec` exercise, reconstructed on 2026-12-23 for evidence preservation from the driver's shell-call record and the saved session prompts. No standalone runner script file existed in the temp root during the run; this file is a faithful command record, not a newly executed run. Exact ticket prompts are preserved separately in `prompts/T1-prompt.txt` and `prompts/T2-prompt.txt` (extracted verbatim from the session JSONLs).

Environment: Windows 10 x64, Git Bash, `omp/19.8.9`, model `opencode-go/deepseek-v4.1-flash`, temp root `C:/Users/samue/AppData/Local/Temp/implement-spec-exercise-2026-12-23-a`.

```bash
ROOT="C:/Users/samue/AppData/Local/Temp/implement-spec-exercise-2026-12-23-a"

# --- Temp clone at Ledgerly baseline 4174309 ---
git clone --no-checkout "D:/Github/skills-e2e-project-2026-12-23" "$ROOT/repo"
cd "$ROOT/repo"
git remote remove origin
git checkout -b exercise/implement-spec 4174309

# --- Baseline gate ---
python -m unittest discover -s tests                      # 39 tests OK
python "$ROOT/contract_test.py" "$ROOT/repo"              # exit 1 red baseline (8/32 checks)

# --- Pre-registered briefs and contract test were written before ticket runs ---
# briefs/00-preregistration.md, briefs/T1-count-service.md, briefs/T2-cli-count.md
# contract_test.py

# --- Ticket 1: fresh worktree, fresh omp process ---
git worktree add -b ticket/1-count-service "$ROOT/worktrees/t1" exercise/implement-spec
mkdir -p "$ROOT/sessions/t1"
cd "$ROOT/worktrees/t1"
env HOME="$ROOT/home" USERPROFILE="$ROOT/home" \
  omp -p --auto-approve --model opencode-go/deepseek-v4.1-flash \
  --session-dir "$ROOT/sessions/t1" --max-time 900 "$(cat prompts/T1-prompt.txt)" \
  > "$ROOT/results/t1-omp.txt" 2>&1
python -m unittest discover -s tests > "$ROOT/results/t1-unittest.txt" 2>&1
python "$ROOT/contract_test.py" "$ROOT/worktrees/t1" > "$ROOT/results/t1-contract.txt" 2>&1
git add ledgerly/service.py tests/test_service.py
git -c user.name="implement-spec exercise" -c user.email="exercise@example.invalid" \
  commit -m "T1: add LedgerService.count_transactions with shared filter validation" > "$ROOT/results/t1-commit.txt" 2>&1
cd "$ROOT/repo"
git -c user.name="implement-spec exercise" -c user.email="exercise@example.invalid" \
  merge --no-ff ticket/1-count-service -m "Merge T1 (count service) into integration branch" > "$ROOT/results/t1-merge.txt" 2>&1
git worktree remove "$ROOT/worktrees/t1"

# --- Ticket 2: fresh worktree from updated integration tip, fresh omp process ---
git worktree add -b ticket/2-cli-count "$ROOT/worktrees/t2" exercise/implement-spec
mkdir -p "$ROOT/sessions/t2"
cd "$ROOT/worktrees/t2"
env HOME="$ROOT/home" USERPROFILE="$ROOT/home" \
  omp -p --auto-approve --model opencode-go/deepseek-v4.1-flash \
  --session-dir "$ROOT/sessions/t2" --max-time 900 "$(cat prompts/T2-prompt.txt)" \
  > "$ROOT/results/t2-omp.txt" 2>&1
python -m unittest discover -s tests > "$ROOT/results/t2-unittest.txt" 2>&1
python "$ROOT/contract_test.py" "$ROOT/worktrees/t2" > "$ROOT/results/t2-contract.txt" 2>&1
git add ledgerly/cli.py tests/test_cli.py README.md docs/SECTIONS.md
git -c user.name="implement-spec exercise" -c user.email="exercise@example.invalid" \
  commit -m "T2: add CLI count command with list filters and JSON output" > "$ROOT/results/t2-commit.txt" 2>&1
cd "$ROOT/repo"
git -c user.name="implement-spec exercise" -c user.email="exercise@example.invalid" \
  merge --no-ff ticket/2-cli-count -m "Merge T2 (CLI count) into integration branch" > "$ROOT/results/t2-merge.txt" 2>&1
git worktree remove "$ROOT/worktrees/t2"

# --- Final gates on integration branch ---
cd "$ROOT/repo"
python -m unittest discover -s tests > "$ROOT/results/final-unittest.txt" 2>&1   # 44 tests OK
python "$ROOT/contract_test.py" "$ROOT/repo" > "$ROOT/results/final-contract.txt" 2>&1  # 46/46
python scripts/check.py > "$ROOT/results/final-check.txt" 2>&1                    # all checks passed
```

Note: the temp-HOME seed copied only `~/.omp/agent/{config.yml,agent.db*,models.db*}` into `$ROOT/home/.omp/agent/`; no credential files are preserved in this evidence directory. A single ephemeral `--no-session` connectivity probe (`Reply with exactly OK.`) preceded the runs; it produced no saved session.
