# For robots and nerds

<p class="github-only"><strong>Reading this on GitHub?</strong> The boxes on this page
are filled in when the website is built, so here they look empty. The files are in
<a href="https://github.com/ysfish/ai-primer/tree/main/setup">the setup folder</a>.</p>

Every way into this guide that doesn't involve a mouse: addresses to hand an AI
assistant, commands to install the skill set, files to download, one-liners for a
terminal (the text window where you type commands), and the set-me-up walkthrough built
by hand. If you'd rather click, the [Start here](SET-ME-UP.md) page does the same job
with buttons.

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

## Set me up, the hand-built way

Two more ways to run the [set-me-up walkthrough](SET-ME-UP.md): build the skill folder
yourself, or open a coding agent in a folder that holds it. Both start the same way:
copy the walkthrough from [the bottom of that page](SET-ME-UP.md#the-walkthrough), or
fetch it with the `curl` line above, and save it as `WALKTHROUGH.md`.

### Build the skill yourself

A skill is a folder of instructions an assistant follows when a job comes up. The
[ready-made zip](assets/downloads/skills/set-me-up.zip) is this folder, already zipped.
To build it by hand:

1. Make a folder called `set-me-up`.
2. Save the walkthrough in it as `WALKTHROUGH.md`.
3. Save the text below in it as `SKILL.md`.
4. Zip the folder itself, so `set-me-up/` is at the top of the zip, and upload it where
   your app keeps skills.

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/SKILL.md"
```

</div>

### With a coding agent

Coding agents such as Claude Code, Codex and Cursor read an instructions file in the
folder they open.

1. Make an empty folder.
2. Save the walkthrough in it as `WALKTHROUGH.md`.
3. Save the text below in it as `AGENTS.md`. Claude Code reads `CLAUDE.md` instead, so
   save a second copy under that name.
4. Open the agent in that folder and say "set me up".

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/AGENTS.md"
```

</div>

In Claude Code, the plugin above installs set me up along with the rest of the set.

## What to say once they're in

| Skill | Say | What it does |
|-------|-----|--------------|
| Set me up | "Set me up" | Walks you through your first notes, at your own technical level |
| New subject | "New subject: the garden" | Gives a new subject its own home and five short notes |
| Handoff | "Let's stop here" | Leaves a where-we-left-off note, and picks up from it next time |
| Sound check | "Sound check this" | Checks a draft, plan or list of changes before it's used |
| Tidy my notes | "Tidy my notes" | Suggests what to keep, merge or let go, and changes only what you pick |
