# Set me up

A walkthrough any AI assistant can follow to take someone through the Symphonic Method.
Part one is the three steps, in about twenty minutes. Part two, only for people who want
more, sets up a home for one subject. They say "set me up", and it does the rest, one
step at a time.

| File | What it is |
|------|------------|
| `WALKTHROUGH.md` | The walkthrough itself, written to the assistant. The one source for everything else here |
| `SKILL.md` | The skill form, for assistants that load skills, such as Claude |
| `AGENTS.md` | The instructions-file form, for coding agents that read `AGENTS.md` |

## Three ways to use it

- **Any chat app:** copy the whole walkthrough from the website's "Let your assistant
  set you up" page, paste it into a new conversation, and say "set me up". The page
  pulls its text straight from `WALKTHROUGH.md`, so it never falls behind.
- **As a skill:** download the ready-made `set-me-up.zip` from the website's "Let your
  assistant set you up" page or its skill set page (built by `skills/make_zips.py`), or
  put `SKILL.md` and `WALKTHROUGH.md` in a folder named `set-me-up` and add it to the
  assistant's skills. In Claude, at the time of writing, you zip the
  folder itself (so `set-me-up/` is at the top of the zip) and upload it in the skills
  settings. Leave this README out.
- **With a coding agent:** copy `AGENTS.md` and `WALKTHROUGH.md` into an empty folder,
  open the agent there, and say "set me up". Claude Code reads `CLAUDE.md` instead, so
  add a `CLAUDE.md` holding one line, `@AGENTS.md`, which loads it. (A full copy under
  that name works too; then keep the two the same.)

## Changing it

Change `WALKTHROUGH.md` only. `SKILL.md` and `AGENTS.md` just point at it, and the
website page includes it as it is. Keep the part before "Track A" (the core) under
about 2,500 words, so smaller assistants can hold it.
