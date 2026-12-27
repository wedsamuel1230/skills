---
name: verify-{{APP_SLUG}}
description: "Use when verifying {{APP}} after a change: launches it, runs diagnostics, drives its features, records evidence and cleans up. Do not use for unrelated apps, general code review or planning."
disable-model-invocation: true
---

# Verify {{APP}}

**App:** {{APP}}
**Slug:** {{APP_SLUG}}
**Created:** {{DATE}}

## Overview

Project-local verification playbook for **{{APP}}**. Use it after changes to prove the app launches, behaves as required and has not regressed. Record evidence for every check; keep scripted proof separate from manual or hardware proof.

## Launch

- Build and start commands for {{APP}}:
- Required environment, config or fixtures:
- Expected healthy state (URL, window, log line, device signal):
- Known preconditions or ports:

## Doctor

Run these diagnostics before driving the app; each should fail automatically when unhealthy.

- Runtime and dependency versions:
- Config, schema or migration checks:
- Connectivity, port or device presence checks:
- Log/trace locations and expected clean startup signal:

## Drive

Exercise the main user or API paths after launch:

- Primary happy path steps and expected results:
- Error and edge-case paths:
- Inputs, accounts or test data needed:
- What to capture after each path (output, screenshot, log excerpt):

## Evidence

Record each check with the command or observation, the result, and the date/operator. Never present manual evidence as automated proof.

### Scripted evidence

Checks a machine can run and that can fail automatically:

- Command or test:
- Expected passing output / exit code:
- Where the result is recorded:

### Human/hardware evidence

Manual measurements, HIL, oscilloscope/logic-analyzer traces, visual inspection or physical checks:

- Check to perform manually:
- Measurement or observation and acceptance threshold:
- Operator, date and tool used:

Label every item in this section as **manual**; it cannot be graded as automated proof.

## Cleanup

- Stop processes and release devices:
- Reset state, temp files or fixtures:
- Restore config or hardware settings:
- Note any leftover risk or parked question:

## Feature map / regression

| Feature | Scripted check | Manual / hardware check | Last result (date, operator) |
|---|---|---|---|
| | | | |

Regression rule: rerun the listed scripted checks after each relevant change. A newly found bug gets a check that fails on the old code before the fix, placed at the cheapest layer that catches it (architecture -> types -> lint -> test -> docs).
