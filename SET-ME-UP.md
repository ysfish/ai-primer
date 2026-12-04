# Let your assistant set you up

<p class="github-only"><strong>Reading this on GitHub?</strong> The boxes on this page
are filled in when the website is built, so here they look empty. Open
<a href="https://github.com/ysfish/ai-primer/blob/main/setup/WALKTHROUGH.md">the
walkthrough itself</a> and use GitHub's copy button for the whole file, at the top
right of it. The skill and coding-agent files are in
<a href="https://github.com/ysfish/ai-primer/tree/main/setup">the setup folder</a>.</p>

You don't have to set up your notes by hand. The walkthrough at the bottom of this page
is a set of instructions written for your AI assistant. Give it to the assistant, say
"set me up", and it walks you through the whole setup, one step at a time, at your
own level.

It works with any assistant that can hold a few pages of text: Claude, ChatGPT,
Gemini, Copilot, or one that runs on your own computer.

1. [What happens](#what-happens)
2. [Using it in any chat app](#using-it-in-any-chat-app)
3. [As a skill or with a coding agent](#as-a-skill-or-with-a-coding-agent)
4. [The walkthrough](#the-walkthrough)

## What happens

The assistant asks a few plain questions to see where you're starting from, then picks
one of three ways to keep your notes:

- **Notes on your phone,** in a notes app. Nothing technical, and it works with any
  assistant. This is where most people start.
- **GitHub in a web browser,** for a full history of every change, and an assistant
  that can read your notes itself.
- **Git on your computer,** for people who like the technical side.

Whichever it picks, it then:

1. Interviews you for your about-me note.
2. Helps you choose one subject, and writes that subject's notes.
3. Shows you where to put your rules, so every conversation starts with them.
4. Does one real task with you, so you can see the difference.
5. Practises a handoff: you stop, start a new conversation, and pick up where you left
   off.
6. Ends with a short summary of what it made, where, and how to undo it.

Most people finish in under an hour, and you can stop whenever you like. It asks before
it makes or changes anything. Making accounts, typing passwords and approving access
always stay with you, and it will never ask you for a password.

These are the same notes the rest of this guide describes, from
[Help me help you](HELP-ME-HELP-YOU.md). The walkthrough just does the setting up with
you.

## Using it in any chat app

1. Start a new conversation.
2. Go to [the walkthrough](#the-walkthrough) at the bottom of this page and press the
   **Copy the walkthrough** button. That puts the whole thing on your clipboard, ready
   to paste.
3. Paste it into the conversation, and send it with "set me up" on the line after it.

If your app says the message is too long, attach it as a file instead: save the text as
a file called `set-me-up.md` and attach that.

## As a skill or with a coding agent

**As a skill.** Some assistants, Claude among them, can load a skill: a folder of
instructions they follow when a job comes up. Set me up is the first of the five skills
in [the Symphonic Method skill set](SKILL-SET.md), and it comes ready to upload:

<a class="md-button md-button--primary" href="assets/downloads/skills/set-me-up.zip" download>Download set-me-up (zip)</a>

Upload the zip where your app keeps skills. In Claude, at the time of writing, that's
**Customize**, then **Skills**, with the setting for code execution and file creation
turned on. In other apps, look for "skills" in the settings. After that, saying "set me
up" in any conversation starts it.

Want the other four skills too?
[Download the whole set](assets/downloads/symphonic-method-skills.zip) instead, or see [how to use them](SKILL-SET.md#how-to-use-them), Claude Code's plugin
included.

If you'd rather build the folder yourself, make a folder called `set-me-up` with two
files in it: the walkthrough below, saved as `WALKTHROUGH.md`, and this one, saved as
`SKILL.md`. Then zip the folder itself, so `set-me-up/` is at the top of the zip.

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/SKILL.md"
```

</div>

**With a coding agent.** Coding agents such as Claude Code, Codex and Cursor read an
instructions file in the folder they open. Make an empty folder, save the walkthrough
in it as `WALKTHROUGH.md`, and save this as `AGENTS.md` (Claude Code reads `CLAUDE.md`,
so save a second copy under that name):

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/AGENTS.md"
```

</div>

Open the agent in that folder and say "set me up".

Once you're set up, the rest of [the skill set](SKILL-SET.md) is for everyday use:
starting a new subject, leaving a handoff, a sound check, and tidying your notes.

## The walkthrough

<a class="md-button md-button--primary walkthrough-copy" href="https://raw.githubusercontent.com/ysfish/ai-primer/main/setup/WALKTHROUGH.md">Copy the walkthrough</a>

Press the button, then paste into a new conversation and say "set me up". If the
button doesn't work on your phone, [open the walkthrough as plain text](https://raw.githubusercontent.com/ysfish/ai-primer/main/setup/WALKTHROUGH.md),
select all of it, and copy it from there.

This is what you're copying, if you'd like to read it first:

<div class="walkthrough-text" markdown>

````markdown
--8<-- "setup/WALKTHROUGH.md"
````

</div>

<a class="md-button md-button--primary walkthrough-copy" href="https://raw.githubusercontent.com/ysfish/ai-primer/main/setup/WALKTHROUGH.md">Copy the walkthrough</a>
