# For robots and nerds

Every way into this guide that doesn't involve a mouse: addresses to hand an AI
assistant, commands to install the skill set, files to download, and one-liners for a
terminal (the text window where you type commands). If you'd rather click, the
[Start here](SET-ME-UP.md) page does the same job with buttons.

## Hand an assistant an address

Nothing to install. Paste one of these into any assistant that can read web pages.

| Address | What it's for |
|---------|---------------|
| `https://symphonyfromchaos.com/setup/WALKTHROUGH.md` | The set-me-up walkthrough, written to the assistant |
| `https://symphonyfromchaos.com/llms.txt` | A map of the guide: every page with a line about it |
| `https://symphonyfromchaos.com/llms-full.txt` | The whole guide in one file, in reading order |
| Any page, with `.md` on the end | Plain text of that page, like `https://symphonyfromchaos.com/METHOD.md` |
| `https://symphonyfromchaos.com/robots.txt` | Welcomes every crawler, and gives a short tour |
| `https://symphonyfromchaos.com/sitemap.xml` | A list of every page, for search engines |

The one to start with:

```text
Read https://symphonyfromchaos.com/setup/WALKTHROUGH.md and set me up.
```

The plain-text copies are made fresh each time the site is built, so they never fall
behind the pages you read here. [How this website is built](WEBSITE.md#who-can-find-it)
explains the files.

## Install the skill set

The five skills from [the skill set](SKILL-SET.md) also live in their own repo,
[ysfish/symphonic-method-skills](https://github.com/ysfish/symphonic-method-skills).

In Claude Code, as a plugin:

```sh
claude plugin marketplace add ysfish/symphonic-method-skills
claude plugin install symphonic-method@symphonic-method
```

In other coding agents (Codex, Cursor, Copilot and more), with the
[skills](https://github.com/vercel-labs/skills) command-line tool:

```sh
npx skills add ysfish/symphonic-method-skills
```

## Download the files

| What | Where |
|------|-------|
| The whole set, one zip | [symphonic-method-skills.zip](assets/downloads/symphonic-method-skills.zip) |
| Set me up | [set-me-up.zip](assets/downloads/skills/set-me-up.zip) |
| New subject | [new-subject.zip](assets/downloads/skills/new-subject.zip) |
| Handoff | [handoff.zip](assets/downloads/skills/handoff.zip) |
| Sound check | [sound-check.zip](assets/downloads/skills/sound-check.zip) |
| Tidy my notes | [tidy-notes.zip](assets/downloads/skills/tidy-notes.zip) |

The same skills as plain files are in the
[skills folder](https://github.com/ysfish/ai-primer/tree/main/skills), and the
set-me-up walkthrough, skill and instructions file are in the
[setup folder](https://github.com/ysfish/ai-primer/tree/main/setup).

## From a terminal

The whole guide, copied to the clipboard on a Mac (on Linux, swap `pbcopy` for
`xclip -selection clipboard`):

```sh
curl -s https://symphonyfromchaos.com/llms-full.txt | pbcopy
```

The walkthrough, saved in the folder you're in:

```sh
curl -sO https://symphonyfromchaos.com/setup/WALKTHROUGH.md
```

The skills, as a repo of your own:

```sh
git clone https://github.com/ysfish/symphonic-method-skills.git
```

The whole guide, every page and its history:

```sh
git clone https://github.com/ysfish/ai-primer.git
```

## Set up a coding agent by hand

The short version of [Set me up, the technical way](SET-ME-UP-TECHNICAL.md#with-a-coding-agent):

1. Make an empty folder.
2. Save the walkthrough in it as `WALKTHROUGH.md`.
3. Save [setup/AGENTS.md](https://github.com/ysfish/ai-primer/blob/main/setup/AGENTS.md)
   in it as `AGENTS.md`. Claude Code reads `CLAUDE.md` instead, so save a second copy
   under that name.
4. Open the agent in that folder and say "set me up".

## What to say once they're in

| Skill | Say | What it does |
|-------|-----|--------------|
| Set me up | "Set me up" | Walks you through your first notes, at your own technical level |
| New subject | "New subject: the garden" | Gives a new subject its own home and five short notes |
| Handoff | "Let's stop here" | Leaves a where-we-left-off note, and picks up from it next time |
| Sound check | "Sound check this" | Checks a draft, plan or list of changes before it's used |
| Tidy my notes | "Tidy my notes" | Suggests what to keep, merge or let go, and changes only what you pick |
