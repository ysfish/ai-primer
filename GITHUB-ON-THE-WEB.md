# GitHub without the terminal

<!-- nav-top -->
[← Back to the start](README.md)

GitHub is a website for keeping files, with a full history of every change. Programmers
use it for code, but it's just as good for plain notes. This page sets it up for your
[starter kit](HELP-ME-HELP-YOU.md#the-starter-kit-five-notes) using nothing but a web
browser, or the GitHub app on your phone. No commands, nothing to install on your
computer.

Why bother, when [notes on your phone](NOTES-ON-YOUR-PHONE.md) already work? Two
reasons:

- **Every version is kept.** Change a note, and the old version is still there, with
  the date. Nothing is ever really lost.
- **Your assistant can work in it directly.** Connect an assistant to GitHub, and it
  can read your notes without you pasting them, and, if your app allows it, save its
  changes itself.

1. [A few words first](#a-few-words-first)
2. [Make an account](#make-an-account)
3. [Make your first repo](#make-your-first-repo)
4. [Add and change notes](#add-and-change-notes)
5. [Looking back and putting things back](#looking-back-and-putting-things-back)
6. [On your phone](#on-your-phone)
7. [Connecting your assistant](#connecting-your-assistant)
8. [A rules file for your assistant](#a-rules-file-for-your-assistant)
9. [Keeping it safe](#keeping-it-safe)
10. [Bringing in notes from your phone](#bringing-in-notes-from-your-phone)
11. [When you want more](#when-you-want-more)

## A few words first

GitHub has its own words for ordinary things. These are the only ones you need:

| GitHub says | It means |
|-------------|----------|
| Repository, or repo | A folder of files with its own history. One per subject, or one for all your notes |
| Commit | Saving a change. Each one has a short note saying what changed |
| History | The list of every saved change, newest first |
| Private | Only you, and anyone you invite, can see it |
| Markdown, or `.md` | Plain text with a few extras, like `#` for a heading and `-` for a bullet. Every note here is one |

## Make an account

1. Go to github.com and sign up. The free plan is all you need, and it includes private
   repos.
2. Turn on two-factor sign-in when GitHub asks (or in **Settings**, then **Password and
   authentication**). Your notes are only as safe as your login.

## Make your first repo

1. Click the **+** at the top right, then **New repository**.
2. Name it something plain, like `notes`.
3. Choose **Private**. This one matters.
4. Tick **Add a README file**. That's the "what's in here" note for the whole repo.
5. Click **Create repository**.

You now have a private repo with one file in it. One repo for all your notes is the
simplest start, with a folder inside for each subject.

## Add and change notes

**To add a note:** in your repo, click **Add file**, then **Create new file**. Type a
name ending in `.md`, like `About me.md`. To put it in a folder, type the folder name and
a slash first: `Life admin/How I like to work.md` makes the folder too. Paste or type the
note, then click **Commit changes**, add a few words about what you did, and click
**Commit changes** again to save.

**To change a note:** open it, click the pencil icon, make your change, and commit it
the same way.

**What to put in first:**

```
notes
├── README.md
├── About me.md
└── Life admin
    ├── How I like to work.md
    ├── What we decided.md
    ├── Someday list.md
    └── Where we left off, 2026-03-12.md
```

The `README.md` says what's in here, one line per folder.

The prompts in [Start in ten minutes](HELP-ME-HELP-YOU.md#start-in-ten-minutes) will
write the first versions for you. Save each one as its own file.

## Looking back and putting things back

- **See every change:** on any note, click **History**. Each line is one saved change,
  with its date and note. Click one to see exactly what changed: removed lines in red,
  added lines in green.
- **Get an old version back:** open that change in the history, view the file as it
  was then, and copy the text. Then open the note as it is now, click the pencil, paste
  the old text over it, and commit. The history keeps both, so even this can be undone.

## On your phone

The free GitHub app for iPhone and Android can browse your repos and edit notes. Open
your repo, tap **Browse code**, open a note, and choose **Edit file** from the menu at
the top right. The website works in your phone's browser too, which is the easier way
to add a new note.

## Connecting your assistant

Many AI apps can connect to GitHub. What they can do varies: some only read your
files, and some can save changes too. Look for GitHub in your app's connectors,
integrations or settings. In Claude, you can add files from a repo to a Project, and
Claude's coding tools can save changes back.

When you connect, GitHub asks which repos the app may use. Choose **Only select
repositories** and pick just the ones it needs. You can change the list any time in
GitHub's **Settings**, under **Applications**.

Once it's connected, start a conversation with something like:

> Read About me.md and the Life admin folder in my notes repo, then let's carry on from
> the latest where-we-left-off note.

## A rules file for your assistant

An assistant that saves its own changes needs to know what it may do. Add a file called
`CLAUDE.md` at the top of the repo (other assistants read `AGENTS.md`, so you can save
the same text under both names). Something like this works for a notes repo:

> Rules for this repo
>
> - This repo holds my personal notes, one folder per subject.
> - Start by reading About me.md, and the subject's "How I like to work" note.
> - You can add and change notes without asking. Say what you changed at the end.
> - Ask me before deleting or renaming any note or folder.
> - Every saved change gets a short, plain note saying what changed and why.
> - Never save passwords, account numbers or ID numbers, even if I paste them in.
> - When we stop, save a where-we-left-off note in the subject's folder, named with the
>   date.

If your assistant can only read, the rules still help. It will write changes for you to
paste in, following the same rules.

## Keeping it safe

- **Keep every repo private.** If you ever make one public, its whole history becomes
  public, including anything you deleted.
- **Two-factor sign-in stays on.**
- **Only the repos it needs.** Check the connected apps list now and then.
- **The never list still holds.** No passwords, account numbers or ID numbers in any
  note. Deleting one from a note doesn't remove it from the history, so if one slips
  in, change that password right away.

## Bringing in notes from your phone

If you started with [notes on your phone](NOTES-ON-YOUR-PHONE.md), bring them over a
few at a time. In the repo, click **Add file**, then **Upload files**, and pick the
`.md` files from your phone or computer. Or open each note, copy the text, and create
the file on GitHub.

Pick one home for each note, the phone or GitHub, so you never have to wonder which
copy is the latest. Keeping both in step automatically is possible, but it's a job for
[Part 2](GITHUB.md).

## When you want more

That's everything most people need. If you'd like your notes on your computer as
ordinary files that stay in step with GitHub, or want the assistant to work with
scripts and settings as well as notes, [Part 2: the technical setup](GITHUB.md) is the
next step. It uses a few typed commands, and walks through each one.

---

<!-- nav-bottom -->
← Back: [Your notes on your phone](NOTES-ON-YOUR-PHONE.md) · Next: [The technical setup](GITHUB.md) → · [Back to the start](README.md)
