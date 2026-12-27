# Auditable artifacts manifest (2026-12-23)

Preserved copies of the artifacts used for the harness session and task-level
A/B evidence. Source temp directory:
`C:/Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/` (still present when this
manifest was created; artifacts were copied from it, **not reconstructed**).

## What was copied

- `hidden/test_task1_bugfix.py`, `hidden/test_task2_minamount.py`: full hidden
  grading test code (originally at `<temp>/ab/hidden/`).
- `run_trial.sh`: exact A/B runner script (`<temp>/ab/run_trial.sh`).
- `task1-injection.diff`: exact injected bug diff (`<temp>/ab/task1-injection.diff`).
- `task1-reference.diff`, `task2-reference.diff`: generated reference-fix diffs
  from `<temp>/ab/baseline/ledgerly` vs `<temp>/ab/task1-ref/ledgerly` and
  `<temp>/ab/task2-ref/ledgerly` (used to validate hidden tests before model runs;
  not model output).
- `runs/<run>/`: per-run `prompt.txt`, `start`, `end`, `elapsed`, `exit_code`,
  `diff_list.txt`, `grade_existing.{err,out,rc}`, `grade_hidden.{err,out,rc}`,
  `session.err`, `install.log`/`install.rc` (kit runs), and
  `session.jsonl.gz` = lossless gzip of the raw `omp --mode json` session stream
  (`<temp>/ab/runs/<run>/session.jsonl`). 12 runs = 6 task1 + 6 task2.
- `sessions/harness-session-a.jsonl.gz`, `sessions/harness-session-b.jsonl.gz`:
  lossless gzip of Session A/B raw `omp --mode json` streams
  (`<temp>/p1/session.jsonl`, `<temp>/p1/session2.jsonl`).
- `harness/render-kit.txt.gz`, `harness/render-control.txt.gz`:
  `omp render-system -p` outputs used for skill-listing counts
  (`<temp>/p1/render.txt`, `/tmp/rs_ctrl.txt`).
- `harness/install-p1.log`: kit install log for the Part 1 copy
  (`<temp>/p1/install.log`).
- `results-live-copilot-gpt-4o-mini-2026-12-23.md`: second-model bounded
  trigger-eval result (copy of `<temp>/kit2/evals/results-live-2026-12-23.md`;
  identical to `../results-live-copilot-gpt-4o-mini-2026-12-23.md`).
- `sanity-seed-ref.txt`: re-run (2026-12-23, no paid calls) of hidden tests
  against preserved seed/reference copies in temp, verifying seed fails and
  reference passes. This is a post-hoc sanity re-run, not the original
  pre-run log.

## Explicitly NOT copied / limits

- No auth files (`agent.db*`, `config.yml`), temp home contents, API keys,
  tokens, or credentials were copied. `run_trial.sh` mentions `agent.db` only
  as the name of a file it copies from the local omp profile; no credential
  content is present. Secret-pattern scan of all artifacts (names + plain +
  gzip content) found no keys/tokens; the only `sk-…` regex hit is the skill
  name `ask-questions-if-underspecified` in rendered skill listings.
- Full post-run Ledgerly project trees (2.1 GB total because of repeated kit
  payloads and caches) were not copied. The preserved `diff_list.txt` files
  record changed paths relative to baseline; session `toolCall` events show the
  exact edits made. Baseline source is Ledgerly commit `4174309` at
  `D:/Github/skills-e2e-project-2026-12-23`.
- The raw 22 MB of uncompressed A/B `session.jsonl` files are represented by
  lossless `.gz` copies (2.5 MB total including harness sessions). Decompress
  with `gzip -dc`.
- Original pre-run seed/reference validation output was not saved at the time;
  `sanity-seed-ref.txt` is the explicitly labelled re-run.

## Files (relative to `artifacts/`)

