# Symphony From Chaos
<!-- contents: Plain-English primer for anyone on working well with any AI assistant: the assistant's own "help me help you" starter kit, ten habits, two dozen everyday examples, sample rules notes, a cheat sheet and FAQ; no-terminal setups for notes on your phone (Obsidian) and GitHub in a browser; an optional technical setup with Git and scripts; and a technical edition for engineers working with coding agents -->

*Turn notes into harmony.* Session notes for working with AI, and the home of the
Symphonic Method.

Every project starts as noise. Half an idea in one chat, a decision buried in another,
a fix you meant to write down. Hand that to an AI assistant and you get a talented
session player who has never heard the song: it hums a few bars and fakes it.

This guide started out as that kind of noise, between the person who wrote it and the
assistant that helped (Claude). We worked through a long run of sessions together: a
band's website, a home network, scripts, and whatever else came up. The assistant forgot
everything between sessions, every single time. So we started writing things down. A
rules note it reads first. A list of what was decided, and why. A "where we left off"
note at the end of each session. Every note was a fix for something that kept going
wrong.

Bit by bit, the notes turned the noise into something that worked. Projects stopped
stalling halfway and got finished. Then we noticed that none of it was really about
computers, so we wrote it down for everyone. This guide was made the same way, right
down to its name, a play on notes of both kinds: a symphony from chaos.

*The [Foreword](FOREWORD.md) tells the longer version, from the assistant's side. That way
of working has a name now: [the Symphonic Method](METHOD.md).*

The habits ahead are those notes, tidied up for anyone. None of them needs any technical
skill, and they work in whichever AI app you already have: ChatGPT, Claude, Gemini,
Copilot or another.

**Two words you'll see a lot.** A **prompt** is whatever you type or say to the
assistant. A **Project** is a space in some AI apps (Claude and ChatGPT both have them)
that keeps one subject's instructions and files together, so every conversation in it
can see them. No Projects in your app? A note you paste in does the same job.

## Quick start

Pick the one that fits the time you have.

