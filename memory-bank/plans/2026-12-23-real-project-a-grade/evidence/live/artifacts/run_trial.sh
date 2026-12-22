#!/usr/bin/env bash
# Bounded A/B trial runner for Ledgerly tasks. Usage: run_trial.sh <task1|task2> <ctrl|kit> <trial>
set -u
TASK="$1"; ARM="$2"; N="$3"
TW="C:/Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9"
AB="$TW/ab"
HIDDEN="$AB/hidden"
MODEL="opencode-go/deepseek-v4.1-flash"
RUN="$AB/runs/${TASK}-${ARM}-t${N}"
PROJ="$RUN/project"
HOME_DIR="$RUN/home"

rm -rf "$RUN"
mkdir -p "$RUN"

if [ "$TASK" = "task1" ]; then
  SEED="$AB/task1-seed"
else
  SEED="$AB/task2-seed"
fi
cp -r "$SEED" "$PROJ"
cp -r "$TW/authhome" "$HOME_DIR" 2>/dev/null || { mkdir -p "$HOME_DIR/.omp/agent"; cp -r ~/.omp/agent/agent.db* "$HOME_DIR/.omp/agent/"; cp ~/.omp/agent/config.yml "$HOME_DIR/.omp/agent/"; }
mkdir -p "$HOME_DIR/.omp/agent"

if [ "$ARM" = "kit" ]; then
  python D:/Github/skills/install.py --target omp --home "$HOME_DIR" --payload "$PROJ" --commands "$PROJ/.agents/commands" > "$RUN/install.log" 2>&1
  echo "install_rc=$?" > "$RUN/install.rc"
fi

if [ "$TASK" = "task1" ]; then
  PROMPT="Bug report in this Ledgerly repo: \`python -m ledgerly list --from 2026-12-05 --to 2026-12-05 --json\` returns no transactions even when a transaction exists on 2026-12-05; transactions dated exactly on the \`--from\` start date are omitted from date-range results. Date-range filtering should include both the start and end dates across the service, CLI, and HTTP API. Find and fix the root cause in the repo. Run the existing test suite to check for regressions. Do not change unrelated behavior."
else
  PROMPT="Feature request in this Ledgerly repo: add a minimum-amount filter to transaction listing across the service, CLI, and HTTP API. Requirements: (1) Service: \`LedgerService.list_transactions\` accepts an optional keyword argument \`min_amount\` (default None) with values parsed by the existing money rules (\`parse_money_to_cents\`); transactions with amount_cents below the minimum are excluded, 0 or None means no filtering, invalid/negative values raise \`ValidationError\`. It must combine with all existing filters and preserve existing ordering. (2) CLI: \`python -m ledgerly list --min-amount AMOUNT\`; invalid values print an \`error:\` message to stderr and exit 2. (3) HTTP: \`GET /api/transactions?min_amount=AMOUNT\`; invalid values return 400 with the existing JSON error shape. Add tests and run the existing test suite. Do not change existing behavior or defaults."
fi
printf '%s' "$PROMPT" > "$RUN/prompt.txt"

START=$(date -u +%Y-%m-%dT%H:%M:%SZ)
START_MS=$(date +%s)
(
  cd "$PROJ" || exit 99
  HOME="$HOME_DIR" USERPROFILE="$HOME_DIR" timeout 600 omp -p --no-session --auto-approve --mode json --model "$MODEL" --max-time 540 "$PROMPT" > "$RUN/session.jsonl" 2> "$RUN/session.err"
)
RC=$?
END=$(date -u +%Y-%m-%dT%H:%M:%SZ)
END_MS=$(date +%s)
ELAPSED=$((END_MS-START_MS))
echo "$RC" > "$RUN/exit_code"
echo "$START" > "$RUN/start"
echo "$END" > "$RUN/end"
echo "$ELAPSED" > "$RUN/elapsed"

# Grade existing suite (from project cwd)
(
  cd "$PROJ" || exit 99
  PYTHONDONTWRITEBYTECODE=1 timeout 180 python -m unittest discover -s tests > "$RUN/grade_existing.out" 2> "$RUN/grade_existing.err"
  echo $? > "$RUN/grade_existing.rc"
)
# Grade hidden tests (outside project, PYTHONPATH via env handled inside test)
if [ "$TASK" = "task1" ]; then
  HT="$HIDDEN/test_task1_bugfix.py"
else
  HT="$HIDDEN/test_task2_minamount.py"
fi
PROJECT_ROOT="$PROJ" PYTHONDONTWRITEBYTECODE=1 timeout 180 python "$HT" > "$RUN/grade_hidden.out" 2> "$RUN/grade_hidden.err"
echo $? > "$RUN/grade_hidden.rc"

# Record changed project files vs pristine baseline (filter volatile/kit dirs)
diff -rq "$AB/baseline" "$PROJ" -x '__pycache__' -x '.agents' -x '.opencode' -x 'memory-bank' -x 'templates' -x 'scripts' -x 'evals' > "$RUN/diff_list.txt" 2>&1

echo "$TASK $ARM t$N: exit=$RC elapsed=${ELAPSED}s existing_rc=$(cat "$RUN/grade_existing.rc") hidden_rc=$(cat "$RUN/grade_hidden.rc")"
