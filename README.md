# Prompt Master for Codex

Turn a rough request into a prompt you can paste into a specific AI tool. Run the skill in Codex and tell it where the prompt will go. It can also diagnose a draft, rewrite it for another tool, or split work into an ordered sequence.

```text
$prompt-master Write a prompt for ChatGPT to compare two supplier proposals using only the attached PDFs. Require a source page for each price and flag missing terms.
```

The skill writes the prompt. It leaves the actual comparison to ChatGPT. The same distinction applies to coding requests, file changes, and external actions.

## Install

Choose **one** scope. Personal installation makes the skill available across projects. A repository installation shares it with one project. Check `/skills` for existing copies, including legacy copies under `~/.codex/skills`. Multiple enabled copies named `prompt-master` can prevent plain `$prompt-master` mentions from resolving.

### Personal installation

Clone into a separate working directory.

```sh
git clone https://github.com/vkha03/prompt-master-codex.git prompt-master
cd prompt-master
```

Run one of the following from that checkout. Both examples stop if the destination already exists.

**Windows PowerShell**

```powershell
$destination = Join-Path $HOME '.agents\skills\prompt-master'
if (Test-Path -LiteralPath $destination) { throw "Prompt Master is already installed. See Updating." }
New-Item -Path $destination -ItemType Directory -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath @('SKILL.md', 'references', 'agents', 'LICENSE') -Destination $destination -Recurse -ErrorAction Stop
```

**macOS or Linux**

```sh
destination="$HOME/.agents/skills/prompt-master"
mkdir -p "$HOME/.agents/skills" &&
  mkdir "$destination" &&
  cp -R SKILL.md references agents LICENSE "$destination/"
```

### Repository installation

Copy `SKILL.md`, `references/`, `agents/`, and `LICENSE` into `.agents/skills/prompt-master/` at the target repository root. Keep the folder name `prompt-master`. If you already have the personal installation, use it directly or disable it before enabling this copy.

### Updating

In a clean checkout run `git pull --ff-only`. Back up your installed folder outside all skill discovery paths, including any local customizations. Move the old folder out of discovery, then install the new files in the same scope. Restore the backup if validation fails. Open a new Codex session and confirm that only one Prompt Master is enabled. See [OpenAI's skills guide](https://learn.chatgpt.com/docs/build-skills) for discovery rules.

## Use

Invoke explicitly with `$prompt-master`. Codex CLI and IDE users can also use `/skills`. [The policy](agents/openai.yaml) disables implicit selection. The word “prompt” in an ordinary coding request does not activate this skill.

| What you need | Example |
|---|---|
| Coding agent | `$prompt-master Write a prompt for Codex to add optional pagination to an existing endpoint without breaking older clients. The repo will be available only to the receiving agent.` |
| Read-only review | `$prompt-master Adapt this prompt for Claude Code. Review the checkout calculation and report evidence. No edits or commits. [draft]` |
| API extraction | `$prompt-master Write a prompt for the OpenAI API to extract invoice numbers from email. Return null for missing values. The API output must be JSON only.` |
| Image editing | `$prompt-master Write a ChatGPT image edit prompt to remove only the glare from my glasses while preserving my face and the background.` |
| Diagnosis | `$prompt-master Explain why this draft keeps producing inconsistent JSON. Give a diagnosis only. [draft]` |

By default you get one copyable prompt and a short **🎯 Target** line. Setup notes and agent warnings stay outside the copyable text. Ask for a bare prompt if you need to paste the entire response. If the destination is missing, the skill can ask a short clarifying question.

Prompt Master can inspect the intended project read-only to verify useful context. For a project on another machine, it asks the receiving agent to discover unknown paths and checks. Never paste credentials. A generated prompt cannot grant permissions or configure your model.

## What's inside

The [entrypoint](SKILL.md) selects from [15 templates](references/templates.md) and [37 diagnostic patterns](references/patterns.md). [Target guidance](references/targets.md) covers language models, code assistants, browser and workflow agents, visual generation, editing, 3D, and speech.

| Complex task | Brief |
|---|---|
| Claude chat, Claude API, Claude Code | [M · Claude](references/templates.md#template-m--current-claude-task-brief) |
| ChatGPT or OpenAI API | [N · OpenAI](references/templates.md#template-n--openai-task-brief) |
| Codex coding agent | [O · Codex](references/templates.md#template-o--codex-task-brief) |

An image edit uses the reference-editing template even in ChatGPT. A simple one-line rewrite can stay short. These templates are starting points, and tool availability varies by client.

## Verify and contribute

Run `python -B tests/check_skill.py -v` from the checkout. See the [port notes and evaluation cases](CODEX-PORT.md) for the differences from upstream, manual checks, and comparison criteria.

Adapted from [Prompt Master 1.8.2](https://github.com/nidhinjs/prompt-master/tree/49b3a72469b1e7287d66387004ccfcca90e5968a) by **Nidhin Joseph Nelson**. Original copyright and [MIT license](LICENSE) retained. For the original Claude installation, follow the [upstream instructions](https://github.com/nidhinjs/prompt-master#-installation).
