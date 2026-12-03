# The Symphonic Method™ skill set

Skills any AI assistant can follow, one for each everyday move in the Symphonic Method.
The website's [skill set page](https://symphonyfromchaos.com/SKILL-SET/) shows each one
in a box to copy, with a download for each.

| Folder | Say | What it does |
|--------|-----|--------------|
| `../setup/` | "Set me up" | The first setup. Its skill and walkthrough live in the setup folder |
| `new-subject/` | "New subject" | Gives a new subject its own home and five short notes |
| `handoff/` | "Let's stop here" | Leaves a where-we-left-off note, and picks up from it |
| `sound-check/` | "Sound check this" | Checks a draft, plan or list of changes before it's used |
| `tidy-notes/` | "Tidy my notes" | Suggests what to keep, merge or let go; changes only what you pick |

## Using them

- **Any chat app:** paste a `SKILL.md` into a new conversation, with your notes, and say
  its phrase.
- **Apps that take skills, such as Claude:** upload a skill's zip from the website. Each
  zip has the skill's folder at the top, and the folder name matches the skill's name.
- **Coding agents:** put the folders where your agent looks for skills. The technical
  edition's "Same Song, Different Band" page has a table of where each tool looks.

## Changing them

- Each paragraph and list item in a `SKILL.md` stays on one line, so the boxes on the
  website wrap it. The note layouts match "The notes" in `../setup/WALKTHROUGH.md`; if
  one changes, change the other.
- After changing any skill, or the setup skill, rebuild the downloads:

  ```sh
  python3 skills/make_zips.py --dry-run   # show what it would write
  python3 skills/make_zips.py             # write the zips into assets/downloads/
  ```

  A check on every pull request runs `python3 skills/make_zips.py --check` and fails if
  a zip is out of date.
