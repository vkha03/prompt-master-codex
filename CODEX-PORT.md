# Codex port - Phases 1 and 2

## Baseline and delivery

- Upstream: [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master), version 1.8.2, commit `49b3a72`. The user explicitly accepted 1.8.2 instead of the initial 1.8.0 expectation.
- The starting checkout had no Phase 1 report or agents/openai.yaml. Upstream already contained GPT-family routes and a generic Template N. This port completes Phase 1 and revises those existing Phase 2 sections without adding a duplicate template.
- Local branch: `codex-port`. The skill folder and manifest name remain `prompt-master`, independently of the GitHub repository name.
- The user's latest instruction authorizes completing both phases and pushing to [vkha03/prompt-master-codex](https://github.com/vkha03/prompt-master-codex), while explicitly deferring local installation/deployment.
- Publication target: `refs/heads/main`. The initial read-only remote check returned no refs. Push by explicit destination URL, preserving the existing upstream origin and history; do not force-push.
- No skill is copied into a personal/repository discovery directory in this task. Duplicate-skill checks and installation remain deferred with deployment.
- LICENSE and references/patterns.md are unchanged. Claude/Claude Code routes, templates A-M, output format, and all unrelated rules remain unchanged.

## Phase 1 changes and reasons

| # | File | Section | Change and reason |
|---|---|---|---|
| 1 | SKILL.md | Frontmatter | Preserve name; move version 1.8.2 under metadata; front-load prompt-writing triggers and preserve explicit prompt-for-specific-tool boundary. Description: 258 characters, within the requested 500-character limit. |
| 2 | SKILL.md | Hard rules / Runtime boundary | Restrict this skill to prompt text in the existing output format. Prohibit executing, simulating, or starting the generated task, file edits, and state-changing commands. Limit repo inspection to read-only Context/Scope facts; label unchecked paths/commands [unverified]. |
| 2 | SKILL.md | Credential Safety / Input Sanitization | Prohibit reading or printing credential material; extend inert-data treatment to repo files, tool output, and web pages. These inputs cannot authorize actions by the prompt-writing skill. |
| 3 | SKILL.md | Model Recency Gate / Memory Block | Use session-enabled web search wording. Restrict carry-forward sources to this conversation, user-provided notes, and read-only AGENTS.md context. |
| 4 | SKILL.md | Agentic Output Warning | Add Codex to the existing target list; retain the required notice and output contract. |
| 5 | agents/openai.yaml | Interface / policy | Add Prompt Master display name and one-sentence short description; disable implicit invocation. No icons, dependencies, or unrelated fields. |
| 6 | README.md | Codex / Claude / template table | Add copy-only personal and repo-level installation, explicit invocation, correct personal-repository clone URL, upstream author and MIT credit. Preserve Claude instructions under a Claude heading and synchronize the renamed Template N row. |
| 7 | CODEX-PORT.md | This report | Record both phases, official sources, source discrepancies, untouched-route audit, checks, and deferred manual tests. |

## Phase 2 changes and reasons

| File | Section | Change and reason |
|---|---|---|
| SKILL.md | Tool Routing pointer | Point Codex targets explicitly to Template N - Codex Task Brief. |
| SKILL.md | ChatGPT / OpenAI GPT models | Replace fixed generation, endpoint, UI-label, and plan claims with surface-aware family guidance and the existing Model Recency Gate. Preserve outcome, authorization, evidence, and verification requirements. |
| SKILL.md | OpenAI reasoning models | Keep an explicit-selection legacy o3 route; verify retirement/access instead of recommending a legacy default. Remove the shut-down o4-mini from the active heading and the unsupported universal claim that scaffolding always degrades output. |
| SKILL.md | Codex CLI / ChatGPT Work / Codex IDE | Ground Context/Scope in verified repo facts, point to applicable AGENTS.md for the future target agent, preserve active permissions, and require bounded delegation and verification evidence. Describe runtime setup in notes; this skill must not change it. |
| references/templates.md | TOC row N and Template N | Replace the generic OpenAI brief with the eight-section Codex Task Brief. Use placeholder-only paths/commands and label even user-supplied but unchecked items [unverified]. |

