#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="omp"
DEST=""
COMMANDS_DIR=""
PAYLOAD_DIR=""
DRY_RUN=0
FORCE=0

SKILLS=(
  grilling
  grill-with-docs
  domain-modeling
  to-spec
  to-tickets
  implement
  implement-spec
  tdd
  code-review
  retro
  handoff
  memory-bank-management
  setup-matt-pocock-skills
  writing-plans
  research
  triage
  codebase-design
  writing-for-agents
  easyeda-api
  easyeda-format
  easyeda-agent
  pcb-layout-design
)

usage() {
  cat <<'EOF'
Usage: ./install.sh [--target omp|claude|codex|antigravity|project|all] [--dest PATH] [--commands DIR] [--payload DIR] [--dry-run] [--force]

  --target omp          Install skills and commands for OMP (default)
  --target claude       Install skills and commands for Claude Code
  --target codex        Install skills and commands for Codex
  --target antigravity  Install skills and commands for AntiGravity
  --target project      Install to $PWD/.agents, or --dest PATH
  --target all          Install to omp, claude, codex, antigravity and project
  --dest PATH        Override the project-local destination
  --commands DIR     Copy the slash commands to DIR
  --payload DIR      Copy PIPELINE.md, templates, scripts, evals, bank and commands into DIR
  --dry-run          Print destinations without writing
  --force            Replace an existing skill folder
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --target)
      [ $# -ge 2 ] || { echo "missing value for --target" >&2; exit 2; }
      TARGET="$2"
      shift 2
      ;;
    --dest)
      [ $# -ge 2 ] || { echo "missing value for --dest" >&2; exit 2; }
      DEST="$2"
      shift 2
      ;;
    --commands)
      [ $# -ge 2 ] || { echo "missing value for --commands" >&2; exit 2; }
      COMMANDS_DIR="$2"
      shift 2
      ;;
    --payload)
      [ $# -ge 2 ] || { echo "missing value for --payload" >&2; exit 2; }
      PAYLOAD_DIR="$2"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

case "$TARGET" in
  omp|claude|codex|antigravity|project|all) ;;
  *)
    echo "invalid --target: $TARGET" >&2
    exit 2
    ;;
esac

copy_payload() {
  src="$1"
  dst="$2"
  if [ -e "$dst" ] && [ "$FORCE" -ne 1 ]; then
    echo "  skip existing $dst"
  elif [ -d "$src" ]; then
    cp -R "$src" "$dst"
  else
    cp "$src" "$dst"
  fi
}

dest_for() {
  case "$1" in
    omp) printf '%s\n' "$HOME/.omp/agent/skills" ;;
    claude) printf '%s\n' "$HOME/.claude/skills" ;;
    codex) printf '%s\n' "$HOME/.codex/skills" ;;
    antigravity) printf '%s\n' "$HOME/.gemini/antigravity/skills" ;;
    project) printf '%s\n' "${DEST:-$PWD/.agents/skills}" ;;
  esac
}

commands_dest_for() {
  case "$1" in
    omp) printf '%s\n' "$HOME/.omp/agent/commands" ;;
    claude) printf '%s\n' "$HOME/.claude/commands" ;;
    codex|antigravity) dest_for "$1" ;;
    project) dest_for project ;;
  esac
}

