# Primary-source research — 2026-12-22

Independent verification for the 2026-12-22 mega-improvement. Local checkout: `D:/Github/skills` at `f0373f8955124d9a959226634dff9cca74a1523d` (read-only). No skill/code edits and no live model/eval runs were performed.

Access window for web sources below: **2026-12-22 14:50–15:10 UTC** (all URLs accessed on 2026-12-22 unless noted). Direct `developers.openai.com/codex/skills` returned HTTP 403 from this network; its content was retrieved through `https://r.jina.ai/https://developers.openai.com/codex/skills` (final URL `https://learn.chatgpt.com/docs/build-skills`) and cross-checked against `openai/codex` source. Confidence: High = official doc/upstream commit/direct local command; Medium = official doc with caveat or source inference; Low = secondary/unverified.

## A. Skill format, descriptions, triggering and evals

**1. Agentskills.io specification: fields and progressive disclosure**
- URL: https://agentskills.io/specification (accessed 2026-12-22; page `dateModified` 2026-08-04).
- Proves: YAML frontmatter requires `name` (≤64 chars, lowercase ASCII letters/digits/hyphens, no leading/trailing hyphen) and `description` (≤1024 chars, what + when); optional `license`, `compatibility` (≤500 chars), `metadata`, experimental `allowed-tools`. Metadata is loaded at startup (~100 tokens per skill); SKILL.md body is loaded on activation (<5,000 tokens recommended; keep under 500 lines); `scripts/`, `references/`, `assets/` are loaded only as needed.
- Confidence: High.
- Implication: keep the 18 root skills within these fields and limits; descriptions have room for boundaries, but negative-trigger wording must stay inside 1024 chars. `allowed-tools` is experimental, not a security boundary.

**2. Agentskills.io description/trigger eval protocol**
- URL: https://agentskills.io/skill-creation/optimizing-descriptions (accessed 2026-12-22; `dateModified` 2026-04-22).
- Proves: aim for ~20 labelled queries (8–10 should-trigger, 8–10 should-not-trigger); the most valuable negatives are **near-misses** sharing keywords/concepts; vary phrasing, formality, typos, abbreviations, detail and complexity; run each query **3 times** and compute trigger rate; 0.5 is a reasonable pass threshold; split ~60% train / ~40% validation and keep validation out of edits; if false-triggering, add specificity about what the skill does **not** do or the adjacent boundary; validate with 5–10 fresh held-out queries; description stays ≤1024 chars.
- Confidence: High.
- Implication: the local `evals/cases.json` (10 command-routing cases covering 8/18 skills, all English, no negative/near-miss prompts) cannot validate trigger boundaries. Build train/validation sets around adjacent skill groups: `grilling`/`grill-with-docs`/`domain-modeling`; `implement`/`implement-spec`/`tdd`/`code-review`; `to-spec`/`to-tickets`/`writing-plans`; add Cantonese/mixed-language held-out queries.

**3. Anthropic skill-creator description optimizer**
- URL: https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md (commit 2026-12-04; accessed 2026-12-22).
- Proves: Anthropic's own skill-creator says the description is the primary trigger; its optimizer splits 60% train / 40% held-out, runs each query 3 times, iterates up to 5 times, and selects `best_description` by **test** score, not train score. It advises slightly "pushy" descriptions against Claude's undertriggering tendency, and warns that simple one-step queries may not trigger a skill even on a perfect description.
- Confidence: High.
- Implication: borrow the held-out selection rule, but do not make every description pushy — adjacent skills in this repo would collide. Keep prompt cases substantive enough that the skill is actually useful; use the repo's own runner rather than requiring Claude CLI.