- **Ten minutes: one note.** Paste
  [prompt 10](PROMPTS.md#10-write-my-about-me-note) into your assistant. It interviews
  you and writes an "about me" note. Save it in your notes, and paste it in at the
  start of a conversation (or put it in your app's standing instructions, if it has
  them). That alone stops you re-explaining your family, your budget and your week.
- **An hour: the whole setup.** Copy the walkthrough from
  [Let your assistant set you up](SET-ME-UP.md) into a new conversation and say "set me
  up". It asks a few plain questions, then walks you through every note at your own
  pace.
- **Rather read first?** Start with the [overture](OVERTURE.md), one short page on
  privacy, and follow the **Next** links from there. The full reading order is in
  [The Symphonic Method in one minute](#the-symphonic-method-in-one-minute).

## The Symphonic Method in one minute

Everything here comes down to **three ideas, five notes and ten habits**. That's the
Symphonic Method, and the guide is laid out like a piece of music to teach it: an overture
on privacy, three movements (one for each idea), and a coda. Read the pages in the order
of their numbers. Each one ends with a **Next** link to the one after it, so you can't
get lost.

<div class="sfc-cards" markdown>

<div class="sfc-card sfc-card--patch sfc-card--wide" markdown>

<span class="sfc-kicker">Overture</span>
<span class="sfc-big">Your notes, your call</span>

Privacy first: what never goes in, where your notes live, and who's in charge.
You write these notes, you keep them, and you can delete them.

1. [Your notes, your call](OVERTURE.md)
2. [Foreword](FOREWORD.md), from the assistant that helped write the guide
3. [The Symphonic Method](METHOD.md), and this website built with it, in public

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">I. Tuning Up</span>
<span class="sfc-big">It only knows what you tell it.</span>

The assistant learns who you are and what you want.

<dl class="sfc-meta">
  <dt>Notes</dt><dd>About me, How I like to work</dd>
  <dt>Habits</dt><dd>1 to 3</dd>
</dl>

4. [Help me help you](HELP-ME-HELP-YOU.md)
5. [Let your assistant set you up](SET-ME-UP.md)
6. [The skill set](SKILL-SET.md), five skills for your assistant
7. [The Rudiments](HABITS.md), the ten habits
8. [Cover Songs](SAMPLE-RULES.md), rules notes to borrow

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">II. Rehearsal</span>
<span class="sfc-big">Write it down once.</span>

The notes and habits that carry the work from one session to the next.

<dl class="sfc-meta">
  <dt>Notes</dt><dd>What's in here, What we decided, Where we left off</dd>
  <dt>Habits</dt><dd>4 to 8</dd>
</dl>

9. [Everyday examples](EXAMPLES.md)
10. [Prompts to copy](PROMPTS.md)
11. [Templates](templates/README.md)

</div>

<div class="sfc-card" markdown>

<span class="sfc-kicker">III. Performance</span>
<span class="sfc-big">You stay in charge.</span>

Directing the work, checking it, and handing over more as trust grows.

<dl class="sfc-meta">
  <dt>Notes</dt><dd>All five, used well</dd>
  <dt>Habits</dt><dd>9 and 10</dd>
</dl>

12. [Getting better at it](GETTING-BETTER.md)
13. [Your notes, not their data](YOUR-NOTES.md), the longer read on privacy

</div>

<div class="sfc-card sfc-card--wide" markdown>

<span class="sfc-kicker">Coda</span>
<span class="sfc-big">The whole method on one cheat sheet</span>

14. [Cheat sheet](CHEATSHEET.md), to print, save or screenshot
15. [Common questions](FAQ.md)
16. [Afterword](AFTERWORD.md)

</div>

</div>

After that, pick what fits you from [Going further](#going-further): your notes on
your phone, on GitHub, or in the full technical setup. On the website, those pages are
under **Backstage** in the menu.

**Reading this on GitHub?** Click any link to open that page, and use your browser's
back button to come back. The files ending in `.md` are the pages, and you never need to
open anything else.

<div class="sfc-technical-card" markdown>

**The technical edition, for engineers.** If you work with coding agents, the
[technical edition](technical/README.md) is written for you: rules files, permission
configs, hooks, sandboxes, verification and evals, with a map of where each one lives in
Claude Code, Codex CLI, Gemini CLI, GitHub Copilot and Cursor.

</div>

## What changes

| Before | After |
|--------|-------|
| Explaining how you like things in every new conversation | A short rules note it reads every time |
| Good work lost somewhere in old chats | One home per subject, where you can find it again |
| Approving every tiny thing, or worrying it'll do something you didn't want | A clear line between what it can do on its own and what always waits for you |
| Big projects that fizzle out halfway | A plan in small steps, each with a check |
| Surprises after something is sent or changed | A look at the draft or the list of changes first, every time |
| Starting from scratch each time you come back | A short note that picks things up where you stopped |
| Advice that ignores your budget, your week or your family | An "about me" note that tells it who it's helping |
| Answers that sound sure but have a wrong date in them | A quick "what are you least sure about?" before you rely on it |

## Three ideas behind all of it

Every habit in this guide comes back to three simple ideas.

1. **It only knows what you tell it.** An assistant doesn't remember your last
   conversation unless something carries it over, and it can't see your papers unless
   you give them to it. Most frustration comes from forgetting this, and most of the
   habits are ways of handing it the right things without retyping them.
2. **Write it down once.** Anything you find yourself explaining twice belongs in a note
   it reads every time: how you like things, what it may do on its own, where a project
   stands.
3. **You stay in charge of anything that matters.** It drafts, sorts, researches and
   suggests. You decide. Anything that leaves your hands, costs money or can't be undone
   waits for your yes.

The guide follows these ideas in order, one movement each: **Tuning Up**, **Rehearsal**
and **Performance**.

It helps to picture a capable new helper in their first week: very quick, very willing,
and knows nothing about your life yet. You wouldn't hand them your checkbook on day one,
and you wouldn't make them ask before they fetch the mail. The habits are how you
get from day one to a helper who just knows how you like things.

## Start with five notes

The habits run on a few short notes the assistant reads, so it doesn't start from zero
each time. [Help me help you](HELP-ME-HELP-YOU.md) explains each one, in the
assistant's own words:

1. **About me:** who you are, the people you'll mention, your limits on money and time.
   One note, for every subject.
2. **How I like to work:** your rules for one subject, including what it may do on its
   own and what waits for you.
3. **What's in here:** one line per document in that subject's home.
4. **What we decided:** each decision, with the date and the reason.
5. **Where we left off:** what you're doing, where it stands, and one next step.

You don't have to write them yourself. [Prompt 10](PROMPTS.md#10-write-my-about-me-note)
interviews you and writes the first one in about ten minutes. Or hand your assistant
the walkthrough in [Let your assistant set you up](SET-ME-UP.md), say "set me up", and
it walks you through all five.

## The ten habits

[The Rudiments](HABITS.md) has each one in full, with an example to copy.

1. **[Give each subject its own home.](HABITS.md#1-give-each-subject-its-own-home)**
   One Project or folder per subject, not one endless conversation.
2. **[Write your rules down once.](HABITS.md#2-write-your-rules-down-once)** When it
   gets something wrong, add a rule so it never happens again.
3. **[Could you please not? Agree on what it can do without asking.](HABITS.md#3-could-you-please-not)**
   Drafting and research go ahead. Anything that leaves your hands waits for your yes.
4. **[Turn big jobs into small steps.](HABITS.md#4-turn-big-jobs-into-small-steps)**
   Each step ends with a check you can see, and the first one fits in twenty minutes.
5. **[Try it before it's real.](HABITS.md#5-try-it-before-its-real)** Read the draft,
   see the list of changes, keep a copy of the original.
6. **[Leave yourself a "where we left off" note.](HABITS.md#6-leave-yourself-a-where-we-left-off-note)**
   Next time, you start where you stopped.
7. **[Keep a someday list.](HABITS.md#7-keep-a-someday-list)** Write the idea down and
   get back to what you were doing.
8. **[Sort out the old stuff.](HABITS.md#8-sort-out-the-old-stuff)** One line per item:
   keep, note, let go or ask. Only what you tick gets done.
9. **[Keep your toolbox small.](HABITS.md#9-keep-your-toolbox-small)** Link it to as
   few of your other apps as you can, and take the most care with any that can send,
   buy or post for you.
10. **[Keep private things private.](HABITS.md#10-keep-private-things-private)**
    Passwords, ID numbers and bank numbers never go in.

Start with the first three. Add the rest as they come up.

## Getting better at it

- **[Ask well.](GETTING-BETTER.md#asking-well)** Say what it's for, who it's for and
  what done looks like, and give it the real thing to read.
- **[Check its work.](GETTING-BETTER.md#checking-its-work)** It sounds just as sure when
  it's wrong. Ask "what are you least sure about?" and check dates and numbers against
  the original.
- **[When things go sideways,](GETTING-BETTER.md#when-things-go-sideways)** move the fix
  into a note, so it sticks.
- **[Let it do more over time,](GETTING-BETTER.md#letting-it-do-more-over-time)** one
  kind of job at a time.
- **[Share a subject](GETTING-BETTER.md#sharing-a-subject-with-someone-else)** with
  someone else by keeping the notes where you can both see them.

## Everyday examples

[Everyday examples](EXAMPLES.md) walks through two dozen situations. Each one has its home, a
few rules, what the assistant may do alone, a small plan that starts tonight, and
prompts to try.

- **At home:** bills and paperwork, a trip, an aging parent, a medical appointment, a
  home project, meals, moving house, a side business, learning something new, a family
  occasion, a big purchase, a problem with a company, family stories, a job search,
  important papers, home maintenance, a school year, the holidays, and running a club.
- **At work** (in tools your workplace has approved): patient handouts, legal research
  memos, lesson plans, meeting notes, and a monthly report.

## Your first month

**Week 1: get set up**

1. Write your about-me note with
   [prompt 10](PROMPTS.md#10-write-my-about-me-note). It takes about ten minutes.
2. Pick two or three subjects, and make a Project for each one, or a folder of notes
   if your app doesn't have Projects.
3. Copy the [rules note template](templates/INSTRUCTIONS.example.md) into each one,
   and change it to suit you.
4. Add your "go ahead" and "ask me first" lists from
   [habit 3](HABITS.md#3-could-you-please-not).
5. Pick one thing you keep putting off and ask for a plan
   ([prompt 2](PROMPTS.md#2-make-me-a-plan)). Do the tiny first step tonight.
6. When you stop, ask for a where-we-left-off note
   ([prompt 3](PROMPTS.md#3-where-we-left-off)).

**Week 2: teach it how you like things.** Each time you correct it, add a rule. Before
you rely on anything important, ask what it's least sure about.

**Week 3: take on something you've been avoiding.** Plan a second project, or sort out
one drawer or folder with [prompt 4](PROMPTS.md#4-help-me-sort-this-out).

**Week 4: tidy up.** Read your rules notes through and cross out what no longer matters.
Move one kind of job one step along (see
[letting it do more over time](GETTING-BETTER.md#letting-it-do-more-over-time)).
Disconnect any apps you linked to it and haven't used.

That's it. Add the other habits as they come up.

## Prompts to copy

[Prompts to copy](PROMPTS.md) has eleven, ready to paste. The four to start with:

- **[Explain this to me](PROMPTS.md#5-explain-this-to-me),** for any letter, bill or
  form.
- **[Write my about-me note](PROMPTS.md#10-write-my-about-me-note),** once.
- **[Make me a plan](PROMPTS.md#2-make-me-a-plan),** for the thing you keep putting off.
- **[Where we left off](PROMPTS.md#3-where-we-left-off),** every time you stop.

## Templates

Blank versions of each note, ready to copy and fill in:

| Template | What it is |
|----------|------------|
| [About me](templates/ABOUT-ME.example.md) | One note about you, for every subject |
| [How I like to work](templates/INSTRUCTIONS.example.md) | A rules note for one subject |
| [What we decided](templates/DECISIONS.example.md) | Each decision, with the date and the reason |
| [A plan](templates/PLAN.example.md) | A plan in small phases, each with a check |
| [Where we left off](templates/HANDOFF.example.md) | A where-we-left-off note |
| [Someday list](templates/IDEAS.example.md) | Ideas for later |
| [All the templates](templates/README.md) | How to use them, plus the files for the technical setup |

## Going further

Your notes are the most valuable thing you'll build here, so keep them somewhere you
own. Pick the step that fits you. Each one works on its own, and you can move up later
without starting over.

| Step | What it is | Needs |
|------|------------|-------|
| Your AI app | Projects, instructions and files, as in the habits | Nothing new |
| [Notes on your phone](NOTES-ON-YOUR-PHONE.md) | Your notes in a free notes app, ready to paste into any assistant | A phone |
| [GitHub without the terminal](GITHUB-ON-THE-WEB.md) | Your notes on GitHub, with every version kept, and an assistant that can read and update them | A web browser |
| [The technical setup](GITHUB.md) | GitHub with Git on your computer, rules files, a settings file and scripts | A few typed commands |
| [The technical edition](technical/README.md) | The habits for engineers working with coding agents | A terminal, all day |

### The technical setup

If you're comfortable with a terminal, or curious, [the technical setup](GITHUB.md) turns the
same habits into something sturdier. Each subject becomes a folder on GitHub with a
full history of every change, the rules note becomes a file the assistant reads every
time it opens that folder, and a small settings file lets it save its work without
asking while anything risky still waits for you. It's entirely optional. Every habit
works without it.

Three more pages go further for anyone who wants them:

- [Working with Git](WORKING-WITH-GIT.md) covers the everyday Git commands and how to
  put things back.
- [Scripts and automation](AUTOMATION.md) has the scripts, ready to copy: checks on every change,
  a ping on your phone when the assistant needs you, and a copy of every repo at home
  among them.
- [Set me up, the technical way](SET-ME-UP-TECHNICAL.md) runs the setup walkthrough as a
  skill you build yourself, or with a coding agent.

If you work in a terminal all day, the [technical edition](technical/README.md) takes
the habits further for coding agents: permission rules, hooks and sandboxes, plans and
worktrees, reviewing an agent's diffs, evals, and fifteen worked examples for
sysadmins, developers and ML engineers.

## Help make it better

This guide lives on GitHub so anyone can help it grow. If something's wrong, unclear
or missing, or the habits worked for you in a way worth sharing, see
[how to contribute](CONTRIBUTING.md). The one firm rule: real stories only.

You're free to copy, share and adapt it, as long as you say where it came from. The
[license](LICENSE.md) has the details.
