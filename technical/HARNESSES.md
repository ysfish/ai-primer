# Same Song, Different Band: where each idea lives in your tool

Part of the [technical edition](README.md). Every practice in this edition belongs to
the harness, not the brand: a rules file it reads, a permission config it enforces, a
sandbox around its commands, hooks it calls, and a way to run it without you. Each
tool spells those differently. This page is the translation table.

A **harness** is the program around the model: the part that reads your files, asks
your permission and runs the commands. The model only proposes. The harness decides.

**Checked** against each tool's own documentation; the dates are in the [Last
checked](README.md#last-checked) table. These tools change every few weeks, and a file
name or flag here may have moved by the time you read it. Where the docs didn't say, the
table says "see its docs" rather than guess. Links to each tool's pages are at the
[end](#where-to-check).

The tools covered: **Claude Code** (Anthropic), **Codex CLI** (OpenAI), **GitHub
Copilot CLI**, **Cursor CLI** (the `agent` command) and **Antigravity CLI** (Google's
`agy`, which replaced Gemini CLI for most users in 2026; [notes on Gemini
CLI](#gemini-cli) are below). Another tool? Look for the same seven things in its docs.

<div class="sfc-cards" markdown>

<div class="sfc-card" markdown>

<span class="sfc-kicker">Setting up</span>

- [Rules files](#rules-files)
- [Permissions](#permissions)
- [Modes and the off switch](#modes-and-the-off-switch)

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">Hard limits</span>

- [The sandbox](#the-sandbox)
- [Hooks](#hooks)

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">Going further</span>

- [Headless runs and resuming](#headless-runs-and-resuming)
- [Subagents, skills and MCP](#subagents-skills-and-mcp)

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">Mixing tools</span>

- [One repo, several tools](#one-repo-several-tools)
- [Gemini CLI](#gemini-cli)
- [Where to check](#where-to-check)

</div>

</div>

## Rules files

The Markdown file the harness loads at the start of every session.
[Practice 2](README.md#2-a-rules-file-per-repo-and-one-for-you) says what goes in one,
and [Rules files to borrow](RULES-FILES.md) has five to borrow.

| Tool | In the repo | Yours, everywhere | For part of a repo |
|------|-------------|-------------------|--------------------|
| Claude Code | `CLAUDE.md` or `.claude/CLAUDE.md`. By default it reads `AGENTS.md` only when there's no `CLAUDE.md` or `CLAUDE.local.md` (2.1.277 and later) | `~/.claude/CLAUDE.md` | `.claude/rules/*.md` with a `paths` list |
| Codex CLI | `AGENTS.md` (or `AGENTS.override.md`), one per folder from the repo root down to where you started. 32 KiB in total by default (`project_doc_max_bytes`) | `~/.codex/AGENTS.md` | An `AGENTS.md` in the subfolder |
| Copilot CLI | `AGENTS.md`, `.github/copilot-instructions.md` | `~/.copilot/copilot-instructions.md` | `.github/instructions/**/*.instructions.md` with `applyTo` globs |
| Cursor CLI | `AGENTS.md`, `CLAUDE.md` (always applied), `.cursor/rules/*.mdc` | User Rules, in Cursor's settings | `.mdc` rules with globs in their frontmatter |
| Antigravity CLI | `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`, in the folder you start in and each parent up to the repo root | `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/rules/*.md` | Rules in a parent folder's `.agents/`. It doesn't look in subfolders below where you started |

## Permissions

Where "go ahead", "ask me first" and "never" are written down so the harness enforces
them. [Practice 3](README.md#3-permissions-in-config-not-prose) has the three tiers.
The example in each row is the same rule: ask before any `git push`.

| Tool | Where the rules live | Ask before `git push` | Which wins |
|------|----------------------|-----------------------|------------|
| Claude Code | `.claude/settings.json` (shared), `.claude/settings.local.json` and `~/.claude/settings.json` (yours) | `"ask": ["Bash(git push *)"]` | Deny, then ask, then allow. Full starter file in [GUARDRAILS.md](GUARDRAILS.md#a-starter-settings-file) |
| Codex CLI | `~/.codex/rules/*.rules`, and `.codex/rules/` in a repo you've trusted. Marked experimental | `prefix_rule(pattern = ["git", "push"], decision = "prompt")` | The strictest match: `forbidden`, then `prompt`, then `allow`. Test a rule with `codex execpolicy check` |
| Copilot CLI | Command-line flags for each session. Approvals you save go to `~/.copilot/permissions-config.json`, which holds approvals only | No ask list. Deny it for the session: `--allow-tool='shell(git:*)' --deny-tool='shell(git push)'` | Deny beats allow, even with `--allow-all` |
| Cursor CLI | `.cursor/cli.json` in the repo (permissions only), `~/.cursor/cli-config.json` for you | No ask list. Shell rules match the command's first word, like `"allow": ["Shell(git)"]`, so put finer limits in a [hook](#hooks) | Deny beats allow |
| Antigravity CLI | `~/.gemini/antigravity-cli/settings.json`, or `/permissions` in a session | `"ask": ["command(git push)"]` | Deny, then ask, then allow. Deny holds in every mode |

Two tools have no "ask" list, so a rule that must never be skipped belongs in a deny
rule or a hook there, and on the [server side](GUARDRAILS.md#the-server-side) for all
of them.

## Modes and the off switch

The mode decides what happens to anything your rules don't settle. Every tool also has
a way to switch the checks off; keep that for a throwaway container or VM.

| Tool | Modes | Everything allowed |
|------|-------|--------------------|
| Claude Code | `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` ([details](GUARDRAILS.md#permission-modes)) | `--permission-mode bypassPermissions` |
| Codex CLI | `--sandbox` (`read-only`, `workspace-write`, `danger-full-access`) and `--ask-for-approval` (`on-request`, `never`, or a granular policy). `approval_policy = "untrusted"` is retired and `on-failure` is deprecated | `--dangerously-bypass-approvals-and-sandbox`, also `--yolo` |
| Copilot CLI | Prompts as it goes; `/permissions` to manage | `--allow-all`, or `/allow-all` in a session |
| Cursor CLI | `--mode plan` or `--mode ask`; agent is the default | `--force` (also `--yolo`) |
| Antigravity CLI | `agentMode`: `default`, `accept-edits`, `plan`, `auto`. `toolPermission`: `request-review`, `proceed-in-sandbox`, `strict`, `always-proceed` | `--dangerously-skip-permissions` |

## The sandbox

An OS-level boundary around the commands the agent runs. In every tool it covers shell
commands, not the whole agent, so [a container or VM](GUARDRAILS.md#the-sandbox) is
still the one boundary around everything.

| Tool | How |
|------|-----|
| Claude Code | Off by default. `/sandbox`, or `"sandbox": {"enabled": true}` in settings. Seatbelt on macOS, `bubblewrap` on Linux and WSL2 |
| Codex CLI | Always on unless you choose `danger-full-access`. `workspace-write` lets it edit the working folder, with the network off and `.git` read-only |
| Copilot CLI | `--sandbox` for a session, or `/sandbox` to set it up and check its status |
| Cursor CLI | `.cursor/sandbox.json` in the repo, `~/.cursor/sandbox.json` for you |
| Antigravity CLI | `enableTerminalSandbox`: Seatbelt on macOS, kernel namespaces on Linux. Where it can't run, such as Windows 10, the setting does nothing, so check before you rely on it |

## Hooks

Your own script, called before or after the agent acts, that can block what the
permission rules can't express. [Guardrails](GUARDRAILS.md#hooks) has a complete
hook that refuses risky commands, written for Claude Code. The logic carries over; the
file it lives in, the event name and the way it says "no" change.

| Tool | Where hooks are set up | Before a tool runs | How it says no |
|------|------------------------|--------------------|----------------|
| Claude Code | `hooks` in a settings file | `PreToolUse` | Exit code 2, with the reason on stderr |
| Codex CLI | `.codex/hooks.json` or `[hooks]` in `.codex/config.toml`, and the same in `~/.codex/`. Review and trust them in `/hooks` before they run | `PreToolUse` (also `PermissionRequest`, `PostToolUse`, `SessionStart`, `Stop` and more) | See its hooks page |
| Copilot CLI | `.github/hooks/*.json` in the repo, `~/.copilot/hooks/`, or `hooks` in `.github/copilot/settings.json`. A repo's hooks load once you trust the folder | `preToolUse` | JSON on stdout with a deny decision |
| Cursor CLI | `.cursor/hooks.json`, `~/.cursor/hooks.json` | `beforeShellExecution`, `beforeMCPExecution`, `beforeReadFile` | `{"permission": "deny"}` on stdout |
| Antigravity CLI | `.agents/hooks.json`, `~/.gemini/config/hooks.json` (not `settings.json`). Review them with `/hooks` | See its hooks page | See its hooks page |

Whatever the tool, test a blocking hook the way GUARDRAILS.md tests its own: feed it
a risky call by hand and check that it refuses, and make it refuse when it breaks. In
Cursor, test that your version honours an "ask" reply before you rely on one; "deny"
is the answer to count on.

## Headless runs and resuming

One task, no interface, the result on stdout: for scripts, CI and scheduled jobs.
[Workflows](WORKFLOWS.md#headless-runs) has the rules that keep these safe, and
[practice 6](README.md#6-leave-a-handoff-note) is why a handoff file beats resuming.

| Tool | One-shot run | Structured output | Pick a session back up |
|------|--------------|-------------------|------------------------|
| Claude Code | `claude -p "<prompt>"` | `--output-format json` | `claude --continue`, `claude --resume` |
| Codex CLI | `codex exec "<prompt>"` | `--json` (a stream of events), `--output-schema <file>`, `-o <file>` for the last message | `codex resume`, or `codex exec resume --last "<prompt>"` |
| Copilot CLI | `copilot -p "<prompt>"` | `--output-format json`, `-s` for the answer only | `copilot --continue`, `copilot --resume` |
| Cursor CLI | `agent -p "<prompt>"`. Without `--force` it only proposes changes | `--output-format json` or `stream-json` | `agent resume`, `agent --resume <chat id>`, `agent ls` |
| Antigravity CLI | `agy -p "<prompt>"` | `--output-format json` or `stream-json` | `agy --continue`, `agy --conversation <id>` |

Two things that catch people out. In headless mode, an Antigravity action that would
have asked is skipped: the run carries on, exits 0 and notes it on stderr, so a green
CI step can hide work it didn't do. Check stderr, or grant what the job needs in
`permissions.allow`. And headless runs usually have no time limit unless you set one
(`agy` has `--print-timeout`; wrap the others in `timeout`).

## Subagents, skills and MCP

| Tool | Subagents | Skills (a folder with a `SKILL.md`) | MCP servers |
|------|-----------|-------------------------------------|-------------|
| Claude Code | `.claude/agents/`, `~/.claude/agents/` | `.claude/skills/`, `~/.claude/skills/` | `.mcp.json` in the repo, or `claude mcp add` |
| Codex CLI | TOML files in `.codex/agents/`, `~/.codex/agents/`; `/subagents` to switch | See its skills docs | `[mcp_servers.<name>]` in `config.toml` |
| Copilot CLI | `.github/agents/`, `.claude/agents/`, `~/.copilot/agents/` | `.github/skills/`, `.agents/skills/`, `.claude/skills/`, `~/.copilot/skills/` | `.mcp.json` or `.github/mcp.json` in the repo, `~/.copilot/mcp-config.json` |
| Cursor CLI | See its docs | `.agents/skills/`, `.cursor/skills/`, `~/.agents/skills/`; also reads `.claude/skills/` and `.codex/skills/` | `.cursor/mcp.json`, `~/.cursor/mcp.json`; `agent mcp list` |
| Antigravity CLI | `.agents/agents/<name>.md`, `~/.gemini/config/agents/` | `.agents/skills/`, `~/.gemini/config/skills/` | `.agents/mcp_config.json`, `~/.gemini/config/mcp_config.json` |

The advice in [Guardrails](GUARDRAILS.md#mcp-servers-and-other-tools) holds for all
of them: add servers you'd trust as a dependency, give each its own least-privilege
token, prefer read-only, and prune them often.

## One repo, several tools

If your team uses more than one harness, keep one source of truth and point the rest
at it.

- **Rules:** put the shared rules in `AGENTS.md`. Codex, Copilot, Cursor and Antigravity
  read it as it is. Claude Code reads it only when there's no `CLAUDE.md` (or
  `CLAUDE.local.md`), so make `CLAUDE.md` one line, `@AGENTS.md`, plus anything only
  Claude needs. [Rules files to borrow](RULES-FILES.md#one-file-for-several-tools) has
  the details.
- **Skills:** `.agents/skills/` is read by Copilot, Cursor and Antigravity;
  `.claude/skills/` by Claude Code, Copilot and Cursor. Pick one and check the others
  find it before you count on it.
- **Permissions and hooks don't travel.** Each tool has its own file and syntax, so
  the "never" list has to be written once per tool. That's another reason to put the
  rules that matter most on the server, in branch protection and in the credentials
  you hand the agent, where every tool meets them.

## Gemini CLI

Google stopped serving Gemini CLI to free-tier, Google AI Pro and Ultra users on 18 June
2026 and moved them to Antigravity CLI. At the time of writing it still works with a
paid Gemini API key. If you're on it:

- **Rules:** `GEMINI.md` in the repo and its parents, `~/.gemini/GEMINI.md` for you.
  `context.fileName` in settings can point it at `AGENTS.md` instead.
- **Settings:** `.gemini/settings.json` in the repo, `~/.gemini/settings.json` for you.
- **Permissions:** policy files in `~/.gemini/policies/*.toml`, each rule with a
  `decision` of `allow`, `deny` or `ask_user`, for example
  `toolName = "run_shell_command"`, `commandPrefix = "git push"`,
  `decision = "ask_user"`. In headless runs, `ask_user` counts as `deny`. Its own docs
  say policies in a repo's `.gemini/policies/` folder have no effect yet, so use your
  user folder.
- **Hooks:** the `hooks` key in settings, with `BeforeTool` before a tool runs.
- **Headless:** `gemini -p "<prompt>"`, `--output-format json`, and `--resume latest`
  to pick up the last session.

## Where to check

The pages these tables were checked against (dates in the
[Last checked](README.md#last-checked) table):

- **Claude Code:** the [settings](https://code.claude.com/docs/en/settings),
  [permissions](https://code.claude.com/docs/en/permissions) and
  [hooks](https://code.claude.com/docs/en/hooks) pages, plus
  [memory](https://code.claude.com/docs/en/memory),
  [permission modes](https://code.claude.com/docs/en/permission-modes),
  [skills](https://code.claude.com/docs/en/skills) and
  [headless runs](https://code.claude.com/docs/en/headless).
- **Codex CLI:** [approvals and security](https://developers.openai.com/codex/agent-approvals-security),
  [configuration reference](https://developers.openai.com/codex/config-reference),
  [hooks](https://developers.openai.com/codex/hooks) and
  [non-interactive mode](https://developers.openai.com/codex/noninteractive).
- **GitHub Copilot CLI:** [allowing tools](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools),
  [command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference),
  [configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)
  and [hooks](https://docs.github.com/en/copilot/reference/hooks-reference).
- **Cursor CLI:** [permissions](https://cursor.com/docs/cli/reference/permissions),
  [parameters](https://cursor.com/docs/cli/reference/parameters),
  [headless](https://cursor.com/docs/cli/headless), [hooks](https://cursor.com/docs/hooks),
  [rules](https://cursor.com/docs/rules) and [skills](https://cursor.com/docs/skills).
- **Antigravity CLI:** [settings](https://antigravity.google/docs/settings/),
  [headless mode](https://antigravity.google/docs/cli/headless/) and
  [where it finds customizations](https://antigravity.google/docs/customization-discovery/).
- **Gemini CLI:** [policy engine](https://geminicli.com/docs/reference/policy-engine/),
  [headless mode](https://geminicli.com/docs/cli/headless/), and Google's
  [move to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/).

Found something that's changed? [Tell us](../CONTRIBUTING.md), or send the fix.