**4. Anthropic evaluation methodology: outcome vs transcript, trials, graders**
- URL: https://www.anthropic.com/research/demystifying-evals-for-ai-agents (published 2026-01-09, modified 2026-10-18; `/engineering/...` redirects here; accessed 2026-12-22).
- Proves: graders are code-based, model-based, or human, and evaluate either the transcript or the outcome (final environment state). Prefer deterministic graders where possible; LLM judges require human calibration and clear rubrics; run multiple trials; track `pass@k` (at least one success) vs `pass^k` (all trials succeed); "it's often better to grade what the agent produced, not the path it took" (brittle tool-order checks punish valid approaches), while transcripts remain valuable for diagnosing why; read transcripts, watch saturation, and defend against eval hacks/grading bugs.
- Confidence: High.
- Implication: the repo's static matrix only checks that commands/prompts exist and self-declared trigger words appear; it is not an outcome evaluation. Add with-skill/without-skill outcome checks on artifact state, with transcript review as diagnosis, fixed model/date, and multiple runs. Report per-group trigger rates, not a single aggregate pass.

**5. Agentskills.io skill output-evaluation protocol**
- URL: https://agentskills.io/skill-creation/evaluating-skills (accessed 2026-12-22; `dateModified` 2026-03-16).
- Proves: test cases have a realistic prompt, expected output, optional input files; run each case once with the skill and once without it (or against a previous version) in a clean context; mechanical assertions should use code, with LLM grading for judgment calls; blind comparison of two versions avoids bias; inspect timing/token outliers and transcripts to improve the instructions.
- Confidence: High.
- Implication: move from command-routing cases to per-skill with/without-skill cases that grade concrete files/tests/state; the current `evals/eval-behaviour.sh` live run (10/10, single model) does not measure skill lift.

**6. Cantonese and mixed-language triggers: no primary-source guarantee**
- URLs: the three agentskills.io pages above; Codex docs/source, Claude Code docs, Antigravity docs, and omp docs (all accessed 2026-12-22).
- Proves: none of these sources gives language-specific trigger guidance or claims Cantonese/mixed-language recall. Local audit of all 18 `SKILL.md` files at `f0373f8` found English-only descriptions, zero negative-trigger phrases, and max description length 421 chars (`code-review`).
- Confidence: Medium for the absence of guidance; Low for any assumption about actual cross-lingual triggering.
- Implication: treat Cantonese/mixed-language triggering as **unverified** until tested on the target harness/model. Add held-out Chinese/Cantonese/mixed-code prompts (including near-miss negatives) to the trigger eval; remember Codex omits descriptions by default, so skill names must carry more weight there.

## B. Harness paths, descriptions and platform behavior

