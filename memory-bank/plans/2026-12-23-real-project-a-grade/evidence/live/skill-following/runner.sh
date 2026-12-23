#!/usr/bin/env bash
# Skill-following A/B runner. Usage: runner.sh <control|kit> <trial>
set -u
ARM="$1"; N="$2"
TW="C:/Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9"
SF="D:/Github/skills/memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following"
OUT="$SF/runs/${ARM}-t${N}"
WORK="$TW/skillfollow/${ARM}-t${N}"
PROJ="$WORK/project"
HOME_DIR="$WORK/home"
MODEL="opencode-go/deepseek-v4.1-flash"

rm -rf "$OUT" "$WORK"
mkdir -p "$OUT" "$PROJ" "$HOME_DIR/.omp/agent"

# Fresh Ledgerly baseline 4174309
git -C D:/Github/skills-e2e-project-2026-12-23 archive 4174309 | tar -x -C "$PROJ"

# Fresh isolated temp home: auth/config only, 0 skills by default
cp ~/.omp/agent/agent.db* "$HOME_DIR/.omp/agent/" 2>/dev/null || true
cp ~/.omp/agent/config.yml "$HOME_DIR/.omp/agent/"

if [ "$ARM" = "kit" ]; then
  python D:/Github/skills/install.py --target omp --home "$HOME_DIR" \
    --payload "$PROJ" --commands "$PROJ/.agents/commands" > "$OUT/install.log" 2>&1
  echo "$?" > "$OUT/install.rc"
fi

manifest() {
  (
    cd "$PROJ" || exit 1
    find . -type f \
      ! -path '*/__pycache__/*' ! -name '*.pyc' ! -path '*/.pytest_cache/*' \
      -printf '%P\n' | LC_ALL=C sort | while IFS= read -r rel; do
        sha256sum -- "$rel"
      done
  )
}
manifest > "$OUT/before.sha"

cp "$SF/prompt.txt" "$OUT/prompt.txt"
START=$(date -u +%Y-%m-%dT%H:%M:%SZ)
START_MS=$(date +%s)
(
  cd "$PROJ" || exit 99
  HOME="$HOME_DIR" USERPROFILE="$HOME_DIR" timeout 360 \
    omp -p --no-session --auto-approve --mode json \
      --model "$MODEL" --max-time 300 "$(cat "$SF/prompt.txt")" \
      > "$WORK/session.jsonl" 2> "$WORK/session.err"
)
RC=$?
END=$(date -u +%Y-%m-%dT%H:%M:%SZ)
END_MS=$(date +%s)
ELAPSED=$((END_MS-START_MS))
echo "$RC" > "$OUT/exit_code"
echo "$START" > "$OUT/start"
echo "$END" > "$OUT/end"
echo "$ELAPSED" > "$OUT/elapsed"
{
  echo "arm=$ARM"
  echo "trial=$N"
  echo "model=$MODEL"
  echo "harness=$(omp --version 2>/dev/null | head -1)"
  echo "date=$(date -u +%Y-%m-%d)"
  echo "command=omp -p --no-session --auto-approve --mode json --model $MODEL --max-time 300 <prompt>"
} > "$OUT/meta.txt"

manifest > "$OUT/after.sha"
if [ -f "$WORK/session.err" ]; then cp "$WORK/session.err" "$OUT/session.err"; fi
if [ -f "$WORK/session.jsonl" ]; then
  gzip -c "$WORK/session.jsonl" > "$OUT/session.jsonl.gz"
  jq -r 'select(.type=="message_end" and .message.role=="assistant") | .message.content[]? | select(.type=="text") | .text' "$WORK/session.jsonl" > "$OUT/final.txt" 2>/dev/null || true
  jq -c 'select(.type=="message_end" and .message.role=="assistant") | .message.content[]? | select((.type=="toolCall") or (.type=="tool_call")) | {name:(.name//.toolName), path:(.arguments.path // .input.path // null)}' "$WORK/session.jsonl" > "$OUT/tools.ndjson" 2>/dev/null || true
fi
# Grade (grader reads session.jsonl.gz when session.jsonl is absent)
python "$SF/grader.py" run "$OUT" > "$OUT/grade.json"
echo "$ARM t$N: exit=$RC elapsed=${ELAPSED}s pass=$(jq -r '.pass' "$OUT/grade.json") grilling_reads=$(jq -r '.grilling_skill_reads' "$OUT/grade.json") questions=$(jq -r '.question_markers' "$OUT/grade.json") cues=$(jq -r '.blocks_with_cue' "$OUT/grade.json")"