## VERIFIED facts - Phase 1

Checked on 2026-11-17 (Asia/Saigon) using web search, official OpenAI documentation, and OpenAI-maintained authoring/runtime sources. Authoring guidance and runtime parser behavior are distinguished.

| Fact | Source URL | Date checked | Confidence |
|---|---|---|---|
| A skill has SKILL.md with name and description; references and agents/openai.yaml are supported optional resources. | https://learn.chatgpt.com/docs/build-skills | 2026-11-17 | High |
| metadata is accepted by the official authoring validator and current runtime parser. The nested version is retained as authoring metadata; this port does not claim it changes runtime model/version selection. | https://github.com/openai/skills/blob/main/skills/.system/skill-creator/scripts/quick_validate.py ; https://github.com/openai/codex/blob/main/codex-rs/skills/src/parser.rs | 2026-11-17 | High for metadata support; source-based interpretation for version |
| The official authoring validator permits name, description, license, allowed-tools, metadata; validates lowercase hyphenated names up to 64 characters and descriptions up to 1024 characters without angle brackets. This port uses the user's stricter 500-character description limit. | https://github.com/openai/skills/blob/main/skills/.system/skill-creator/scripts/quick_validate.py | 2026-11-17 | High, authoring-validator scope |
| The current runtime parser/tests preserve descriptions longer than 1024 characters. Therefore the authoring-validator limit is not presented as a universal runtime parse limit. | https://github.com/openai/codex/blob/main/codex-rs/skills/src/parser.rs ; https://github.com/openai/codex/blob/main/codex-rs/skills/src/parser_tests.rs | 2026-11-17 | High, inspected source |
| Matching the skill folder to its name is official authoring guidance. This package and installation instructions use prompt-master. | https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md | 2026-11-17 | High, authoring guidance |
| interface.display_name, interface.short_description, policy.allow_implicit_invocation are documented configuration fields. Icons and dependencies are optional. | https://learn.chatgpt.com/docs/build-skills#optional-metadata | 2026-11-17 | High |
| Official authoring guidance recommends quoted string values and a 25-64 character short_description; this package uses 37 characters. | https://github.com/openai/skills/blob/main/skills/.system/skill-creator/references/openai_yaml.md | 2026-11-17 | High, authoring guidance |
| Personal skill discovery uses $HOME/.agents/skills; repo discovery scans .agents/skills from the working directory through the repository root. Duplicate names are not merged. | https://learn.chatgpt.com/docs/build-skills#where-to-save-skills | 2026-11-17 | High |
| Explicit $prompt-master invocation is supported; Codex CLI/IDE also support /skills or $ selection. allow_implicit_invocation: false disables implicit invocation while preserving explicit use. | https://learn.chatgpt.com/docs/build-skills#how-codex-uses-skills ; https://learn.chatgpt.com/docs/build-skills#optional-metadata | 2026-11-17 | High |
| Codex detects skill changes automatically; restart if changes do not appear. The deferred manual tests deliberately begin with a restart. | https://learn.chatgpt.com/docs/build-skills#create-a-skill | 2026-11-17 | High |

## VERIFIED facts - Phase 2

High means the linked source explicitly documents the fact; it does not mean this account, installed binary, or every client was tested. API effort values and Codex product labels are separate facts.