install_commands() {
  target="$1"
  out="$(commands_dest_for "$target")"
  [ -n "$out" ] || return 0
  mkdir -p "$out"
  case "$target" in
    omp|claude)
      for cmd in "$ROOT"/.opencode/commands/*.md; do
        base="$(basename "$cmd")"
        if [ -e "$out/$base" ] && [ "$FORCE" -ne 1 ]; then
          echo "  skip existing $out/$base"
          continue
        fi
        cp "$cmd" "$out/$base"
        echo "  installed command $base"
      done
      ;;
    codex|antigravity|project)
      force_flag=""
      [ "$FORCE" -eq 1 ] && force_flag="--force"
      for cmd in "$ROOT"/.opencode/commands/*.md; do
        python3 "$ROOT/scripts/render-command-skill.py" "$cmd" "$out" $force_flag
      done
      ;;
  esac
  if [ "$target" = "project" ]; then
    raw="$(dirname "$(dest_for project)")/commands"
    mkdir -p "$raw"
    for cmd in "$ROOT"/.opencode/commands/*.md; do
      base="$(basename "$cmd")"
      if [ -e "$raw/$base" ] && [ "$FORCE" -ne 1 ]; then
        echo "  skip existing $raw/$base"
        continue
      fi
      cp "$cmd" "$raw/$base"
      echo "  installed command $base"
    done
  fi
}

if [ "$TARGET" = "all" ]; then
  TARGETS=(omp claude codex antigravity project)
else
  TARGETS=("$TARGET")
fi

for target in "${TARGETS[@]}"; do
  out="$(dest_for "$target")"
  echo "target: $target -> $out"
  if [ "$DRY_RUN" -eq 1 ]; then
    printf '  %s\n' "${SKILLS[@]}"
    continue
  fi

  mkdir -p "$out"
  for skill in "${SKILLS[@]}"; do
    src="$ROOT/$skill"
    dst="$out/$skill"
    if [ ! -f "$src/SKILL.md" ]; then
      echo "missing skill: $src/SKILL.md" >&2
      exit 1
    fi
    if [ -e "$dst" ]; then
      if [ "$FORCE" -eq 1 ]; then
        rm -rf "$dst"
      else
        echo "  skip existing $dst (use --force)"
        continue
      fi
    fi
    cp -R "$src" "$dst"
    echo "  installed $skill"
  done
  install_commands "$target"
done

if [ -n "$COMMANDS_DIR" ]; then
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "commands -> $COMMANDS_DIR"
  else
    mkdir -p "$COMMANDS_DIR"
    cp "$ROOT"/.opencode/commands/*.md "$COMMANDS_DIR"/
    echo "  installed commands in $COMMANDS_DIR"
  fi
fi

if [ -n "$PAYLOAD_DIR" ]; then
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "payload -> $PAYLOAD_DIR"
  else
    mkdir -p "$PAYLOAD_DIR/templates" "$PAYLOAD_DIR/.opencode/commands" "$PAYLOAD_DIR/scripts" "$PAYLOAD_DIR/evals" "$PAYLOAD_DIR/docs"
    for tpl in "$ROOT"/templates/*; do
      copy_payload "$tpl" "$PAYLOAD_DIR/templates/$(basename "$tpl")"
    done
    copy_payload "$ROOT/templates/AGENTS.md" "$PAYLOAD_DIR/AGENTS.kit.md"
    for cmd in "$ROOT"/.opencode/commands/*.md; do
      copy_payload "$cmd" "$PAYLOAD_DIR/.opencode/commands/$(basename "$cmd")"
    done
    copy_payload "$ROOT/scripts/verify-feature.sh" "$PAYLOAD_DIR/scripts/verify-feature.sh"
    copy_payload "$ROOT/scripts/eval-skills.sh" "$PAYLOAD_DIR/scripts/eval-skills.sh"
    copy_payload "$ROOT/scripts/pcb_v5" "$PAYLOAD_DIR/scripts/pcb_v5"
    copy_payload "$ROOT/evals/eval-behaviour.sh" "$PAYLOAD_DIR/scripts/eval-behaviour.sh"
    copy_payload "$ROOT/docs/pcb-numbers.json" "$PAYLOAD_DIR/docs/pcb-numbers.json"
    copy_payload "$ROOT/docs/pcb-design-guardrails.md" "$PAYLOAD_DIR/docs/pcb-design-guardrails.md"
    copy_payload "$ROOT/docs/easyeda-workflow.md" "$PAYLOAD_DIR/docs/easyeda-workflow.md"
    copy_payload "$ROOT/docs/pcb-dfm-jlcpcb.md" "$PAYLOAD_DIR/docs/pcb-dfm-jlcpcb.md"
    for ev in "$ROOT"/evals/*; do
      copy_payload "$ev" "$PAYLOAD_DIR/evals/$(basename "$ev")"
    done
    copy_payload "$ROOT/README.payload.md" "$PAYLOAD_DIR/README.md"
    copy_payload "$ROOT/LICENSE" "$PAYLOAD_DIR/LICENSE"
    copy_payload "$ROOT/NOTICE.md" "$PAYLOAD_DIR/NOTICE.md"
    copy_payload "$ROOT/MANIFEST.md" "$PAYLOAD_DIR/MANIFEST.md"
    mkdir -p "$PAYLOAD_DIR/.agents/skills"
    for skill in "${SKILLS[@]}"; do
      if [ -e "$PAYLOAD_DIR/.agents/skills/$skill" ] && [ "$FORCE" -ne 1 ]; then
        echo "  skip existing $PAYLOAD_DIR/.agents/skills/$skill"
      else
        cp -R "$ROOT/$skill" "$PAYLOAD_DIR/.agents/skills/"
      fi
    done
    if [ ! -d "$PAYLOAD_DIR/memory-bank" ]; then
      mkdir -p "$PAYLOAD_DIR/memory-bank/logs" "$PAYLOAD_DIR/memory-bank/archive" "$PAYLOAD_DIR/memory-bank/plans"
      cp "$ROOT"/memory-bank-management/templates/projectbrief.md "$PAYLOAD_DIR/memory-bank/"
      cp "$ROOT"/memory-bank-management/templates/activeContext.md "$PAYLOAD_DIR/memory-bank/"
      cp "$ROOT"/memory-bank-management/templates/master-plan.md "$PAYLOAD_DIR/memory-bank/"
      cp "$ROOT"/memory-bank-management/templates/daily-log.md "$PAYLOAD_DIR/memory-bank/logs/$(date +%F).md"
      cp "$ROOT"/memory-bank/README.md "$PAYLOAD_DIR/memory-bank/"
      cat > "$PAYLOAD_DIR/memory-bank/SESSION.md" <<EOF
# Session Log

## $(date +%F) — Initialized
**Objective:** Initialize the memory bank for this repo.

**Actions:**
- Created from the skills kit payload.

**Verified:** none (initialization only)

**Status:** ✅ Complete

---
EOF
      touch "$PAYLOAD_DIR/memory-bank/logs/.gitkeep" "$PAYLOAD_DIR/memory-bank/archive/.gitkeep" "$PAYLOAD_DIR/memory-bank/plans/.gitkeep"
    fi
    if [ -e "$PAYLOAD_DIR/PIPELINE.md" ] && [ "$FORCE" -ne 1 ]; then
      echo "  skip existing $PAYLOAD_DIR/PIPELINE.md (use --force)"
    else
      cp "$ROOT/PIPELINE.md" "$PAYLOAD_DIR/PIPELINE.md"
    fi
    echo "  installed payload in $PAYLOAD_DIR"
  fi
fi