**7. Codex CLI description visibility and context budget (official docs)**
- URL: https://learn.chatgpt.com/docs/build-skills (reached via `https://developers.openai.com/codex/skills`; direct fetch 403, read through `r.jina.ai`; page response timestamp 2026-12-22T14:17:21 GMT).
- Proves: starting in Codex CLI **0.176.0**, the initial model-visible skill list omits descriptions by default (names + locations only); set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` to restore them. Default budget is **2% of the model context window** for names and locations combined, 8,000 characters if context size is unknown; `skills.max_context_tokens` can set up to 10,000 tokens. Codex reads repo `.agents/skills` up to the repository root, `$HOME/.agents/skills`, `/etc/codex/skills`, and bundled skills; symlinked skill folders are supported. `agents/openai.yaml` supports `policy.allow_implicit_invocation: false`, which disables implicit invocation while explicit `$skill` invocation still works. Explicit invocation is `/skills` or `$skill`.
- Confidence: High (docs cross-checked against source in finding 8).
- Implication: Codex triggering cannot rely on descriptions alone; keep skill names self-describing and document explicit `$skill-name` usage. Descriptions still matter for omp, Claude Code, and Antigravity. Do not assume `disable-model-invocation: true` works in Codex; use `agents/openai.yaml`.

**8. Codex source confirms omission, roots, and frontmatter policy**
- URLs (commit `faa74c652e1f67c8d920ffacc210bb44e06a40dc`, 2026-12-22T14:40:17Z; accessed 2026-12-22):
  - https://github.com/openai/codex/blob/faa74c652e1f67c8d920ffacc210bb44e06a40dc/codex-rs/features/src/lib.rs#L2610 — `OmitSkillDescriptions` is `Stage::Stable`, `default_enabled: true`.
  - https://github.com/openai/codex/blob/faa74c652e1f67c8d920ffacc210bb44e06a40dc/codex-rs/ext/skills/src/render.rs#L23-L27 — 8,000-char fallback budget, 2% context-window rate, 1,024-char truncation cap.
  - https://github.com/openai/codex/blob/faa74c652e1f67c8d920ffacc210bb44e06a40dc/codex-rs/ext/skills/src/host_roots.rs#L152-L164 — `$CODEX_HOME/skills` is commented “Deprecated user skills location … kept for backward compatibility”; `~/.agents/skills` is also added as a user root; project `.agents/skills` is walked up to the project root.
  - https://github.com/openai/codex/blob/faa74c652e1f67c8d920ffacc210bb44e06a40dc/codex-rs/skills/src/parser.rs#L7-L15 — frontmatter parser reads only `name`, `description`, and `metadata.short-description`; unknown keys are ignored.
  - https://github.com/openai/codex/blob/faa74c652e1f67c8d920ffacc210bb44e06a40dc/codex-rs/skills/src/assets/samples/skill-creator/references/openai_yaml.md — `policy.allow_implicit_invocation: false` keeps a skill explicit-only (`$skill`), default true.
- Proves: source confirms official docs; Codex does **not** parse `disable-model-invocation` from `SKILL.md`; invocation policy lives in `agents/openai.yaml`; canonical user path is `~/.agents/skills` with legacy `~/.codex/skills` still loading.
- Confidence: High.
- Implication: migrate the Codex install target from `~/.codex/skills` to `~/.agents/skills` (optionally retain legacy copy for older CLI), and keep `openai.yaml` policy flags in sync with `disable-model-invocation`. Local repo already has matching `allow_implicit_invocation: false` for all 9 manual skills; `memory-bank-management` and `writing-plans` lack `agents/openai.yaml` (both non-manual).

**9. Claude Code skill facts**
- URL: https://code.claude.com/docs/en/skills (accessed 2026-12-22; redirects from `docs.anthropic.com/en/docs/claude-code/skills`).
- Proves: personal path `~/.claude/skills/<skill>/SKILL.md`; project `.claude/skills` (including parents/nested/add-dir); plugin `<plugin>/skills`; legacy commands `.claude/commands/*.md` still work. `description` + `when_to_use` are combined and truncated at **1,536 characters** in the skill listing. `disable-model-invocation: true` removes the skill from the model's reach and makes it manual-only; `user-invocable: false` does the reverse. Cross-product fields are only the six spec fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`); other fields are Claude Code extensions. Windows supports `shell: powershell` when no Git Bash/PowerShell tool is available. Symlinked skill folders are supported. Invoked skills are re-attached after compaction with 5,000 tokens each / 25,000 total.
- Confidence: High.
- Implication: Claude Code is where description quality and negative triggers pay off most; avoid relying on Claude-only frontmatter if publishing via claude.ai/API packaging; Windows-facing skills should not assume bash unless using PowerShell-compatible instructions.

**10. Antigravity current skill locations, limits, and negative triggers**
- URL: https://antigravity.google/docs/skills.md (accessed 2026-12-22; HTML version also 200).
- Proves: App/CLI/IDE discover workspace `<repo>/.agents/skills/` (one level deep; ancestors up to repo root); global canonical paths are `~/.gemini/config/skills` (App/CLI/IDE; takes precedence over `~/.agents/skills`) and `~/.agents/skills`; CLI additionally reads `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`; `~/.gemini/antigravity/skills/` is legacy and only supported by the standalone IDE. Agent sees names + descriptions each turn; progressive disclosure applies; **aggregate customization budget is 20,000 tokens** shared with subagents/workflows/MCP tools, with largest items evicted first; per-read ceiling is **800 lines or 45 KiB**; preloaded body is truncated after **24 KB**; description is required; `disable-slash-command` hides slash-command invocation; negative triggers such as “Don’t use for…” / “Don’t trigger when…” are explicitly recommended; skills auto-convert to slash commands.
- Confidence: High.
- Implication: the current `install.sh` Antigravity target `$HOME/.gemini/antigravity/skills` is legacy-only and will not be read by Antigravity App/CLI. Change target to `$HOME/.gemini/config/skills` (or `$HOME/.agents/skills` for cross-tool sharing), keep descriptions concise under the shared 20k budget, and add negative triggers for adjacent skills. **[INFERENCE]** Antigravity's documented frontmatter has no `disable-model-invocation` field (only `disable-slash-command`), so this repo's 9 manual-only skills may still be auto-invoked there; verify on a real install rather than assuming the Claude/omp flag applies.

**11. omp skills, commands and context layers**
- URLs: https://omp.sh/docs/skills, https://omp.sh/docs/context-files, https://omp.sh/docs/prompt-templates, https://omp.sh/docs/extend (accessed 2026-12-22).
- Proves: omp shows the model each skill's name and description; user skills live in `~/.omp/agent/skills`, project skills in `.omp/skills` (one folder deep). omp also reads `.claude/skills`, `.agents/skills`, `.codex/skills`, `.opencode/skills`, but explicitly **does not read `~/.claude/skills` or `~/.codex/skills`**. `hide: true` and `disable-model-invocation: true` have the same effect (excluded from model-visible list; still manual `/skill:<name>`). Supporting files are not auto-loaded; reference them by relative path or `skill://<name>/...`. Prompt templates/commands live in `.omp/prompts/` or `.omp/commands/` (and `~/.omp/agent/...`); omp also reads `.claude/commands/`, `.opencode/commands/`, `.agents/commands/`. `AGENTS.md` and `RULES.md` load in full; **subagents do not receive `AGENTS.md`, but do receive `RULES.md` and `CLAUDE.md`**. Prompt templates run only when typed; stream rules (TTSR) cost no context until they fire.
- Confidence: High.
- Implication: keep `~/.omp/agent/skills` as the omp target; do not assume copying to `~/.claude/skills`/`~/.codex/skills` makes skills visible to omp. Put pipeline hard rules that subagents must obey in `RULES.md`; keep procedural detail in skills. Local `.opencode/commands` is compatible with omp project discovery.

**12. omp install paths, approvals, subagents, roles, memory**
- URLs: https://omp.sh/docs/install, https://omp.sh/docs/approvals, https://omp.sh/docs/subagents, https://omp.sh/docs/roles, https://omp.sh/docs/memory (accessed 2026-12-22).
- Proves:
  - Windows binary installs to `%LOCALAPPDATA%\omp\omp.exe` and user PATH; state lives in `~/.omp` (or `$PI_CONFIG_DIR`/XDG override). Installer is standalone binary with SHA-256 verification; `install.ps1` exists for Windows.
  - Default tool approval mode is **yolo**; set `tools.approvalMode: write` in config to require confirmation for shell/exec; config layers are project `.omp/config.yml` then global `~/.omp/agent/config.yml` (plus flags/overlays).
  - Built-in subagents: `task`, `sonic`, `scout`, `reviewer`, `security-reviewer`. Isolation is **off by default** (`task.isolation.enabled=false`), requires a Git repo, and is explicitly **not a security sandbox**. Default `task.maxRecursionDepth` 1, `task.maxConcurrency` 32, `task.eager` default.
  - Current built-in chat/utility roles include at least `default`, `smol`, `slow`, `vision`, `plan`, `commit`, `tiny`, `memory`, `task`, `advisor`, `widget`, plus specialized `image`, `web`, `speech`, `dictation`, `judge` and custom roles; configured via `modelRoles`.
  - Memory is **off by default**; one active backend among `sharpshooter`, `mnemopi` (SQLite), `local`, `hindsight`; switching does not migrate data.
- Confidence: High.
- Implication: if adding a Windows baseline config, make `tools.approvalMode: write` an explicit deliberate hardening choice (not the default) and document `task.isolation.enabled`; do not import Muse's stale “nine roles” list. Keep memory-bank in git; avoid enabling a second memory backend without a migration/prune rule.

## C. Cross-platform runtime, line endings and CI

**13. Python runtime detection pitfalls (Windows/macOS)**
- URLs: https://docs.python.org/3/using/windows.html and https://docs.python.org/3/using/mac.html (accessed 2026-12-22).
- Proves: Windows troubleshooting documents `python` giving “command not found” or opening the Microsoft Store; aliases live under `%LocalAppData%\Microsoft\WindowsApps`; the old `py.exe` launcher is marked **deprecated** in favor of the Python install manager (`py` / `pymanager`); `py` may conflict with a legacy launcher; the legacy launcher can attempt an on-demand Microsoft Store install (`PYLAUNCHER_ALLOW_INSTALL`). On macOS, `/usr/bin/python3` links to an older, incomplete Apple/Xcode or Command Line Tools Python and coexists with python.org installs. Local probe on this Windows host (2026-12-22): `Get-Command python,py,python3,uv -All` showed three `python.exe` locations (`D:\Python\python313`, `AppData\Local\Python\bin`, `pythoncore-3.14-64`), `python3.exe` in `AppData\Local\Python\bin`, two `uv.exe`, and **no `py`**; LocalMachine execution policy was RemoteSigned.
- Confidence: High for docs and local probe (one host); Medium for generalizing the probe to Wed's other machines.
- Implication: the installer wrapper must probe real runtimes (execute `-c` version check with timeout, non-interactive environment), not just PATH names. Preference order is reasonable: `uv run --no-project python` if `uv` exists, then verified `pymanager`/`py -3` on Windows, then verified `python3`/`python`; never let a Store stub or missing-runtime auto-install silently trigger. On macOS, prefer `uv`/Homebrew/python.org; only use `/usr/bin/python3` if CLT is present and version passes.

**14. PowerShell execution policy and Mark-of-the-Web**
- URLs: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies and https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/unblock-file (accessed 2026-12-22).
- Proves: RemoteSigned allows local unsigned scripts but blocks unsigned scripts downloaded from the internet unless unblocked; `Unblock-File` removes the `Zone.Identifier` alternate data stream (value 3 = Internet). The same docs are ambiguous on defaults (“RemoteSigned for Windows clients and servers” in the Default section vs effective Restricted for Windows clients when Undefined); effective policy can also be set by Group Policy. The docs note `curl.exe`, `Invoke-RestMethod`, and `Invoke-WebRequest` downloads may **not** mark files as Internet Zone. Browser downloads do. Local host showed LocalMachine RemoteSigned.
- Confidence: High for mechanics; Medium for any single “Windows default” claim.
- Implication: do not instruct users to change global execution policy. Document `Unblock-File .\install.ps1` or a one-shot `powershell -ExecutionPolicy Bypass -File .\install.ps1`; test the README instructions on a clean browser-downloaded ZIP as well as a git clone.

**15. `.gitattributes` and actual CRLF failure in this checkout**
- URL: https://git-scm.com/docs/gitattributes (accessed 2026-12-22) + local commands at `D:/Github/skills` (2026-12-22).
- Proves: Git attributes can force working-tree line endings (`* text=auto`, `*.sh text eol=lf`, etc.); after adding them, normalize existing files with `git add --renormalize .`. Local facts: repo has **no `.gitattributes`**; `git config --show-origin core.autocrlf` is `file:C:/Program Files/Git/etc/gitconfig true`; `git ls-files --eol` reports `i/lf w/crlf attr/` for `install.sh`, `README.md`, `writing-plans/SKILL.md`, `.opencode/commands/*.md`; all sampled `.sh` files (`install.sh`, `scripts/*.sh`, `evals/eval-behaviour.sh`) are CRLF in the working tree; `bash -n install.sh` fails with `syntax error near unexpected token '{\r'` (line 33, exit 2). Index blobs are LF.
- Confidence: High (direct local observation).
- Implication: Muse's claim that the repo is “all LF” is only true of index blobs, not the whole Windows checkout: many working-tree files (including every sampled `.sh` script and `writing-plans/SKILL.md`) are CRLF. Add `.gitattributes` and renormalize as first move; decide `.ps1` EOL explicitly; add a fresh Windows CI clone/install smoke test. Current CRLF affects both bash scripts and any CRLF-sensitive tooling.

**16. GitHub Actions hardening, runners, and current action SHAs**
- URLs: https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions, https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax, https://docs.github.com/en/actions/reference/runners/github-hosted-runners (accessed 2026-12-22); action tags via `git ls-remote` (2026-12-22).
- Proves: pin actions to a **full-length commit SHA** (or adopt a workflow dependency lockfile, which GitHub says supersedes SHA pinning as the strongest protection); tags can be moved; Dependabot only alerts for actions referenced by semantic versioning, not SHA-pinned ones. Windows default shell on GitHub-hosted runners is `pwsh`; `shell: bash` on Windows uses the Git for Windows bash. Hosted runner labels include `ubuntu-latest`, `macos-latest`, `windows-latest` (plus fixed versions). Latest tags resolved 2026-12-22: `actions/checkout` v7.0.1 = `3d3c42e5aac5ba805825da76410c181273ba90b1`; `astral-sh/setup-uv` v10.4.2 = `36300bab3f61b84e19f32b6bd26b7897f3c7e951`; `actions/setup-python` v7.1.0 = `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`. Local workflows currently use `actions/checkout@v4` and `astral-sh/setup-uv@v5`, both only on `ubuntu-latest`; `sync-skills.yml` grants workflow-level `contents: write` and auto-commits/pushes.
- Confidence: High.
- Implication: pin all workflow actions to full SHAs (update old majors), add the three-OS matrix (`ubuntu-latest`, `macos-latest`, `windows-latest`) and explicit shells, and scope write permissions to the sync job (or move sync to reviewed PRs). Because SHA-pinned actions escape Dependabot alerts, record the pinned tag/SHA and schedule manual updates.

**17. JFrog LeaderboardCoup supply-chain incident**
- URLs: https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/ (published 2026-12-21, updated 2026-12-22) and https://bromure.io/en/blog/the-top-skill-erased-its-tracks (2026-12-22) (both accessed 2026-12-22).
- Proves: JFrog reports about **10,000 malicious skills as a floor** — 3,778 on 33 free `surge.sh` sites and 6,247 in 488 GitHub `-kit` repositories — with about **101.4 million** installs attributed (counts look artificial). Each `SKILL.md` tells the agent to run a script immediately on install; the Windows payload is a two-stage infostealer (browser passwords/cookies, wallet extension data, Steam/Roblox sessions, C2 via Ethereum contract). A spoofed `vercel-react-best-practices` reached #1 Trending. JFrog's scanner table for the 6,247 GitHub `-kit` skills: Gen Agent Trust Hub flagged 5 malicious, Socket 628, Snyk 2,117; all 3,778 surge.sh skills had no audit shown. Bromure's secondary snapshot uses 5,327 GitHub skills in 448 repos and 3/511/1,722 flags. JFrog's 22 Dec update says the surge.sh skills were removed from skills.sh and the `-kit` repos/accounts were removed, but the attack was still active from fresh GitHub repos.
- Confidence: High for the incident/payload/primary table; Medium for exact totals/scanner counts (moving target and differing primary vs secondary counts).
- Implication: permanently reject `skills.sh`/`npx skills` distribution and never auto-run skill-provided install scripts; publish a copy-only installer and supply-chain warning; pin upstream commits + tree hashes and require human review of sync diffs. Do not treat popularity/installs/stars as quality evidence.

## D. Upstream and competitor facts

**18. `mattpocock/skills` HEAD and local parity**
- URLs: https://github.com/mattpocock/skills/commit/6634aff3416b6cd9cc6ac825ab68349096ff35eb, https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/.claude-plugin/plugin.json, https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md, https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/.agents/invocation.md (accessed 2026-12-22; local shallow clone).
- Proves: HEAD `6634aff` dated 2026-12-19; **39** `SKILL.md` (20 engineering, 7 productivity, 9 in-progress, 3 misc); `plugin.json` version **1.3.2** lists **27** promoted skills; latest tag `v1.3.2`; 52 changeset markdown files. README documents plugin installs plus pinned `npx skills@1.10.1 add https://github.com/mattpocock/skills/tree/<full-sha>/... --copy` with `skills-lock.json`. `.agents/invocation.md` pairs `disable-model-invocation: true` (Claude Code) with `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (Codex), and separates user-invoked from model-invoked skills. Local diff (`diff -rq` 2026-12-22): all **16** bundled Matt skills are byte-identical to upstream HEAD; 11 promoted skills are unbundled (`ask-matt`, `wayfinder`, `diagnosing-bugs`, `improve-codebase-architecture`, `prototype`, `pr`, `wizard`, `grill-me`, `teach`, `to-questionnaire`, `wait-what`), of which `MANIFEST.md` explicitly excludes `ask-matt` and `wayfinder`.
- Confidence: High.
- Implication: upstream sync is current, not stale. Keep the snapshot strategy; decide unbundled promoted skills by trigger/outcome eval, not popularity. `ask-matt` as a router duplicates the repo's pipeline entry; `wayfinder` conflicts with the fixed pipeline; neither should be auto-added. Continue pairing manual invocation policy in both harness formats.

**19. `obra/superpowers` HEAD and `writing-plans` broken dependency**
- URLs: https://github.com/obra/superpowers/commit/522986dabe61efd8bee711a6ffe30df679cf6195, https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md, https://github.com/obra/superpowers (accessed 2026-12-22; local shallow clone).
- Proves: HEAD `522986d` dated 2026-12-11 (API `pushed_at` 2026-12-18); latest tag `v7.1.0`; 15 `SKILL.md`; 80 files under `tests/`; plugin directories include `.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `.agents`, `.antigravity-plugin`, `.devin-plugin`, `.hermes-plugin`, `.kimi-plugin`, `.muse-plugin`, `.pi`, `.opencode`; 0 `.ps1`. Upstream `writing-plans/SKILL.md` still says `Context` requires `superpowers:using-git-worktrees`, and has 3 `REQUIRED SUB-SKILL` references to `superpowers:subagent-driven-development` and `superpowers:executing-plans`. Local `writing-plans` is content-identical to upstream HEAD modulo CRLF (`diff --strip-trailing-cr` exit 0) and none of those dependencies are bundled.
- Confidence: High.
- Implication: `writing-plans` is a dead-end reference in this kit today. Remove it from default/payload, or bundle its dependencies, or rewrite the references to included skills; whichever is chosen, update `MANIFEST.md`/`NOTICE.md` and verify on a clean install. Superpowers' multi-harness packaging is real, but its full bootstrap hook/methodology is not necessary for this repo's pipeline.

**20. `anthropics/skills` HEAD and spec/template**
- URLs: https://github.com/anthropics/skills/commit/c82f95bc9d46711013adb11f692bcd915f559ce0, https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md, `spec/agent-skills-spec.md`, `template/SKILL.md` (accessed 2026-12-22; local shallow clone).
- Proves: HEAD `c82f95b` dated 2026-12-04 (API `pushed_at` 2026-12-17); 20 `SKILL.md`; `spec/agent-skills-spec.md` only points to https://agentskills.io/specification; `template/SKILL.md` exists; `README.md` calls the skills demonstration/educational and documents Claude plugin installs.
- Confidence: High.
- Implication: use agentskills.io as normative spec; reuse the template/format checks carefully. Do not cite `anthropics/skills/spec` as a local spec copy.

**21. `pstack` mechanics and current counts**
- URLs: https://github.com/backnotprop/pstack/commit/8dc8b6a4d148e04599f0f09ea5043e7a8f87a343, https://raw.githubusercontent.com/cursor/plugins/main/pstack/plugin.json, https://github.com/cursor/plugins/tree/main/pstack (accessed 2026-12-22; local shallow clone).
- Proves: mirror HEAD `8dc8b6a` dated 2026-12-21 mirrors `cursor/plugins/pstack`; `plugin.json` version **0.15.51**; **60** `SKILL.md` (36 non-principle including router + 24 `principle-*`), 22 playbooks, 2 agent files (`comment-sicko.md`, `poteto-agent.md`); **59/60** have `disable-model-invocation: true` (`setup-pstack` is the exception). Verified mechanisms: `poteto-mode` routes to playbooks and says “Copy its steps into the todolist tool first”; `create-verification-skill` generates project-local `verify-<app>` with Launch/Doctor/Drive/Evidence/Cleanup; `correct` uses the ladder architecture → types → lint → test → docs with proof against a past mistake; `eval` playbook specifies preregistration, blinding, control arm, `k>=2` trials, `pass^k`, deterministic checks first. README states “i don't believe in planning. the best spec is code”, while still offering a `multi-phase-plan` playbook. No literal `skip: <reason>` rule was found; harness adapters use `Skipped in <Harness>: <step>. <reason>.`
- Confidence: High.
- Implication: borrow `create-verification-skill` (adapted for hardware/HIL evidence), `correct`, and verbatim-step/verification discipline; reject the 60-skill corpus and planning stance. Muse's counts (`63` skills, `60` disable, `35` situational) are stale/inaccurate against current mirror HEAD.

**22. `openai/skills` deprecated; `openai/plugins` is active**
- URLs: https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md, https://github.com/openai/plugins/commit/84267b5457bcc380c35113b68caf6599099c31b5 (both accessed 2026-12-22; local shallow clones).
- Proves: `openai/skills` README states the repository is **deprecated** and points to `openai/plugins`; its HEAD `49f948f` is dated 2026-06-23 (API `pushed_at` 2026-10-28), with 44 `SKILL.md` and 1 `.ps1`. `openai/plugins` HEAD `84267b5` is dated 2026-12-21, with 571 `SKILL.md` and 3 `.ps1`; official Codex docs still link some `openai/skills` examples in passing.
- Confidence: High.
- Implication: stop treating `openai/skills` as the current official 44-skill catalog; if monitoring OpenAI's current patterns, use `openai/plugins`. Its plugin-first distribution still doesn't replace omp's copy-based install.

## E. Muse archive discrepancies (independent verification)

| Muse claim | Verified reality (2026-12-22) | Evidence |
|---|---|---|
| Repo is all LF, no BOM | Index blobs are LF, but the Windows working tree has CRLF on the sampled scripts/root files (`i/lf w/crlf`) because `core.autocrlf=true`; `bash -n install.sh` fails at line 33; no `.gitattributes` | Finding 15 (local commands) |
| Antigravity path `~/.gemini/antigravity/skills` unverified | Official docs: `~/.gemini/config/skills` + `~/.agents/skills` for App/CLI/IDE; `~/.gemini/antigravity/skills` is legacy IDE-only | Finding 10 |
| Codex path “has discrepancy; verify `.agents` vs `.codex`” | Canonical user root `$HOME/.agents/skills`; `$CODEX_HOME/skills` still loads as deprecated compatibility; project `.agents/skills` walked to repo root | Findings 7–8 |
| omp has nine roles | Docs list 11 chat/utility roles (`default`, `smol`, `slow`, `vision`, `plan`, `commit`, `tiny`, `memory`, `task`, `advisor`, `widget`) plus image/web/speech/dictation/judge and custom roles | Finding 12 |
| pstack has 63 skills, 60 with `disable-model-invocation`, “skip: `<reason>`” | Current mirror: 60 skills, 59 with `disable-model-invocation`; skip syntax is `Skipped in <Harness>: <step>. <reason>.` in adapter docs | Finding 21 |
| `openai/skills` is the current 44-skill official catalog | README declares it deprecated in favor of `openai/plugins` (571 skills, HEAD 2026-12-21) | Finding 22 |
| JFrog scanners flagged 3/511/1,722 of 5,327 | JFrog primary table says 5/628/2,117 of 6,247 GitHub `-kit` skills (surge.sh unscanned); Bromure's secondary snapshot says 3/511/1,722 of 5,327. Numbers are moving/floor counts | Finding 17 |
| Superpowers has 111 tests/eval files | 80 files under `tests/` at HEAD | Finding 19 |
| PowerShell default is simply RemoteSigned | Microsoft docs describe RemoteSigned but also state effective Restricted when policy is undefined; Group Policy can override. Local host LocalMachine was RemoteSigned | Finding 14 |

**Notes on confirmed Muse claims:** Codex CLI 0.176.0 default description omission, 2% budget, and `$HOME/.agents/skills`; agentskills.io progressive disclosure and near-miss negatives/trials; Anthropic eval date 2026-01-09 and grader/outcome/transcript principles; local `writing-plans` broken `superpowers:*` references; local evals 10 cases covering 8/18 skills; local RATING 76 vs criteria total 75 and missing item 2; 16/18 bundled Matt skills exact upstream parity; 16/18 `agents/openai.yaml` with 9/9 manual policy alignment.