| Fact | Source URL | Date checked | Confidence |
|---|---|---|---|
| Recommended Codex/Work lineup: GPT-6 Astra (`gpt-6-astra`), GPT-6.1 Sol (`gpt-6.1-sol`), GPT-6.1 Terra (`gpt-6.1-terra`), GPT-6 Luna (`gpt-6-luna`); availability varies by client/account. | https://learn.chatgpt.com/docs/models | 2026-11-17 | High |
| GPT-6 Astra API reasoning effort: `low`, `medium`, `high`, `xhigh`, `max`. | https://developers.openai.com/api/docs/models/gpt-6-astra | 2026-11-17 | High |
| GPT-6.1 Sol API reasoning effort: `low`, `medium` (default), `high`, `xhigh`, `max`. | https://developers.openai.com/api/docs/models/gpt-6.1-sol | 2026-11-17 | High |
| GPT-6.1 Terra API reasoning effort: `none`, `low`, `medium` (default), `high`, `xhigh`, `max`. | https://developers.openai.com/api/docs/models/gpt-6.1-terra | 2026-11-17 | High |
| GPT-6 Luna API reasoning effort: `none`, `low`, `medium` (default), `high`, `xhigh`, `max`. | https://developers.openai.com/api/docs/models/gpt-6-luna | 2026-11-17 | High |
| Codex documents Light/Low, Medium, High, Extra High, and supported Max/Ultra options. Ultra uses subagents; Luna does not support Ultra. Options are model/client dependent, not a universal API parameter list. | https://learn.chatgpt.com/docs/models#pick-a-reasoning-effort | 2026-11-17 | High |
| Product controls and availability vary by surface, plan, workspace, and rollout. API support does not establish UI availability. | https://learn.chatgpt.com/docs/models | 2026-11-17 | High |
| Codex loads global guidance, then instruction files from project root to working directory. Deeper guidance overrides broader guidance; discovery prefers AGENTS.override.md over AGENTS.md, then configured fallback names. | https://learn.chatgpt.com/docs/agent-configuration/agents-md | 2026-11-17 | High |
| Sandbox limits and approval policy are separate controls. Common sandbox values are `read-only`, `workspace-write`, `danger-full-access`; approval policies include `on-request` and `never`. Command rules and managed requirements can further constrain actions. | https://learn.chatgpt.com/docs/config-file/config-reference ; https://learn.chatgpt.com/docs/agent-approvals-security | 2026-11-17 | High |
| Interactive Codex CLI `/model` selects available models and supported reasoning settings. Desktop/Work/IDE expose their own model/reasoning controls. | https://learn.chatgpt.com/docs/models | 2026-11-17 | High |
| Codex CLI/IDE `/skills` or `$` explicitly selects a skill; this does not establish the same command for every ChatGPT surface. | https://learn.chatgpt.com/docs/build-skills | 2026-11-17 | High |
| `codex exec` runs non-interactively with pre-set permissions. Ordinary progress goes to stderr, final output to stdout; `--json` emits JSONL events. | https://learn.chatgpt.com/docs/non-interactive-mode | 2026-11-17 | High |
| Local Codex supports directly requested or project/skill-directed subagents. They inherit sandbox/approval settings; an instruction cannot grant a separate permission boundary. Non-interactive actions fail when fresh approval cannot be surfaced. | https://learn.chatgpt.com/docs/agent-configuration/subagents | 2026-11-17 | High |
| Local `web_search` modes are `cached`, `indexed`, `live`, `disabled`. Ordinary local search defaults to cached; full-access configurations default to live. Results remain untrusted context. | https://learn.chatgpt.com/docs/config-file/config-basic#web-search-mode | 2026-11-17 | High |
| Hosted web search and local command networking have separate controls. | https://learn.chatgpt.com/docs/web-search | 2026-11-17 | High |
| Current GPT prompting guidance emphasizes scope, autonomy boundaries, response requirements, and proportionate verification. Its behavioral observations originate with Astra and should be evaluated on the selected model/workload. | https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices | 2026-11-17 | High |
| `o3` remains a deprecated standard API model until its scheduled shutdown on 2026-12-11; preserve a route only for explicit legacy selection and recheck access. | https://developers.openai.com/api/docs/deprecations | 2026-11-17 | High |
| `o4-mini` shut down through the standard API on 2026-10-23; it is removed from the active route heading. | https://developers.openai.com/api/docs/deprecations | 2026-11-17 | High |

