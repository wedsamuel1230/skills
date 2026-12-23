# MANIFEST — implement-spec exercise artifacts (2026-12-23)

Preserved from the temp exercise root `C:/Users/samue/AppData/Local/Temp/implement-spec-exercise-2026-12-23-a` on 2026-12-23 into `D:/Github/skills/memory-bank/plans/2026-12-23-real-project-a-grade/evidence/implement-spec/`.

- **Files:** 37 artifacts below, total **668,375 bytes** (MANIFEST.md itself excluded from that count).
- **Excluded deliberately:** temp `home/` (contains copied `~/.omp/agent/{config.yml,agent.db*,models.db*}` credentials/config — never copied), `repo/.git` internals, session `blobs/` (binary tool payloads; only `changes.jsonl` change records preserved), `worktrees/` (removed after merges), and `/tmp` stage.
- **Secret scan:** all 37 staged files scanned before copy for common provider key prefixes, GitHub/AWS/Slack token formats, private-key headers, Bearer tokens, and generic API-key/secret/password/token assignments: **0 hits** (Python regex scan + `rg` cross-check). No auth/credential files copied.
- **Missing artifacts:** none of the requested categories were missing from temp. Extra honesty notes: (1) no standalone runner script existed during the run; `RUNBOOK.md` is a labelled reconstruction from the driver's executed shell commands and saved prompts; (2) session change `blobs/` referenced by `*.changes.jsonl` were not copied, but diffs are captured in `patches/`; (3) session JSONLs were stored uncompressed (187,740 B and 388,689 B, small enough that gzip was unnecessary); (4) `git/` and `patches/` files were generated from the still-present temp repo at preservation time.

## Artifacts

