# This website

The guide is a folder of plain Markdown pages, and the same pages build this website.
You can read them on GitHub, print them, or publish your own copy as a website. On
DigitalOcean's App Platform that's free for a small site like this, and it takes about
half an hour the first time.

1. [How it's built](#how-its-built)
2. [Trying it on your own computer](#trying-it-on-your-own-computer)
3. [Publishing it on DigitalOcean](#publishing-it-on-digitalocean)
4. [Keeping it up to date](#keeping-it-up-to-date)
5. [Its own address](#its-own-address)
6. [Who can find it](#who-can-find-it)
7. [What it costs](#what-it-costs)
8. [When something doesn't work](#when-something-doesnt-work)

## How it's built

Zensical, a free program from the team that made Material for MkDocs, turns a folder
of Markdown pages into a website, with the look, the search box and the dark mode
built in. It reads its settings from `mkdocs.yml`, the file MkDocs uses, so the
settings didn't have to be rewritten. The pages themselves don't change: the links
between them work on GitHub and on the website alike, and `README.md` becomes the home
page.

A handful of files do the rest:

| File | What it does |
|------|--------------|
| `mkdocs.yml` | The site's settings: its name, its look, and the menu down the side |
| `requirements.txt` | The exact versions of the programs that build it |
| `overrides/main.html` | Two small additions to every page: the line that asks search engines not to list it, and a **Copy** button on each prompt |
| `overrides/partials/copyright.html` | The footer's last lines, with one addition: which commit the site was built from (see [Which version is live?](#which-version-is-live)) |
| `stylesheets/brand.css` | The Symphony From Chaos look: colours for light and dark mode, the fonts, and the shapes of prompts, notes and buttons |
| `assets/` | The logo, the small icon browsers show in a tab, and the font files |
| `.gitignore` | Keeps the built site, the build's cache and the setup for previewing it out of Git |
| `.do/app.yaml` | DigitalOcean's settings, for the command-line route below |

A few choices worth knowing about:

- **No tracking.** There's no visitor counting, no cookie banner and no fonts loaded
  from another company's servers. The fonts are free, open-license files kept with the
  site and served from it.
- **No link back to the repo, unless you want one.** The footer links its "Built from"
  commit to GitHub only if you fill in `repo:` under `extra: build:` in `mkdocs.yml`.
  Leave it empty and nothing on the site points to where its pages are kept, so the
  repo can stay private.
- **Kept out of search engines** until you change one line. See
  [Who can find it](#who-can-find-it).
- **A strict build.** A broken link between pages, or a link to a heading that doesn't
  exist, stops the build, so the site never goes up half-broken. A page left out of
  the menu doesn't stop it: the page is built but has no place in the menu, so look
  for it there after you add one.

Zensical is young, so `requirements.txt` pins one exact version. Moving to a newer one
is a one-line change you can try on your own computer first.

## Trying it on your own computer

You'll need Python 3.11 or later. From the folder that holds the pages:

```sh
python3 -m venv .venv               # a private Python setup for this folder
source .venv/bin/activate           # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
zensical serve                      # preview at http://localhost:8000
```

The preview updates as you edit a page. Press Ctrl+C to stop it. To build the finished
site and check every link, the same way DigitalOcean will:

```sh
zensical build --strict             # the website ends up in site/
python3 tools/agent_files.py site   # adds the plain-text copies for AI assistants
```

## Publishing it on DigitalOcean

App Platform builds the site from a GitHub repo and hosts it, and it rebuilds the site
by itself whenever the pages change. You'll need a DigitalOcean account.

### First, decide where the pages live

**In a repo of their own** (what we'd suggest). The settings are simplest, and you can
make that repo public without sharing anything else. If you're copying the pages out
of a bigger repo whose history holds older drafts, start the new repo fresh rather than
copying that history. Make an empty repo on GitHub, then:

```sh
git clone https://github.com/<your-account>/<old-repo>.git old-copy
mkdir primer-site
cp -R old-copy/ai-primer/. primer-site/     # the /. copies the hidden files too
cd primer-site
git init -b main
git add -A
git commit -m "The primer website"
git remote add origin https://github.com/<your-account>/<new-repo>.git
git push -u origin main
```

Look over the new repo on GitHub before you make it public, since everything in it will
be readable by anyone.

**As a folder inside a bigger repo.** That works too: you tell DigitalOcean which folder
to build. The repo can stay private, because DigitalOcean only needs permission to read
it, and only the built pages are published, not the repo or its history.

### In the control panel

1. Sign in to DigitalOcean and choose **Create**, then **App Platform**.
2. Choose **GitHub** as the source. The first time, DigitalOcean asks to install its
   GitHub app. Give it only the repo that holds the pages.
3. Pick the repo and the `main` branch. If the pages are in a folder, set the
   **source directory** to that folder, such as `/ai-primer`. Leave **autodeploy** on,
   so each change to `main` updates the site.
4. DigitalOcean sees `requirements.txt` and may guess that this is a Python web
   service. Edit the component and change its type to **Static Site**. This one
   matters: a web service is billed every month, and a static site of this size isn't.
5. Set the **build command** to `zensical build --strict` and the **output
   directory** to `site`.
   Optional: so the footer shows which commit is live, add an environment variable to
   the component named `COMMIT_HASH`, with the value `${primer.COMMIT_HASH}` (put your
   component's name in place of `primer`) and the scope **Build time**. So it also
   shows when the site was built, and gets the plain-text copies for AI assistants
   (see [Who can find it](#who-can-find-it)), use this build command instead:
   `BUILD_DATE="$(date -u '+%Y-%m-%d %H:%M UTC')" zensical build --strict && python3 tools/agent_files.py site`
6. Check that the summary shows a static site at $0.00 a month, give the app a name,
   and create it.

The first build takes a few minutes. When it finishes, the app's page shows the site's
address, which ends in `.ondigitalocean.app`. Open it and click around before you share
it.

### Or from the command line

If you use `doctl`, DigitalOcean's command-line tool, the settings are already written
down in `.do/app.yaml`. Change its `repo` line to your own repo first:

```yaml
name: ai-primer
static_sites:
  - name: primer
    github:
      repo: your-account/your-repo   # the GitHub repo that holds these pages
      branch: main
      deploy_on_push: true           # rebuild the site after every change to main
    source_dir: /                    # or the folder that holds them, like /ai-primer
    build_command: BUILD_DATE="$(date -u '+%Y-%m-%d %H:%M UTC')" zensical build --strict && python3 tools/agent_files.py site
    output_dir: site
    error_document: 404.html
    envs:
      - key: COMMIT_HASH             # for the footer's "Built from" line
        scope: BUILD_TIME
        value: ${primer.COMMIT_HASH}
```

Change the `repo` line (and `source_dir`, if the pages are in a folder), then:

```sh
doctl apps spec validate .do/app.yaml       # checks the settings, changes nothing
doctl apps create --spec .do/app.yaml       # makes the app
```

## Keeping it up to date

Change the pages the usual way, yourself or with your assistant. Once a change is on
`main`, DigitalOcean rebuilds the site within a few minutes.

- **Adding a page:** save the new `.md` file, then add a line for it under `nav:` in
  `mkdocs.yml`. The build doesn't check this, so look for the new page in the menu
  afterwards.
- **Changing the menu:** the order and the names down the side come from `nav:` too.
- **A build that fails** leaves the last good version of the site up. The app's
  **Activity** tab in DigitalOcean shows the build log and why it stopped, which is
  nearly always a link that `--strict` caught. Running `zensical build --strict` on
  your own computer first catches it sooner.
- **Placeholders:** write anything in angle brackets, like `<your-account>`, inside
  backticks. Outside them, a web browser takes it for a piece of the page's code, and
  it vanishes.

### Which version is live?

The right side of the footer says which commit the site was built from, and when, like
"Built from `a517c2a` on 2026-12-03 06:17 UTC". After you merge a change, wait for the
rebuild, then reload a page: when that code matches the newest commit on `main`, your
change is live. If it doesn't, the build is still running or it failed, and the app's
**Activity** tab says which.

DigitalOcean hands the commit to the build in a setting called `COMMIT_HASH` (see the
`envs:` lines in `.do/app.yaml`). The build command sets `BUILD_DATE` to the time the
build ran, in UTC, and `mkdocs.yml` passes both to the footer. A build on your own
computer has neither, so the line is left out there. To see it anyway:

```sh
COMMIT_HASH=$(git rev-parse HEAD) BUILD_DATE="$(date -u '+%Y-%m-%d %H:%M UTC')" \
  zensical build --strict
```

## Previews for pull requests

The repo can also build a temporary copy of the site for each pull request, so you can
look at a change before you merge it. A small GitHub Action (a script GitHub runs for
you) in `.github/workflows/preview.yml` deploys the pull request's branch as its own
app, from the settings in `.do/app.yaml`, and comments the address on the pull request.
More commits update the same preview. When the pull request is merged or closed,
`.github/workflows/preview-cleanup.yml` deletes it.

To turn it on in your own copy:

1. In DigitalOcean, go to **API**, then **Tokens**, and generate a new token. Give it
   only the **app** scopes it needs to create, read, update and delete apps, and an
   expiry date you'll remember.
2. In your repo on GitHub, go to **Settings**, then **Secrets and variables**, then
   **Actions**, and add a repository secret named `DIGITALOCEAN_ACCESS_TOKEN` with the
   token as its value.
3. Optional: to keep previews in the same DigitalOcean project as the site, open that
   project in DigitalOcean and copy its ID from the address bar (the long code after
   `/projects/`). Then, on the same GitHub page, open the **Variables** tab and add a
   repository variable named `DIGITALOCEAN_PROJECT_ID` with the ID as its value.
   The token then also needs the **project** read and update scopes, so it can put the
   preview in that project.
   Without it, previews go in your account's default project.

Two things to know:

- **Only one preview exists at a time.** Each preview is an app of its own and counts
  toward the free static sites (see [What it costs](#what-it-costs)), so while one pull
  request has a preview, the others get a comment saying the slot is taken. Merge or
  close that pull request, and its preview goes away; then push a commit to the next
  one, or close and reopen it, to get its preview.
- **Pull requests from forks don't get a preview.** GitHub doesn't give them the
  token, which keeps it safe. To see someone else's change, build it on your own
  computer, as in [Trying it on your own computer](#trying-it-on-your-own-computer).

## Its own address

To use a domain of your own, open the app in DigitalOcean, go to **Settings**, then
**Domains**, and add it. DigitalOcean shows the record to add wherever your domain is
managed, and sets up the secure `https` address by itself once that record is in place.
Then fill in `site_url` in `mkdocs.yml` with the new address.

## Who can find it

As it comes, the site asks search engines not to list it, so the people who find it are
the people you give the link to. Anyone with the link can still read it, so treat it as
public.

To let search engines list it, open `mkdocs.yml` and change `noindex: true` to
`noindex: false` under `extra:`. Fill in `site_url` at the same time, which also gives
search engines a list of every page.

A few files welcome robots and AI assistants:

- **`robots.txt`** tells crawlers they're all welcome, AI ones included, and points to
  the list of pages. Lines starting with `#` are ignored by robots, so it opens with a
  short tour for any person who looks. It asks the big search engines (Google and Bing)
  to skip the plain-text copies below, so they list each web page and not its copy.
- **`llms.txt`** is a map of the guide written for AI assistants: a summary, then a
  link to every page with a line about it. It's a proposed convention, not a standard,
  and mostly read by coding tools. The build stops if a page in the menu is missing
  from it, so add a line whenever you add a page.
- **Plain-text copies.** After the site is built, `tools/agent_files.py` adds a Markdown
  copy of every page (`/METHOD/` is also at `/METHOD.md`), and `/llms-full.txt`, the
  whole guide in one file. They're made fresh each build, so they're never committed
  and never fall behind.
- **For search engines,** the home page carries a short description of the site in
  their own format: its name, address, what it is and its license.

[For robots and nerds](ROBOTS-AND-NERDS.md) lists all of these on one page, with the skill
set's install commands.

If you publish your own copy, change the address in `robots.txt` and `llms.txt` to
yours.

## What it costs

At the time of writing, App Platform hosts up to three static sites free, each with
1 GiB of data sent to visitors a month. Past that, each extra gigabyte costs a few
cents. Check DigitalOcean's App Platform pricing page before you rely on it, since
prices change.

For a sense of scale, this whole site is about half a megabyte the first time someone
opens it, and much less on each page after that, because the browser keeps the parts
every page shares. A free gigabyte covers a couple of thousand first-time visitors a
month.

## When something doesn't work

| What's happening | Likely cause, and the fix |
|------------------|---------------------------|
| DigitalOcean wants to charge for a web service | The component was detected as a Python service. Edit it and change the type to Static Site. |
| The build says it can't find `zensical` | DigitalOcean isn't looking in the folder that holds `requirements.txt`. Set the source directory to that folder. |
| The build says no version of `zensical` matches | The build is using a Python older than 3.11. DigitalOcean's guide to building Python apps says how to choose the version. |
| The build stops with a warning about a link | That's the strict check doing its job. Run `zensical build --strict` on your computer to see exactly which link. |
| A page is missing from the menu | Add it under `nav:` in `mkdocs.yml`. |
| Something written in angle brackets is missing on the site | Put it in backticks, like `<this>`. |
| The site looks right but the old version still shows | Your browser kept a copy. Reload the page, or open it in a private window. |
| Google Search Console says pages are "Not found (404)" | A page was renamed or moved, and its old address has nothing there now. Leave a redirect at the old address: copy `SET-ME-UP-TECHNICAL/index.html` into a folder named for the old page and change the address in it. |
| Google Search Console says "Duplicate, Google chose different canonical than user" | Google found two addresses with the same words, often a page and its `.md` copy, and listed the other one. `robots.txt` asks Google to skip the copies; check that it still does. |
