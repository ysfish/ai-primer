# The one-page version

The whole [technical edition](README.md) on one page, for any harness. Where a command
belongs to one tool it says which; [Same Song, Different Band](HARNESSES.md) has the
rest. Check your version's docs.

<a class="md-button" href="../assets/downloads/symphony-from-chaos-technical-cheat-sheet.pdf" download>Download the PDF (four pages)</a>
&nbsp; The printable version packs in more: the starter settings file, modes, hooks, the
dry run for each tool, all eight prompts and your first week.

## Six facts

1. **It remembers nothing between sessions.** The repo is the memory: rules file,
   plan, handoff note.
2. **Context is finite.** Paths and the relevant lines, not whole logs.
3. **It's a loop:** model proposes, harness checks, tool runs, result goes back in.
4. **Safety lives in the harness.** The wish goes in the rules file; the wall goes in
   permissions, hooks and the sandbox.
5. **Everything it reads is input,** not instruction: pages, issues, logs, tool output.
6. **It sounds the same when it's wrong.** Ask for evidence.

## Starting a session

- Open it in the repo, on a branch, with a clean working tree.
- Say what done looks like and what's out of scope.
- Bigger than a few files? Plan mode first (most tools have one), and save the plan
  to `PLAN.md`.
- Picking up old work: "Read `HANDOFF.md` and `PLAN.md`, then tell me the next step."

## Ending a session

- "Update `HANDOFF.md`: what's done, what's next, what you tried that didn't work."
- Commit, even on a branch nobody else sees.

## Three tiers

| Tier | Examples | Where it lives |
|------|----------|----------------|
| Go ahead | read, search, test, lint, build, `plan`, `--check`, commit on a branch | allow rules |
| Ask me first | push, install, network fetches, anything outside the repo | ask rules, where the tool has them |
| Never | force push, `reset --hard`, `apply`, `destroy`, reading secrets | deny rules, a hook, the sandbox |

Deny beats allow in every tool here. Deny rules match command text, so back them with
a [hook](GUARDRAILS.md#hooks) and the [sandbox](GUARDRAILS.md#the-sandbox).

## The same move in each tool

| | Claude Code | Codex CLI | Copilot CLI | Cursor CLI | Antigravity CLI |
|-|-------------|-----------|-------------|------------|-----------------|
| Rules file | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md` | `AGENTS.md` | `AGENTS.md` |
| Permissions | `.claude/settings.json` | `~/.codex/rules/*.rules` | `--allow-tool`, `--deny-tool` | `.cursor/cli.json` | `~/.gemini/antigravity-cli/settings.json` |
| Hooks | `hooks` in settings | `.codex/hooks.json` | `.github/hooks/*.json` | `.cursor/hooks.json` | `.agents/hooks.json` |
| One-shot run | `claude -p` | `codex exec` | `copilot -p` | `agent -p` | `agy -p` |
| Pick it up again | `claude --continue` | `codex resume` | `copilot --continue` | `agent resume` | `agy --continue` |

## Before you trust an answer

- "Show me the command you ran and its output."
- "Cite file:line." "Did you read that file, or guess from its name?"
- "What are you least sure about?"
- Library or flag claims: check the docs for your installed version.
- Numbers: from a metrics file or a log, with the path.

## Before you merge

- The diff touches only what it should. No drive-by refactors.
- Test changes read separately: `git diff main...HEAD -- tests/`.
- No new `skip`, looser assertion, swallowed error or unexplained dependency.
- The full check passes: `make check`, or whatever yours is.
- The pull request's CI checks are green, and you read the log of any that weren't.
- For infra: you read the plan yourself, especially every destroy and replace.

## Commands worth knowing

In Claude Code ([version checked](README.md#last-checked)). Other tools have most of
these under similar names; type `/help` in a session to see yours.

| Command | What it does |
|---------|--------------|
| `/init` | Draft a `CLAUDE.md` from the repo. Then cut it down. |
| `/memory` | Edit the rules files it has loaded |
| `/permissions` | See and edit allow, ask and deny rules by scope |
| `/sandbox` | Turn the sandbox on or off, where it's supported |
| `/hooks` | See the hooks that are configured |
| `/mcp` | Manage MCP servers |
| `/context` | See what's using the context window |
| `/compact [focus]` | Summarize the conversation to free up context |
| `/clear` | Start fresh. Do this between unrelated tasks. |
| `/rewind`, or Esc twice | Go back to an earlier point. Files changed only by shell commands aren't restored, so use git. |
| `/doctor` | Check the installation and settings |
| `gh pr checks` / `gh run view --log-failed` | See a pull request's checks, and the log of the ones that failed |
| `claude --continue` / `--resume` | Pick up the last session, or choose one |
| `claude -w <name>` | Work in a new git worktree |
| `claude -p "<prompt>"` | One-shot, non-interactive. Starts in Manual mode. |

**Codex CLI:** `--sandbox read-only|workspace-write|danger-full-access` and
`--ask-for-approval on-request|never`. Its Auto preset is `workspace-write` with
`on-request`. The other tools' modes are in
[Same Song, Different Band](HARNESSES.md#modes-and-the-off-switch).

## Scripts it writes for you

- Dry run by default. Real changes need `--apply`.
- Print each action before doing it. Log what was done.
- No hard-coded hosts, paths or secrets.
- First real run is yours, on one host or a small batch.

## When it goes wrong

| If it | Then |
|-------|------|
| keeps making the same mistake | add a line to the rules file |
| gets worse as the session goes on | handoff note, then a fresh session |
| invents a function, flag or package | point it at the installed source or the docs for your version |
| changes the test instead of the code | review test diffs on their own, and add the rule |
| tries something you've blocked, over and over | say in the rules file that it's blocked and why |
| asks about every little thing | add an allow rule for it |
| ran something it shouldn't have | add a deny rule and a hook, then check your sandbox |
| brings back output with instructions in it | treat it as untrusted, and tighten what that tool can reach |
