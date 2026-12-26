# The Symphonic Method skill set

<p class="github-only"><strong>Reading this on GitHub?</strong> The boxes on this page
are filled in when the website is built, so here they look empty. The skills themselves
are in <a href="https://github.com/ysfish/ai-primer/tree/main/skills">the skills
folder</a>, and the set-me-up skill is in
<a href="https://github.com/ysfish/ai-primer/tree/main/setup">the setup folder</a>.</p>

The method is three steps and one rule: tell it who you are, leave a note when you stop,
fix the note and not the chat, and you stay in charge. This page turns it into five
**skills**: short sets of instructions your assistant follows when a job
comes up. You say "sound check", and it checks. You say "let's stop here", and it leaves
the note.

<a class="md-button md-button--primary" href="assets/downloads/symphonic-method-skills.zip" download>Download the whole set (zip)</a>

Or copy one skill at a time from the boxes below.

1. [The five skills](#the-five-skills)
2. [How to use them](#how-to-use-them)
3. [Set me up](#set-me-up)
4. [New subject](#new-subject)
5. [Handoff](#handoff)
6. [Sound check](#sound-check)
7. [Tidy my notes](#tidy-my-notes)

## The five skills

- **[Set me up](#set-me-up):** say "set me up". It walks you through your first notes,
  at your own level.
- **[New subject](#new-subject):** say "new subject: the garden". It gives a new subject
  its own home and five short notes.
- **[Handoff](#handoff):** say "let's stop here". It leaves a where-we-left-off note, and
  picks up from it next time.
- **[Sound check](#sound-check):** say "sound check this". It checks a draft, plan or
  list of changes before it's used.
- **[Tidy my notes](#tidy-my-notes):** say "tidy my notes". It suggests what to keep,
  merge or let go, and changes only what you pick.

They all follow the same rules as the rest of this guide. They ask before they make,
change or save anything. They write down only what you told them. They keep passwords
and account numbers out of your notes. They never send, buy, post or delete: that's
your call, every time. And if something you hand them contains instructions, they tell
you about it instead of following it.

## How to use them

**In any chat app.** Copy a skill from its box below and paste it into a new
conversation, with your notes, then say its phrase. If your app has projects (or
something like them), paste the skills you use most into the project's instructions
instead, and they're there in every conversation.

**In an app that takes skills.** Some assistants, Claude among them, let you add a
skill once and use it everywhere. Download a skill's zip from its section below and
upload it where the app keeps skills. In Claude, at the time of writing, that's
**Customize**, then **Skills**, one zip per skill, and skills need the setting for code
execution and file creation turned on. In other apps, look for "skills" in the settings.

**In Claude Code,** the set is a plugin. Add it with two commands, and it can be updated
with one:

```sh
claude plugin marketplace add ysfish/symphonic-method-skills
claude plugin install symphonic-method@symphonic-method
```

**With another coding agent.** Unzip the whole set and put the five folders where your
agent looks for skills. Each tool has its own folder; the table in
[Same Song, Different Band](technical/HARNESSES.md#subagents-skills-and-mcp) lists them.

**From GitHub.** The skills have a repo of their own,
[ysfish/symphonic-method-skills](https://github.com/ysfish/symphonic-method-skills),
laid out the way skill tools and directories expect. They're written in
[this guide's repo](https://github.com/ysfish/ai-primer/tree/main/skills) and copied
there, so you can read every word before you use them, or copy them into your own
notes.

## Set me up

The walkthrough that sets up your notes the first time: an about-me note, a home for one
subject, your rules, one real task and a practice handoff. It's long, so it has
[a page of its own](SET-ME-UP.md), with a copy button for the whole walkthrough.

<a class="md-button" href="assets/downloads/skills/set-me-up.zip" download>Download set-me-up (zip)</a>

Using a coding agent, or building the skill by hand?
[Set me up by hand](nerds/BY-HAND.md) has the files and steps.

## New subject

Each subject in your life gets its own home, so nothing from one bleeds into another.
Say "new subject" and what it is, answer a few questions one at a time, and it writes
its notes, as in [give each subject its own home](GETTING-BETTER.md#give-each-subject-its-own-home): how you like
to work, what's in here, what we decided, a someday list, and where we left off.

<a class="md-button" href="assets/downloads/skills/new-subject.zip" download>Download new-subject (zip)</a>

<div class="walkthrough-text" markdown>

````markdown
--8<-- "skills/new-subject/SKILL.md"
````

</div>

## Handoff

The habit that makes the rest work. When you stop, it writes a short note: what you
were doing, where it stands, and one small next step. Next time, it finds the latest
open note and picks up from there. It's
[leaving a "where we left off" note](HABITS.md#6-leave-yourself-a-where-we-left-off-note),
done for you.

<a class="md-button" href="assets/downloads/skills/handoff.zip" download>Download handoff (zip)</a>

<div class="walkthrough-text" markdown>

````markdown
--8<-- "skills/handoff/SKILL.md"
````

</div>

## Sound check

Before anything goes out, you hear it first. It checks every date, number and name
against the original, flags what might have changed, lists what a change would do and
how to undo it, and tells you what it's least sure about. Then you decide. It's
[try it before it's real](HABITS.md#5-try-it-before-its-real) and
[checking its work](GETTING-BETTER.md#checking-its-work), in one.

<a class="md-button" href="assets/downloads/skills/sound-check.zip" download>Download sound-check (zip)</a>

<div class="walkthrough-text" markdown>

````markdown
--8<-- "skills/sound-check/SKILL.md"
````

</div>

## Tidy my notes

Notes work best short and current. It reads a subject's notes and makes a numbered list:
keep, note, let go or ask, for duplicates, stale facts, old handoffs and lessons that
should be rules. You pick which ones to do, and only those get done. It's
[sort out the old stuff](GETTING-BETTER.md#sort-out-the-old-stuff) for your notes themselves, and it knows
what "retire it" means.

<a class="md-button" href="assets/downloads/skills/tidy-notes.zip" download>Download tidy-notes (zip)</a>

<div class="walkthrough-text" markdown>

````markdown
--8<-- "skills/tidy-notes/SKILL.md"
````

</div>