| Path (under `implement-spec/`) | Bytes | SHA-256 | Source temp path / derivation | What it proves |
| --- | ---: | --- | --- | --- |
| `RUNBOOK.md` | 4374 | `7292e30e096fa633649712e104b3701e7f69b1ef727bf20ba538112154648d9e` | Reconstructed from executed shell-call record + extracted session prompts; no original script file | Exact commands/environment flow run for setup, both ticket sessions, gates, commits/merges |
| `briefs/00-preregistration.md` | 3915 | `a28ae493a70f89e125ed99705652c37580172af2c2eac1549812e27c331307ea` | `.../briefs/00-preregistration.md` | Ticket graph T1→T2, blockers, contracts, gates, harness setup were pre-registered before ticket runs |
| `briefs/T1-count-service.md` | 2078 | `496e729b02232ef086b8386a320607437fa674088de993e09aa0521b9cdaac77` | `.../briefs/T1-count-service.md` | T1 ticket brief handed to fresh session |
| `briefs/T2-cli-count.md` | 2481 | `04e4fc34f6f7e3ae0f3c13685e080043af51b9fe01a7bd586743c576722520b9` | `.../briefs/T2-cli-count.md` | T2 ticket brief handed to fresh session |
| `contract_test.py` | 7555 | `a9b81a7d9533bd59c6be30d4f241fc1ed170b12745a76b77c277f7981da9083a` | `.../contract_test.py` | Independent pre-written CLI/service contract script (runs outside repo) |
| `prompts/T1-prompt.txt` | 545 | `d340d1387bdea9ce94d18f5a9157c3338918a124fb551817008cc5dea4a5bfa3` | Extracted verbatim from T1 session JSONL user message | Exact prompt sent to T1 fresh omp session |
| `prompts/T2-prompt.txt` | 599 | `989e8cce32c0f3ea2256ad629ef196386c4e754a241f31681b780c9dd7ddf68e` | Extracted verbatim from T2 session JSONL user message | Exact prompt sent to T2 fresh omp session |
| `sessions/t1/2026-12-23T02-46-05-241Z_01a2a0ca-a6b9-73a9-8dd6-64bc163c4b7d.jsonl` | 187740 | `914054e655d9de9a099d46c4033418c99ae2d5974401fc5aa2b6400152b5708e` | `.../sessions/t1/2026-12-23T02-46-05-241Z_01a2a0ca-a6b9-73a9-8dd6-64bc163c4b7d.jsonl` | Raw T1 omp session transcript: session id, cwd, model `opencode-go/deepseek-v4.1-flash`, prompt, tool calls, final summary |
| `sessions/t1/2026-12-23T02-46-05-241Z_01a2a0ca-a6b9-73a9-8dd6-64bc163c4b7d.changes.jsonl` | 3696 | `1510f9cad02d95a720d7b9594a7f3a223a4c491accb0917d456281bf0182419a` | `.../sessions/t1/<same-id>/changes.jsonl` | Raw T1 edit change records (2 changes: test_service.py, service.py) |
| `sessions/t2/2026-12-23T02-46-58-447Z_01a2a0cb-768f-74ba-a52a-f6bd70641360.jsonl` | 388689 | `790bc7e1f01b03b7fb38280500906db82ca6ece5216676b249d3579918614bd9` | `.../sessions/t2/2026-12-23T02-46-58-447Z_01a2a0cb-768f-74ba-a52a-f6bd70641360.jsonl` | Raw T2 omp session transcript: distinct session id/cwd, same model, prompt, tool calls, final summary |
| `sessions/t2/2026-12-23T02-46-58-447Z_01a2a0cb-768f-74ba-a52a-f6bd70641360.changes.jsonl` | 7376 | `dad6052550dbca3c821be4cbcacaba3e147e6fe30e700ec54b4c990526bd0604` | `.../sessions/t2/<same-id>/changes.jsonl` | Raw T2 edit change records (6 changes: test_cli.py, cli.py, README.md, SECTIONS.md) |
| `results/contract-baseline.txt` | 6355 | `73a1860841dda589ddb0e8b5a8bba0b303577fe7b219d3415a34e731b64aeb6e` | `.../results/contract-baseline.txt` | Red baseline: contract 8/32 checks, 24 fail before feature |
| `results/t1-unittest.txt` | 140 | `29905c71ea341677a60b762194b34d22f236040a3642846e91d2db77c555e188` | `.../results/t1-unittest.txt` | T1 worktree unittest: 41 tests OK |
| `results/t1-contract.txt` | 6892 | `9f84639a8390471a006c3fad440dd45579535fec15722810f4124af427b896a9` | `.../results/t1-contract.txt` | T1 worktree contract: 23/46 (all service checks pass; CLI pending T2) |
| `results/t2-unittest.txt` | 143 | `dfbb7b348ac092e7139b92413569c6622e73c06fbb886daf9d1d62200aeaa1d8` | `.../results/t2-unittest.txt` | T2 worktree unittest: 44 tests OK |
| `results/t2-contract.txt` | 2222 | `66cabad6c19d7d1da8381c71e4473cc61cb25d50952d412a0636bf3822d16b99` | `.../results/t2-contract.txt` | T2 worktree contract: 46/46 checks pass |
| `results/final-unittest.txt` | 143 | `8d2c19780b11ff22a74d7b742f6a9630e2e890d2871b53df0b679c9688a5c83f` | `.../results/final-unittest.txt` | Final integration branch unittest: 44 tests OK |
| `results/final-contract.txt` | 2222 | `66cabad6c19d7d1da8381c71e4473cc61cb25d50952d412a0636bf3822d16b99` | `.../results/final-contract.txt` | Final integration branch independent contract: 46/46 checks pass |
| `results/final-check.txt` | 5094 | `7701c3084402dc40fd0024f20fb0ce50a9bf7c8d2946fab4292aac7e64265785` | `.../results/final-check.txt` | `scripts/check.py` on integration: 44 tests OK, unit tests + CLI smoke passed |
| `results/t1-omp.txt` | 682 | `4df25d03f959511117d23afc251159302cde3cfed5de8078b4c5b8c9fb747b24` | `.../results/t1-omp.txt` | T1 omp stdout/stderr and final summary |
| `results/t2-omp.txt` | 927 | `204733b09308383153a280c68a63fe3bf79a4cd9f8fcf1a59e008e4c5fa0b3e8` | `.../results/t2-omp.txt` | T2 omp stdout/stderr and final summary |
| `results/t1-commit.txt` | 154 | `554c39197ad334f19387024d0c157f330d2ff348d8ef5fc99c1e0b6a9029583b` | `.../results/t1-commit.txt` | T1 ticket commit output (`7e7405e`) |
| `results/t1-merge.txt` | 215 | `88c5ec54983b8b6ae7b2b2e3045d07c27da97d138d1fdf8e06cf700749872d2d` | `.../results/t1-merge.txt` | T1 `--no-ff` merge output into integration (`10a3e1b`) |
| `results/t2-commit.txt` | 141 | `f1bb8bddc26ef37c3cb13870c15b6c8658eef065219894c2d2f41b7ebe10e5da` | `.../results/t2-commit.txt` | T2 ticket commit output (`492424c`) |
| `results/t2-merge.txt` | 269 | `f3b6512620e02d89cc7d6c3d95cb88631873d75b9beb333eb164ce360891420f` | `.../results/t2-merge.txt` | T2 `--no-ff` merge output into integration (`00f5b77`) |
| `git/log-integration.txt` | 1954 | `8281c4c04156f8af380e1f5aafc9ab557e101dc98d79e3488e546c31cecb0eb3` | Generated from `.../repo` `git log --graph --decorate --stat --format=fuller 4174309..00f5b77` | Full integration-branch history, stats, authors, dates |
| `git/commits.txt` | 635 | `2a6d1b2fdea9fe09dd40f4ece182407f669c8526534401e1510089e47d3922dd` | Generated from `.../repo` `git log --format='%H %P %s' 4174309..00f5b77` | Exact full SHAs/parents/subjects for T1 commit/merge and T2 commit/merge |
| `git/branches.txt` | 354 | `bfef232171f0d8b13bb4c3bd030aa6a8a16d5427403b7d94c6b96f1cc5336100` | Generated from `.../repo` `git branch -vv` | Integration branch and ticket branch refs at preservation time |
| `git/worktrees.txt` | 110 | `feb9ae16e5fee5b642f260e467e3afcc207954063a7a2a2ce6ed0deac09bbcd1` | Generated from `.../repo` `git worktree list` | Worktrees cleaned after merge; only main temp repo remains |
| `git/status.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Generated from `.../repo` `git status --porcelain=v1` | Integration working tree clean |
| `git/t1-commit-meta.txt` | 336 | `77e1b49b605b6ab55aa7e111c6f7a789cf02daf6e8a1b3d3ed983e87359098ac` | Generated from `.../repo` `git show --no-patch --format=fuller 7e7405e` | T1 commit object metadata |
| `git/t1-merge-meta.txt` | 337 | `d1fcb58c085cc1760d48caf5c9ea1fa47434f0b28b135b0d04f874ba5f4aade7` | Generated from `.../repo` `git show --no-patch --format=fuller 10a3e1b` | T1 merge commit metadata |
| `git/t2-commit-meta.txt` | 325 | `e6cd9be9ea7aeeb9f9760d6cdb83ce7466c5d951d938f38018f921b48ee4e97e` | Generated from `.../repo` `git show --no-patch --format=fuller 492424c` | T2 commit object metadata |
| `git/t2-merge-meta.txt` | 333 | `76bbb09df35f259e07658c5666a999df2a66f96e431850190820626d3aa65cb3` | Generated from `.../repo` `git show --no-patch --format=fuller 00f5b77` | T2 merge commit metadata |
| `patches/t1-count-service.patch` | 4398 | `1cb2fd3cfe1b21dabd017b25dc5f581d22f7df00069af7bda06a32e7992f2b61` | Generated from `.../repo` `git diff --full-index --binary 4174309 7e7405e` | T1 final diff (service + service tests) |
| `patches/t2-cli-count.patch` | 10274 | `40b4ed15513d25064f2a50c857f6056fb58fa78ca419c88517d82682d8f24502` | Generated from `.../repo` `git diff --full-index --binary 10a3e1b 492424c` | T2 final diff (CLI, CLI tests, README, SECTIONS) |
| `patches/integration-4174309-00f5b77.patch` | 14672 | `b7710c93b1fd7a7bef7353060b1bfe3a9801692de5afa3bd6ee4c63cfede1b94` | Generated from `.../repo` `git diff --full-index --binary 4174309 00f5b77` | Cumulative integration-branch diff from baseline to final |

## Reproduction notes

- Raw session JSONLs are uncompressed UTF-8 JSONL; hashes above match the original temp files (verified before/after copy).
- `git/status.txt` is intentionally 0 bytes (clean status has no output).
- No source files outside `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/implement-spec*` were modified; no commit or push was performed.
