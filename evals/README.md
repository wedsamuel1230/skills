# Skill trigger evals

`cases.json` is a **static trigger matrix**. For each case it checks:

1. the command file exists in `.opencode/commands/`;
2. the expected skill folder exists with `SKILL.md`;
3. the prompt contains at least one declared trigger.

Run it with `./scripts/eval-skills.sh`. It is deterministic and takes milliseconds.

## What it does not do

It does not call a model, so it cannot prove that an agent will choose the skill. A full behavioural eval would send each prompt to a fresh agent and check the chosen skill or command. That is the next step when a harness supports it:

```bash
omp --model opencode-go/glm-5.3 -p "<prompt>"
```

Record the chosen skill, the expected skill and the result. Treat a mismatch as a trigger bug, not a model bug.

## Behavioural result

`results-2026-11-30.md` records a `judge_batch` run over the 10 prompts: **10/10** matched the expected command. It is a model-judge routing check, not a harness-level trigger test.

`eval-behaviour.sh` reruns the same check against a real `omp` agent. It skips when `omp` is absent, so it is not part of CI.

`results-live-2026-11-30.md` records that live run: **10/10** matched. The first run found a biased prompt (Discover lost to Define); the prompt was fixed and the rerun passed 10/10.

## Why a static matrix still helps

It catches the cheap failures: a renamed command, a deleted skill, a prompt that no longer contains the trigger, or a case added without a matching artifact. It is a contract, not a quality score.

## PCB pipeline evals (2026-12-27)

5 extra trigger cases cover the EasyEDA command and PCB guardrail prompts (placement rules, vision check, JLCPCB capabilities / mandatory numbers); total 15 cases.

`evals/eval-pcb-numbers.sh` is a deterministic eval of the PCB knowledge assets:

- checks the numeric values in `docs/pcb-numbers.json` (JLCPCB fab, IPC-2221, decoupling, MLCC DC bias, BOM/CPL, differential pair, SPI, buck inductor, crystal);
- checks that `docs/pcb-design-guardrails.md`, `docs/pcb-dfm-jlcpcb.md`, `easyeda-official-skill-workflow/RUNBOOK.md` cover the rules and vision check;
- checks the auto-placement screenshot and vision report exist.

Run with `make eval` (or `make eval-pcb`); `scripts/verify.sh` also runs it.
