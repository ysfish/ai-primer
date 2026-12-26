# The Rudiments

*The habits behind the method.*

Drummers practice a handful of basic patterns, the rudiments, until they're automatic,
and build everything else on them. These habits are the rudiments behind
[the Symphonic Method](METHOD.md): its three steps and its one rule, each with an example
you can copy. None of them needs any technical skill, and they work in any AI app. If you
haven't yet, do the [three small steps on the home page](README.md#try-it-in-ten-minutes)
first.

- **Tell it who you are:** [write your rules down once](#2-write-your-rules-down-once)
- **Leave a note when you stop:**
  [leave yourself a "where we left off" note](#6-leave-yourself-a-where-we-left-off-note)
- **Fix the note, not the chat:** [add a line when it slips](#fix-the-note-not-the-chat)
- **You stay in charge:** [could you please not?](#3-could-you-please-not),
  [try it before it's real](#5-try-it-before-its-real) and
  [keep private things private](#10-keep-private-things-private)
- **When a job gets bigger:**
  [turn big jobs into small steps](#4-turn-big-jobs-into-small-steps)

## Tell it who you are

### Write your rules down once { #2-write-your-rules-down-once }

Most AI apps have a spot for standing instructions. In a Claude Project it's the
Project's instructions. Whatever you write there, the assistant reads at the start of
every conversation, so you only ever have to say it once.

Good rules are short and specific. A few examples:

- **For anyone:** "Give me the answer first. Tell me when you're not sure. Ask me one
  question at a time."
- **A doctor:** "Write patient handouts at a sixth-grade reading level."
- **A lawyer:** "Never invent a case or a citation. Mark anything I need to check
  against the original source."
- **A grandparent:** "Explain any word I might not know, and give me one step at a
  time."
- **A tinkerer:** "Anything that changes my computer gets a test run first, and I do the
  first real run myself."

**What a good rule looks like:** "Be helpful" changes nothing. "Keep emails under five
sentences" changes every email. A good rule is one you could check: either it did it or
it didn't.

Here's a whole rules note for planning a family trip. It takes two minutes to write and
saves you repeating yourself in every conversation:

> This Project is for planning our summer trip. There are four of us: two adults and two
> kids, ages 7 and 11. We like quiet places more than busy ones.
>
> - Give me two or three options with your pick first, not a long list.
> - Keep the whole trip under $3,000, and say what each option costs.
> - No more than three hours in the car in one day.
> - Ask me before you book, pay for or reserve anything.

There's a blank starting point in
[templates/INSTRUCTIONS.example.md](templates/INSTRUCTIONS.example.md), and ten finished
ones to borrow, from a student to a doctor, in [rules notes to borrow](SAMPLE-RULES.md).

**One note about you, too.** A rules note covers one subject. Some things are true in
every subject: who you are, the people you'll mention, your budget, how much time you
usually have. Put those in one short "about me" note, in your app's personal
instructions or memory if it has them, or at the top of each rules note. It's the
first note the assistant would ask for, and
[Help me help you](HELP-ME-HELP-YOU.md#an-about-me-note) has an example and a prompt
that writes it with you.

## Leave a note when you stop

### Leave yourself a "where we left off" note { #6-leave-yourself-a-where-we-left-off-note }

Every new conversation starts fresh. So before you stop for the day, ask for a short
note:

- what we're working on,
- where things stand,
- what we've decided,
- what's still open,
- and exactly one next step.

Save it in the subject's home (in a Claude Project, add it as a file). Next time, start
with: "Read the where-we-left-off note from Tuesday and let's carry on." Keep the old
notes. Together they're the story of the project. Here's one:

> Where we left off: kitchen refresh, March 12
>
> Working on: choosing a contractor for new counters and a sink.
>
> Where things stand: three quotes in. Two are under budget.
>
> Decided: keeping the cabinets, and painting them ourselves in April.
>
> Still open: does the cheapest quote include taking away the old counter?
>
> Next step: email the cheapest contractor and ask about removal.

It's also the easiest way out of a long conversation that has wandered off track. Ask
for the note, start a fresh conversation, and paste it in. There's a template in
[templates/HANDOFF.example.md](templates/HANDOFF.example.md).

Decisions deserve a note of their own. Each where-we-left-off note says what's open
on one day, and the decisions end up scattered across them. A "what we decided" note
keeps one line per decision, with the date and the reason, so the assistant never
suggests the roofer you already ruled out. There's a template in
[templates/DECISIONS.example.md](templates/DECISIONS.example.md).

## Fix the note, not the chat

When the assistant gets something wrong, don't just correct it in the chat. Add a line
to your rules note, so it never comes up again. Within a few weeks your rules note
is a pretty good description of how you like to work. Keep it to about a page, and every
few months read it through and cross out anything that no longer matters.

[When things go sideways](GETTING-BETTER.md#when-things-go-sideways) lists the common
slips, and the line that fixes each.

## You stay in charge

### Could you please not? { #3-could-you-please-not }

*Agree on what it can do without asking.*

An assistant that asks permission for everything wears you out, and you end up saying
yes without reading. One that never asks will eventually do something you didn't want.
The fix is to draw a clear line and write it into your rules.

Here's a line that works for most people:

- **Go ahead without asking:** drafting, summarizing, organizing, researching, making
  lists and plans, and saving notes into this subject's home.
- **Always ask me first:** anything that leaves my hands or can't be taken back.
  Sending a message, paying, booking, signing, deleting, posting publicly, or sharing
  with someone new.

Your lists will be a little different for each subject:

| Subject | Go ahead | Ask me first |
|---------|----------|--------------|
| Household bills | Summarize letters, keep the to-do list, draft replies | Paying, cancelling, changing a plan |
| A trip | Research, compare prices, draft a day-by-day plan | Booking, paying, sharing the plan |
| A side business | Draft product descriptions, tally sales, plan the week | Posting publicly, emailing customers, ordering stock |
| Caring for a parent | Keep the appointment log, draft questions for the doctor | Contacting anyone, sharing anything about them |

**What a good "ask" looks like:** when it stops to check, it should show you exactly what
it's about to do. That means the email itself and who it's going to, or the item, the
price and the store. Then it waits. You read it and say "send it", or tell it what to
change. Nothing goes out half-checked.

Agree on a couple of short phrases that mean "yes, do it", like "send it" or "go
ahead". Approving becomes two words instead of a back-and-forth.

Start strict. It's easy to move something from "ask me first" to "go ahead" once you've
seen it done well a few times, and there's more on that in
[letting it do more over time](GETTING-BETTER.md#letting-it-do-more-over-time).
Even if your assistant
can't send or book anything itself yet, write the line down. It keeps drafts and
suggestions in their lane, and you'll be ready if you ever connect it to your email or
calendar.

This one habit made the biggest difference for us. In our [technical setup](GITHUB.md), it's
what let the assistant save its work on its own while anything risky still waited for
a yes.

### Try it before it's real { #5-try-it-before-its-real }

Before anything goes live, have a look at it first.

- **Letters, emails and posts:** read the draft before it's sent.
- **Changes to a document or spreadsheet:** ask it to show you exactly what it would
  change before it changes anything, and keep a copy of the original.
- **Moving or renaming lots of files or photos:** ask for a before-and-after list
  first, then do it on a copy.
- **A message to a big group:** send it to yourself first, and read it the way they
  will.
- **For the technical crowd:** scripts get a "dry run" mode that shows what would happen
  without doing it, and you run the first real test yourself.

A good question before anything goes live: "What could go wrong with this, and how would
we undo it?" You stay the person who knows what actually happened, and nothing comes as
a surprise.

### Keep private things private { #10-keep-private-things-private }

- **Never** give an AI your passwords, ID numbers, or card or bank numbers.
- **Patient, client and other confidential information** only goes into an AI tool your
  organization has approved for it. When in doubt, use stand-ins like "Patient A" or
  "Client X".
- **Money and medical details:** keep only what you need, only in a place you trust, and
  leave them out of anything you share.
- **About other people:** ask yourself whether they'd be comfortable seeing what you
  wrote. "My neighbor" or "Mom" is often all the assistant needs.
- **Photos of documents:** cover account numbers, ID numbers and signatures first.
- **Before you share anything** the assistant helped you make, read it with fresh eyes
  for names and details that shouldn't travel.

Plenty is fine to share: your own writing, general questions ("what should I ask about
a new roof?"), plans, recipes, and letters with the account numbers covered up.

## When a job gets bigger

### Turn big jobs into small steps { #4-turn-big-jobs-into-small-steps }

Big projects stall because the next step isn't clear. So for anything bigger than an
afternoon, ask for a plan in small phases, where each phase ends with a check you can
actually see: "the guest list is final", "a colleague has read the draft", "the new
shelf is up".

Two things make these plans work:

- **Make the first step tiny.** Something you can do in twenty minutes tonight, with
  nothing to buy. Getting started is the hardest part, so make it easy.
- **Ask it to list what it couldn't confirm**, so you know what to double-check.

Here's what that looks like for clearing out a packed garage:

> Done looks like: the car fits, and everything left has a place.
>
> Phase 0, tonight (20 minutes): photograph each wall and the floor. Check: photos
> saved.
>
> Phase 1, Saturday morning: pull out anything broken or obviously trash. Check: one
> trip to the dump.
>
> Phase 2: sort what's left into keep, give away and sell. Check: three piles, nothing
> in between.
>
> Phase 3: take the give-away pile to the donation center. Check: the pile is gone.
>
> Phase 4: put up two shelves and a pegboard for what stays. Check: nothing on the floor
> but the car.
>
> Not confirmed: whether the donation center takes old paint. Call first.

A written plan remembers where you were. You can stop halfway through and come back a
month later without losing anything. That, more than anything, is what gets projects
finished instead of abandoned.

**When a plan stalls,** don't push harder. Ask "What's the smallest next step from
here?" or "What's stopping this?" Usually the next step was too big, or it needed
something you didn't have yet. Shrink it until it fits in twenty minutes.

For anything brand new, start one step earlier: have the assistant ask you questions,
one at a time, until it really understands what you want. Then have it write down what
you decided, and only then the plan. It's a little slower on day one and much faster
after that. There's a plan template in [templates/PLAN.example.md](templates/PLAN.example.md).

## More, when you want it

These habits used to live on this page. They're now in
[Getting better at it](GETTING-BETTER.md), for when your notes grow:

- <a id="1-give-each-subject-its-own-home"></a>[Give each subject its own home](GETTING-BETTER.md#give-each-subject-its-own-home)
- <a id="7-keep-a-someday-list"></a>[Keep a someday list](GETTING-BETTER.md#keep-a-someday-list)
- <a id="8-sort-out-the-old-stuff"></a>[Sort out the old stuff](GETTING-BETTER.md#sort-out-the-old-stuff)
- <a id="9-keep-your-toolbox-small"></a>[Keep your toolbox small](GETTING-BETTER.md#keep-your-toolbox-small)