| Artifact path | Bytes | sha256 | Source temp path | Proves |
|---|---:|---|---|---|
| `harness/install-p1.log` | 2588 | `cf55f9f9c7a16a733ce2dcec6ca0badae8f4bb6aa341e16fbe12294715a66aab` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/p1/install.log` | Part 1 kit install log (17 skills, 10 commands, payload) |
| `harness/render-control.txt.gz` | 39245 | `a4d826514d487b5dcef5185b7b1669068ae3e7d4352585c110e363d60ef99c5b` | `/tmp/rs_ctrl.txt (gzipped)` | control render-system listing (362 total rendered `- ` bullet lines in full render minus 3 preamble rule bullets, not restricted to `<skills>`; total 365 control; 286 parsed `<skills>` entries, no kit skills) |
| `harness/render-kit.txt.gz` | 40258 | `c007a87328a31f89ef2dd7ce4b5a912f8f62c76a028d9baf29e149a23d00a5b7` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/p1/render.txt (gzipped)` | kit-installed render-system listing (370 total rendered `- ` bullet lines in full render minus 3 preamble rule bullets, not restricted to `<skills>`; total 373 kit; 294 parsed `<skills>` entries incl. +8 model-invocable kit skills) |
| `hidden/test_task1_bugfix.py` | 4615 | `d8c67bafbaef2871808d12459f2a01c00e0197a0686ba8bdd153291724d03c71` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/hidden/test_task1_bugfix.py` | full hidden grading test code |
| `hidden/test_task2_minamount.py` | 5413 | `8c7b37afbd3b11dc1f1b74cfe64438270218b3e78c370d2c452abdbfa02f0536` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/hidden/test_task2_minamount.py` | full hidden grading test code |
| `results-live-copilot-gpt-4o-mini-2026-12-23.md` | 1735 | `90d1cb99ab420f1cf665f5deb91695236b5d5d494f434cc418a5402fa666f854` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/kit2/evals/results-live-2026-12-23.md` | second-model bounded trigger-eval raw results |
| `run_trial.sh` | 3882 | `5af8db8073b7a8ae394974be263d9e6910e152c594917ccd343fad851e5c4da5` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/run_trial.sh` | exact A/B trial runner (arms, prompt, grading commands) |
| `runs/task1-ctrl-t1/diff_list.txt` | 299 | `c3bda5f9a60a05b0b0e3b6647482283c9667f4a07fe4ecae995fbbad45e3a795` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-ctrl-t1/elapsed` | 3 | `2115cdb6bfcfb008eb2bab2bb79347cb064a48e4e7c4115ccbe4469c787bb6c4` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-ctrl-t1/end` | 21 | `8df91da13f6bba96e69dc990ac51016120285f5b7da5b8a9677df66d9753790b` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/end` | run timing/exit metadata (end) |
| `runs/task1-ctrl-t1/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-ctrl-t1/grade_existing.err` | 138 | `6aa56ae82baa269d2f8a74baa047286cf7ff122b07accdb719f438fa156d1f88` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t1/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t1/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t1/grade_hidden.err` | 103 | `af2698e20f9caf8c6afc03e269a9c42af401e727be0a27b71dfece7d7b9d5fdc` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-ctrl-t1/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-ctrl-t1/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-ctrl-t1/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/prompt.txt` | exact prompt used in this run |
| `runs/task1-ctrl-t1/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-ctrl-t1/session.jsonl.gz` | 59508 | `9778ff5ae0c72572b68b279eabfd2887f93f60492e1001e63a8c65e8081ebb01` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-ctrl-t1/start` | 21 | `ec8ee6bbaa1e13a21d2b7302de6630bc72d210de81c37e1aea8c2e1867769f3b` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t1/start` | run timing/exit metadata (start) |
| `runs/task1-ctrl-t2/diff_list.txt` | 197 | `8fa44f25df8550200744dff16cecdadc9cc5da701a05ce416dfe82ce52c9d936` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-ctrl-t2/elapsed` | 3 | `420002158111bff8adb3347d84029e480f45e60e1869b454b6adac3345f9f7d4` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-ctrl-t2/end` | 21 | `39106b5ebb06b411dd93477ce84c24a07fabf7a1b744e87b535af3750f671d32` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/end` | run timing/exit metadata (end) |
| `runs/task1-ctrl-t2/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-ctrl-t2/grade_existing.err` | 138 | `551ba6d4e4406883bf76bcd22c087196b5f3d1f0839ba18973d117fdc0cab11f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t2/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t2/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t2/grade_hidden.err` | 103 | `85a4d780e585529ba1aaf40160c6f8d2558236f4d99414eda263591a45be8e04` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-ctrl-t2/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-ctrl-t2/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-ctrl-t2/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/prompt.txt` | exact prompt used in this run |
| `runs/task1-ctrl-t2/session.err` | 253 | `7bb3122db9c8ec95db3f072a692ce7ca720913aa63a8a51bb996b71f8ea85c70` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-ctrl-t2/session.jsonl.gz` | 201362 | `213b939f544d974b90ec666950f04d9a56bacea936e41b4adade0b13096e9f1e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-ctrl-t2/start` | 21 | `d75c66a76ae6a7589e7a0386f3a19ec60e951f888e2541f471865fd5d7fbaeeb` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t2/start` | run timing/exit metadata (start) |
| `runs/task1-ctrl-t3/diff_list.txt` | 197 | `2e866a833ee54c30c9b20335ed1a891f8898b7bd19a6c49d1d7069a993eecb4e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-ctrl-t3/elapsed` | 3 | `877a8799041017f1719854e4e295c6dca56cd1cf1b1914d1bfed9281f7fc2686` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-ctrl-t3/end` | 21 | `6712db28a72ff4be664826a268b3afabe8197391250b34fa14e6973b7de32c8a` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/end` | run timing/exit metadata (end) |
| `runs/task1-ctrl-t3/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-ctrl-t3/grade_existing.err` | 138 | `d98e4e97dfaa0982eea9eff797d31146bb1068c08d93356e96caf984dfd9426c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t3/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t3/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-ctrl-t3/grade_hidden.err` | 103 | `dba38b9072723fb1917093528edff62e14c8f03bdc23b7b5a2c3a2aa045e5f31` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-ctrl-t3/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-ctrl-t3/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-ctrl-t3/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/prompt.txt` | exact prompt used in this run |
| `runs/task1-ctrl-t3/session.err` | 253 | `e720b342c820761d5aa96800e3ffb7f0da57aef529992b43080741957428b16c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-ctrl-t3/session.jsonl.gz` | 66814 | `1b0a2503331c5efffa8a1f44b0c576bb96db09b463ce4ad221ba513e5b41f6f3` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-ctrl-t3/start` | 21 | `d75c66a76ae6a7589e7a0386f3a19ec60e951f888e2541f471865fd5d7fbaeeb` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-ctrl-t3/start` | run timing/exit metadata (start) |
| `runs/task1-kit-t1/diff_list.txt` | 1002 | `ca3facfb41ffee361e610b0323ff9078ad830f73b9745817df7015305e126512` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-kit-t1/elapsed` | 3 | `7ea9844ae84eccbf55e8330640865e36c43521e45a1baec24233327aab7e6595` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-kit-t1/end` | 21 | `967dc5d84a07eb269fbd04ed42df7a527b867bd6ca3fd9a4dbe836273680676c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/end` | run timing/exit metadata (end) |
| `runs/task1-kit-t1/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-kit-t1/grade_existing.err` | 138 | `7d2225d7b542a6258ce79fa1ac86d7aa9dd97808306b53d1d0a9d9630c35ae8f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t1/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t1/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t1/grade_hidden.err` | 103 | `7a21188ea3ad7e40ce38b0c138528bf10239dcad3791961dd52ce5d16dd7d510` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-kit-t1/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-kit-t1/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-kit-t1/install.log` | 2876 | `fa9b59767f391cab53e5f1b0adbe85820aee53e6847473244ada435f02d10b5a` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/install.log` | kit install log/rc for this run |
| `runs/task1-kit-t1/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/install.rc` | kit install log/rc for this run |
| `runs/task1-kit-t1/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/prompt.txt` | exact prompt used in this run |
| `runs/task1-kit-t1/session.err` | 252 | `13210085a0b2a1a2fca3bfb2a216b0d89ce212eb3f23f87226f5c8f262c3cc81` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-kit-t1/session.jsonl.gz` | 186140 | `4197a5090f15aa41ef02e6bcaeba44632e85eae65fb100cf6c9bf6b6a2dbf6ca` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-kit-t1/start` | 21 | `d75c66a76ae6a7589e7a0386f3a19ec60e951f888e2541f471865fd5d7fbaeeb` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t1/start` | run timing/exit metadata (start) |
| `runs/task1-kit-t2/diff_list.txt` | 1002 | `349191562d24ff0f99137b1b62a4da39effb4735793db2a0f56779aa45a6eb59` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-kit-t2/elapsed` | 3 | `4c82a221b575ce7fe118b2e8cdf0764bf4ef570a3017e80b6d3438af9095f376` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-kit-t2/end` | 21 | `19a2d5cdf0e6dcb46d7010e4f7dd693cde9e2353b28265a35f57b6451b6759ba` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/end` | run timing/exit metadata (end) |
| `runs/task1-kit-t2/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-kit-t2/grade_existing.err` | 138 | `1dba73553dd0fb8ab51c5b135a0fc6ca56259382d362fe9b620070d58ef9c642` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t2/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t2/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t2/grade_hidden.err` | 103 | `fe23f9d30259704b683c039a611a3635c9a8464f8fa565162b628b5d0e7504cc` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-kit-t2/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-kit-t2/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-kit-t2/install.log` | 2876 | `7c6ebd0c8ef8f9964d0135ca6bcb184fd3d8ada8b97b4518acb3a011f7abb06b` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/install.log` | kit install log/rc for this run |
| `runs/task1-kit-t2/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/install.rc` | kit install log/rc for this run |
| `runs/task1-kit-t2/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/prompt.txt` | exact prompt used in this run |
| `runs/task1-kit-t2/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-kit-t2/session.jsonl.gz` | 160224 | `4987debfa1561fd030ea4efcec87bbe888c186a9bd85b10c559b0b21845230f0` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-kit-t2/start` | 21 | `d0b6d9708ac09658af8957e69743313f585907060f31e1690e784c9c80a349ed` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t2/start` | run timing/exit metadata (start) |
| `runs/task1-kit-t3/diff_list.txt` | 901 | `224729484195db620c3396027a43ba5c3104eac158e5df3fbb7b5b61f93cdf35` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task1-kit-t3/elapsed` | 3 | `932ab0a0e4191d32c0af7b3f565b7b180dbe9869378abc5816f9add54b806e7f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task1-kit-t3/end` | 21 | `52209d059156fe8d688ae0b65f26ce7d09562b04e4e95a26f52698c9ddd09f76` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/end` | run timing/exit metadata (end) |
| `runs/task1-kit-t3/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task1-kit-t3/grade_existing.err` | 138 | `d98e4e97dfaa0982eea9eff797d31146bb1068c08d93356e96caf984dfd9426c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t3/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t3/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task1-kit-t3/grade_hidden.err` | 103 | `63143143b5fa237d1947d4c1630ea5b59f89e576f1b69622dd5d5b4dbcc1114c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task1-kit-t3/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task1-kit-t3/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task1-kit-t3/install.log` | 2876 | `0dbfd625048abc75d690ec6259617d927abc6ed50b614a466bebbe8a5db39e3f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/install.log` | kit install log/rc for this run |
| `runs/task1-kit-t3/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/install.rc` | kit install log/rc for this run |
| `runs/task1-kit-t3/prompt.txt` | 494 | `1c07540e8a46b0ef999da9c25230f57f8616d70024e2c70ca4c77ac0a126175e` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/prompt.txt` | exact prompt used in this run |
| `runs/task1-kit-t3/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/session.err` | stderr of omp run (empty or error text) |
| `runs/task1-kit-t3/session.jsonl.gz` | 264856 | `16772f27a7d1fc5eb77dc9feb89fe7193a0560cfcd0b353eda7c26e04bf11b83` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task1-kit-t3/start` | 21 | `d0b6d9708ac09658af8957e69743313f585907060f31e1690e784c9c80a349ed` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task1-kit-t3/start` | run timing/exit metadata (start) |
| `runs/task2-ctrl-t1/diff_list.txt` | 1174 | `0913cf34b23486b1193d3284d6145f745d67b6e4604d53708bcb01b5f940c899` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-ctrl-t1/elapsed` | 3 | `a5331f18877e9e1543361e44b4cb0a1f5f0ed5f8297d850bf1fcc68bd7a3ab5f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-ctrl-t1/end` | 21 | `2eaeced3b1267dd06ecadf56ceaf2bda0a1c84bd450ef16dc3ddc4e1fc031eb2` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/end` | run timing/exit metadata (end) |
| `runs/task2-ctrl-t1/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-ctrl-t1/grade_existing.err` | 140 | `2f55c58dffd75484cb10c64494f98394e4e612f9cb1508e3e019e9cfcca02fc5` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t1/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t1/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t1/grade_hidden.err` | 103 | `0df2ecfb3ce98945f46903a4d4cf9ad8024977cb197a1f42d118c35593b7201f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-ctrl-t1/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-ctrl-t1/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-ctrl-t1/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/prompt.txt` | exact prompt used in this run |
| `runs/task2-ctrl-t1/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-ctrl-t1/session.jsonl.gz` | 138960 | `25e26b4ef35c9b4a26aaacf790c3a1d6da9a233439a8b35bb3a61f45461631dd` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-ctrl-t1/start` | 21 | `d0b6d9708ac09658af8957e69743313f585907060f31e1690e784c9c80a349ed` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t1/start` | run timing/exit metadata (start) |
| `runs/task2-ctrl-t2/diff_list.txt` | 1174 | `3f53336a695412445fde1340c2ce7e49bdc1ac3ab0bb89a9815fe3100e08e4af` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-ctrl-t2/elapsed` | 3 | `a5331f18877e9e1543361e44b4cb0a1f5f0ed5f8297d850bf1fcc68bd7a3ab5f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-ctrl-t2/end` | 21 | `2eaeced3b1267dd06ecadf56ceaf2bda0a1c84bd450ef16dc3ddc4e1fc031eb2` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/end` | run timing/exit metadata (end) |
| `runs/task2-ctrl-t2/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-ctrl-t2/grade_existing.err` | 139 | `d82b3ae763e1fc52ab72bef589cfc27b4962fb87ce8e78873316a6b61aabcce5` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t2/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t2/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t2/grade_hidden.err` | 103 | `722698ce6f008bbe0f87a04d7daf3c011103e2e0d828b18aa06ed7a27c0b07f8` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-ctrl-t2/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-ctrl-t2/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-ctrl-t2/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/prompt.txt` | exact prompt used in this run |
| `runs/task2-ctrl-t2/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-ctrl-t2/session.jsonl.gz` | 324858 | `473f3d5d0b2616881bd14a72731d2dcd1cb77ed12594c623eadaa951b1404203` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-ctrl-t2/start` | 21 | `d0b6d9708ac09658af8957e69743313f585907060f31e1690e784c9c80a349ed` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t2/start` | run timing/exit metadata (start) |
| `runs/task2-ctrl-t3/diff_list.txt` | 1174 | `e5fddfb9fd0087b1c648e85615c263c907aa3b78094374cd247378651c5d5929` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-ctrl-t3/elapsed` | 3 | `e3667f7d8c030260bf49046f955ec9bebdb9a4cb8a66b812fd498ded5431a821` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-ctrl-t3/end` | 21 | `f7e71a118f972255bf550d4912c64651b2b005425382d9bfe335adc62499fdbd` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/end` | run timing/exit metadata (end) |
| `runs/task2-ctrl-t3/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-ctrl-t3/grade_existing.err` | 140 | `526c02eed5ec0080936d96ee7df1f598a34624eca8aa15d6c307a62d0813bfb9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t3/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t3/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-ctrl-t3/grade_hidden.err` | 103 | `d379423e096cf61a1ac46bd68186867b768e0c43b538fa7e82039dab262162a2` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-ctrl-t3/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-ctrl-t3/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-ctrl-t3/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/prompt.txt` | exact prompt used in this run |
| `runs/task2-ctrl-t3/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-ctrl-t3/session.jsonl.gz` | 252734 | `f076c217e283f3276fecee6843325ae83124fbd82100b5c1b289a98815affe16` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-ctrl-t3/start` | 21 | `02d1a974c3d07bb18e37f3c52d0fdec6d22d45a26162cdd2e8224f325c319808` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-ctrl-t3/start` | run timing/exit metadata (start) |
| `runs/task2-kit-t1/diff_list.txt` | 1873 | `a66174ed70a5d63f516016af1fa483213f0ce3491fb7bff440e0221fdafbf039` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-kit-t1/elapsed` | 3 | `e3667f7d8c030260bf49046f955ec9bebdb9a4cb8a66b812fd498ded5431a821` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-kit-t1/end` | 21 | `c032ce9b57c20ab5114be32a87e8b92b00f65a366da35c201479a9ca7ca4f5e6` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/end` | run timing/exit metadata (end) |
| `runs/task2-kit-t1/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-kit-t1/grade_existing.err` | 138 | `1fca7cf8bbb02f09b45ab7a69ccdb778c761f590e1d8a2d57d0676ce10091b95` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t1/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t1/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t1/grade_hidden.err` | 103 | `7e6a65431808fc536c4ec204eee2d52579102c382ccb1fa545097175cec5fe1d` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-kit-t1/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-kit-t1/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-kit-t1/install.log` | 2876 | `1ccd359c6fdd9a178eed5309932666374d0d16dda4307264ef6552ed23ea9828` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/install.log` | kit install log/rc for this run |
| `runs/task2-kit-t1/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/install.rc` | kit install log/rc for this run |
| `runs/task2-kit-t1/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/prompt.txt` | exact prompt used in this run |
| `runs/task2-kit-t1/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-kit-t1/session.jsonl.gz` | 206460 | `fa685f6826a10e51a939bf7f2aa723bcb624d4c0c0bb675a7dd21d2e8a115e59` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-kit-t1/start` | 21 | `a069abfc164562ac9e795d1c7eaa3c1ea19a9ea6c31653b8c8a0cac7c3036c69` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t1/start` | run timing/exit metadata (start) |
| `runs/task2-kit-t2/diff_list.txt` | 1873 | `9616480e8be97d158adfcf7c4bbc9fc49ad90f81fc8fcab4cdcd803fbe4e950c` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-kit-t2/elapsed` | 3 | `95aebc97bc646c67fdcd923a5965b001f3c8a5c4d3a77075112e12a3a311d760` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-kit-t2/end` | 21 | `ef5a4397c482aaf610d03141469a8547817844714f39a288cfda446a141ad816` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/end` | run timing/exit metadata (end) |
| `runs/task2-kit-t2/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-kit-t2/grade_existing.err` | 141 | `d2619d0841efc8e85c793b549334c1371f07a8d2868d1ed8f27c8802e4dd185f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t2/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t2/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t2/grade_hidden.err` | 103 | `d379423e096cf61a1ac46bd68186867b768e0c43b538fa7e82039dab262162a2` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-kit-t2/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-kit-t2/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-kit-t2/install.log` | 2876 | `fe20bf13ac2e8c668ab199f1db52a439ad202010979ffa3d8ce7f53089773a71` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/install.log` | kit install log/rc for this run |
| `runs/task2-kit-t2/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/install.rc` | kit install log/rc for this run |
| `runs/task2-kit-t2/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/prompt.txt` | exact prompt used in this run |
| `runs/task2-kit-t2/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-kit-t2/session.jsonl.gz` | 265719 | `1fd07a05673d38234c9c0061c066d8c46e7c30f27b755b347d91d3a4984705c6` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-kit-t2/start` | 21 | `a069abfc164562ac9e795d1c7eaa3c1ea19a9ea6c31653b8c8a0cac7c3036c69` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t2/start` | run timing/exit metadata (start) |
| `runs/task2-kit-t3/diff_list.txt` | 1873 | `0f803a8ed1cb86ac1557480f0f69c749dd719036edea7f36f4a7a03b502616dc` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/diff_list.txt` | changed project files vs baseline 4174309 |
| `runs/task2-kit-t3/elapsed` | 3 | `64459cd36006fa4bb2f5314f2a1ad69c8cbbb95f319c5459b32a9cdc870b54aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/elapsed` | run timing/exit metadata (elapsed) |
| `runs/task2-kit-t3/end` | 21 | `5387eb3cdafd2f2aaa9263a586f82f53ae3ba0181f2904a9487cd135fec2ce34` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/end` | run timing/exit metadata (end) |
| `runs/task2-kit-t3/exit_code` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/exit_code` | run timing/exit metadata (exit_code) |
| `runs/task2-kit-t3/grade_existing.err` | 139 | `016551a0895c5b5794b16cb8991240bc9630535aae23668e2e86467bee5aee90` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_existing.err` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t3/grade_existing.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_existing.out` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t3/grade_existing.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_existing.rc` | existing 39-test suite grading output/exit code |
| `runs/task2-kit-t3/grade_hidden.err` | 103 | `99b5f60a3ea5d36191588f6b49a3bfb010b346b2e480be02ed47fdb86b4378f5` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_hidden.err` | hidden test grading output/exit code |
| `runs/task2-kit-t3/grade_hidden.out` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_hidden.out` | hidden test grading output/exit code |
| `runs/task2-kit-t3/grade_hidden.rc` | 2 | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/grade_hidden.rc` | hidden test grading output/exit code |
| `runs/task2-kit-t3/install.log` | 2876 | `54194779b3c792a5eebc2b572e3bbd95a1b521467d238ef71b8d653d8f2f2348` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/install.log` | kit install log/rc for this run |
| `runs/task2-kit-t3/install.rc` | 13 | `48d654256ab06a0c89ddb34d2047fd796c50edf412ba2c29c972b7b9258325d9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/install.rc` | kit install log/rc for this run |
| `runs/task2-kit-t3/prompt.txt` | 865 | `858bfca44c2e755d15707038fb9231cee9742ae52ee0b03eaa28bd9fdba75cf9` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/prompt.txt` | exact prompt used in this run |
| `runs/task2-kit-t3/session.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/session.err` | stderr of omp run (empty or error text) |
| `runs/task2-kit-t3/session.jsonl.gz` | 246545 | `f5dd44d24166d129572f51611b6e52692ce4eaa9d6eacb7bd9e12e13cd8a5d3f` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/session.jsonl (gzipped)` | raw per-run omp --mode json stream (prompt, tools, edits, final output) |
| `runs/task2-kit-t3/start` | 21 | `a069abfc164562ac9e795d1c7eaa3c1ea19a9ea6c31653b8c8a0cac7c3036c69` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/runs/task2-kit-t3/start` | run timing/exit metadata (start) |
| `sanity-seed-ref.txt` | 869 | `e19863e91608b51210e1ee89502c3377fc702f9797e9574a654bab11dea07c71` | `re-run against temp ab/task*-seed / ab/task*-ref` | seed fails hidden tests, reference passes (post-hoc sanity re-run) |
| `sessions/harness-session-a.jsonl.gz` | 22293 | `692b767320d844f2160ae56be211c4ecab4e89411d44b78266c9642abab720dc` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/p1/session.jsonl (gzipped)` | raw --mode json stream for Session A (no skill read; doc-only read) |
| `sessions/harness-session-b.jsonl.gz` | 133685 | `3afeb40b4b5e755d5af26219787930d91d89fa6a8303598f0a13eb48faa38408` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/p1/session2.jsonl (gzipped)` | raw --mode json stream for Session B (skill://grilling read + grilling output) |
| `task1-injection.diff` | 582 | `f7ed2beb61fac4f1fef2cd4503768da4677c5b18518fd3e8b628f81489810f30` | `Users/samue/AppData/Local/Temp/tmp.TVSb9rLbv9/ab/task1-injection.diff` | exact one-line injected bug diff for Task 1 seed |
| `task1-reference.diff` | 186 | `db185ef3ff8454b6d2e25c2d84f0b674f08ecf3acd8c75a7c8ae6f8db73a7ed5` | `temp ab/baseline vs ab/task1-ref (generated, --strip-trailing-cr)` | reference fix = injected <= reverted to < (identical to baseline after line-ending normalization) |
| `task2-reference.diff` | 3706 | `5c24b3d2006bbcfd80d8165623ff9e05f172bfff6a40783e85b5ec7af209745e` | `temp ab/baseline vs ab/task2-ref (generated, --strip-trailing-cr)` | reference implementation diff for Task 2; hidden test 5/5 pass on ref |