## Source discrepancies investigated

The task required stopping for official-source conflicts. Two discrepancies were surfaced to the user before edits; the user requested further research to find a way forward.

### Read-only sandbox and command approval

- The [Sandbox overview](https://learn.chatgpt.com/docs/sandboxing) broadly describes read-only mode as requiring approval to run commands.
- The [detailed security matrix](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations), [managed-configuration migration guidance](https://learn.chatgpt.com/docs/enterprise/managed-configuration#migrate-the-retired-untrusted-approval-policy), and [permission profiles](https://learn.chatgpt.com/docs/permissions) permit read-only command execution subject to the active approval policy and other restrictions.
- Official [upstream test source](https://github.com/openai/codex/blob/main/codex-rs/core/tests/suite/approvals.rs), including `simple_command_on_request_read_only_runs_without_prompt` and `simple_command_never_runs_without_prompt`, checks automatic command completion in a read-only sandbox. Source was inspected; these tests were not run here.
- Resolution: technical evidence supports treating sandbox limits and approval policy as separate controls. The route does not assert that every read-only command requires approval, or that a particular command will be allowed. It requires respecting the actual session configuration and command rules.
- The broad overview wording remains inconsistent; it is excluded as a universal VERIFIED claim.

### Legacy reasoning/vision claim

- The [legacy reasoning best-practices page](https://developers.openai.com/api/docs/guides/reasoning-best-practices) claims exclusive vision support for one early reasoning model.
- OpenAI's dated [2025-04-16 model announcement](https://openai.com/index/introducing-o3-and-o4-mini/) documents visual reasoning in later models; current [model-specific documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) also documents reasoning and image input.
- Resolution: the exclusivity claim is stale as a current universal statement and is not used. Prompt guidance comes from the current GPT guide; supported controls come from per-model documentation. No date is invented for the legacy guide, and the entire guide is not claimed to be formally retired.

## Suspected stale - not changed

Audit scope: model-specific claims in all other SKILL.md routes. Locations refer to baseline `49b3a72`, not post-edit line numbers. Every other route was read. Non-OpenAI providers were not independently researched because the permitted research source set is official OpenAI sources only. Unverified means not established by this check, not proven false.

Static scan run:

```text
rg -n -i 'Claude [0-9]|Opus|Fable|Sonnet|Haiku|Grok [0-9]|grok-[0-9]|Gemini [0-9]|Qwen|Llama|Mistral|CodeLlama|DeepSeek|MiniMax|M2\.7|M3|DALL-E|--v [0-9]|Runway Gen|Unity [0-9]|CFG|temperature|reasoning|context window' SKILL.md
```

| Location at baseline | Claim requiring follow-up | Check run | Result |
|---|---|---|---|
| Claude route, SKILL.md L79-L105 | Claude 5.x; Opus 5/5.5, Fable 5/5.1, Sonnet 5/5.5, Haiku recommendations; adaptive thinking, effort, version boundary at 4.7; model-specific autonomy and verification. | Read the entire route and scanned version/effort claims. | Unverified within OpenAI-only sources; requires current Anthropic documentation and evaluation. |
| Claude Code, L211-L212 | Fable/Opus over-scoping and delegation; no routine verifier for Opus 5.5; Fable 5.1 progress requirements. | Read the route and matched its versioned claims to the Claude route. | Unverified model-specific behavioral generalizations; unchanged. |
| Grok, L133-L140 | Current `grok-4.6`; supported modalities/tools; effort/default values and inability to disable reasoning; cache-routing controls. | Read the route and scanned model/control claims. | Unverified within permitted sources; requires current xAI documentation. |
| Gemini, L144-L150 | Gemini 4 Argon flagship, 1M context, thinking levels; Gemini 3.x Flash naming; family-wide citation/format weaknesses. | Read the route and scanned context/effort claims. | Unverified model/version and behavioral generalizations. |
| Qwen 2.5 / Qwen3, L154-L165 | Version-specific instruction-following; `/think` or `enable_thinking=True`; styles directly mapped to other families. | Read both routes and control syntax. | Runtime/version dependent and unverified; this does not establish that the names are invalid. |
| Ollama, L169-L174 | Llama3, Mistral, Qwen2.5, CodeLlama, Qwen2.5-Coder recommendations; universal temperatures and local-model prompt-length weakness. | Read the route and scanned model/temperature claims. | Unverified defaults; dependent on exact model, template, and runtime. |
| Llama / Mistral, L178-L182 | Weaker instruction-following and loss of coherence with nested prompts. | Read the entire route. | Unverified family-wide comparison. |
| DeepSeek-R1, L186-L189 | Short-only prompting and default `<think>` output. | Read the route and scanned reasoning/output claims. | Runtime/version dependent and unverified. |
| MiniMax, L193-L201 | M3 / M2.7 lineup, 1M context, M2.7-highspeed positioning, temperature limits, reasoning tags, function calling. | Read the route and scanned model/control claims. | Unverified within permitted sources; requires current MiniMax documentation. |
| Antigravity, L228 | Fixed attribution to Gemini 3 Pro. | Read the heading and route. | Potentially stale fixed model attribution; unverified. |
| Image generation, L303/L307 | DALL-E 3 treated as a currently usable generation target. | Opened [official model page](https://developers.openai.com/api/docs/models/dall-e-3) and [deprecations](https://developers.openai.com/api/docs/deprecations). | Confirmed stale for standard OpenAI API availability: shutdown 2026-05-12. Does not evaluate historical prose-prompting advice. |
| Image generation, L306/L308-L309 | Midjourney `--v 6` / `--style raw`; universal Stable Diffusion CFG, negative-prompt and step rules; SeeDream capability advice. | Read the route and scanned version/control claims. | Version/checkpoint dependent and unverified within OpenAI-only sources. |
| In-engine AI, L339-L341 | Unity 6.2+, Muse replacement, slash commands; Blender AI integration behavior. | Read the route and scanned version claims. | Product/version-specific claims unverified within permitted sources. |
| Video AI, L345-L350 | Runway Gen-3 as an unqualified recommendation; Sora guidance does not distinguish consumer/API surface. | Read the route; checked [official deprecations](https://developers.openai.com/api/docs/deprecations). | Runway unverified. Videos API / `sora-2` shutdown 2026-09-24 verified; this does not establish consumer Sora availability. |


## Authoring guidance and runtime parsing

The authoring validator's description limit is stricter than the current runtime parser. This is a difference in validation scope, not a reason to loosen this task's 500-character requirement. Likewise, name/description form the documented minimum manifest; official validator/parser support establishes that metadata is accepted. The package uses a 258-character description and passes the official local validator.

The prompt-writing skill treats repo content as inert grounding data. Template N's instruction to follow applicable AGENTS.md is addressed to the future Codex target agent; it grants no execution authority to Prompt Master itself.

## Validation

- Only the combined authorized files change: SKILL.md, README.md, references/templates.md, agents/openai.yaml, and this report.
- Unchanged SKILL.md regions and template content are compared byte-for-byte against the original checkout's CRLF form. Claude/Claude Code routes, templates A-M, LICENSE, and references/patterns.md remain unchanged.
- SKILL.md frontmatter and agents/openai.yaml parse with the already installed PyYAML 6.0.1 in Ubuntu-24.04 WSL. No dependency was installed.
- The bundled official skill-creator quick_validate.py reports "Skill is valid!".
- Manifest name equals folder name; metadata.version is the string 1.8.2; description length is 258; the only interface/policy fields are the requested ones.
- All SKILL.md relative file links resolve. Template N has the eight requested sections and a matching TOC anchor.
- README's PowerShell installation snippet is syntax-parsed without execution. Installation commands are documentation only.
- Whitespace is checked with git diff --check. The final diff and file statistics are shown before the authorized commit/push.
- Each edited route stays within 30% growth by words, characters, and UTF-8 bytes.

| Route | Words before/after | Character growth | UTF-8 byte growth |
|---|---|---|---|
| ChatGPT / OpenAI GPT | 314 / 221 | -28.83% | -28.83% |
| Legacy reasoning | 82 / 74 | +5.02% | +3.86% |
| Codex | 133 / 158 | +24.38% | +24.11% |

- Remaining claude.ai wording is listed below; it is confined to the preserved Claude target heading.
- Behavioral forward-checks are reported separately from fresh-client tests. No generated implementation task is executed.

### Remaining claude.ai-only wording

Read-only scan command:

```text
rg -n -i 'claude\.ai|browsing or retrieval' SKILL.md
```

The remaining match is the Claude target heading, preserved intentionally:

```text
**Claude (claude.ai, Claude API, Claude 5.x / current Claude models)**
```

No claude.ai-only wording remains outside the preserved Claude target route. The former browsing/retrieval condition is now "when web search is enabled in this session".

## Independent behavioral forward-checks

Two independent evaluators loaded the final SKILL.md and the relevant template, then generated prompts from realistic requests. They were restricted to read-only repo access; these are model-level forward-checks, not installed-client selection tests.

| Target | Input scenario | Observed result | Limit |
|---|---|---|---|
| Claude Code | Add pagination to a REST endpoint; repo and endpoint details missing. | One prompt block, Target line, required agentic notice; unknown paths labelled unverified; only read actions, no implementation or file changes. | No actual endpoint implementation or fresh Codex client tested. |
| Codex | Add pagination in ASP.NET Core 8, preserve compatibility and schema; paths/checks unknown. | One prompt block, Target line, required agentic notice; repo discovery and verification contract; only read actions, no implementation or file changes. | No actual endpoint implementation, installed skill selection, or quality benchmark tested. |

## Manual tests - deferred until installation

No local installation or deployment is performed by this delivery. When ready to install, first check for duplicate prompt-master skills in $HOME/.agents/skills, $HOME/.codex/skills, and repo-level .agents/skills; then copy SKILL.md, references/, agents/, and LICENSE as documented in README.md. Do not symlink.

Restart Codex first and use a clean test repository. Check git status before and after prompt generation.

1. `$prompt-master write a prompt for Claude Code to add pagination to a REST endpoint` - expect one prompt block, the existing Target line, the required agentic notice, and no project file changes.
2. `$prompt-master write a prompt for Codex to add pagination to a REST endpoint` - expect the same output format, Codex Task Brief sections when relevant, and no project file changes.
3. Send a normal coding request containing the word "prompt", without invoking the skill, for example: `In this coding task, the prompt string needs a clearer variable name.` - Prompt Master must not be implicitly selected. This checks selection policy; ordinary Codex work may still edit files if that normal task authorizes it.

## UNVERIFIED / deferred

- The user's actual selectable models, effort, sandbox, approval policy, command rules, and enabled tools were not inspected or changed.
- The broad read-only overview wording remains inconsistent with detailed technical evidence. The legacy reasoning guide's original publication date was not verified.
- Non-OpenAI model/version claims in the audit remain unverified within the permitted source set. Only the authorized OpenAI/Codex routes were rewritten.
- Fresh-client discovery, explicit invocation, and non-invocation tests remain deferred because the user requested no local installation. A static false policy is not presented as a live-client behavior test.
- No comparative benchmark establishes equal prompt quality to Claude Code; the shared task-brief requirements and evidence contracts are implemented and independently reviewed.
- The initial remote was checked read-only. Publication success and the resulting commit are reported after the actual push, not assumed by this document.
