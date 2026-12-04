# Word filter

A GitHub Action that checks new and edited issues, comments, reviews and pull requests in
this repo for slurs, hate terms and profanity. It's here so that hate never sits on this
repo's pages or in its conversations.

The workflow is `.github/workflows/word-filter.yml`. The script is `word_filter.py`, in this
folder, and needs only Python 3.9 or newer.

## What it does with a match

Every match is sorted into a tier, and the tier decides what happens.

- **block:** slurs, clear-cut hate terms, hate slogans and group names. A comment is hidden
  as abusive; an issue is closed as not planned and locked; both get the
  `word-filter-review` label. A pull request's check fails, so it can't merge, and it's
  labeled and locked.
- **review:** coded hate that also has innocent uses, like some numbers and acronyms.
  Labeled only, and a pull request's check passes.
- **profanity:** swearing that isn't hate. Labeled only, except that a pull request's check
  fails when it's in a page (a Markdown file), since pages are the website.

Some common numbers are only counted when they sit next to another hate term, and then
count as block. On their own they're ignored, so dates and step numbers don't fill the
queue.

Nothing is ever deleted. The `word-filter-review` label is the owner's review queue.

## Report-only first

With the repository variable `FILTER_MODE` unset or set to `report`, the filter changes
nothing. Each run writes what it would have done, as a link and a tier, to its summary
page under the Actions tab. `FILTER_MODE=enforce` switches it on, and setting it back to
`report` switches it off.

## Where the lists come from

No list is stored in this repo, and the filter never prints a matched word or the text it
checked: logs on a public repo are public.

- **[cuss](https://github.com/wooorm/cuss)** by Titus Wormer, version 2.2.0, MIT license.
  Only the entries it rates most surely offensive are used.
- **[List of Dirty, Naughty, Obscene, and Otherwise Bad
  Words](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words)**
  (LDNOOBW), English file, by its contributors, CC BY 4.0. Used unchanged.
- **Private lists**, kept outside this repo: coded hate terms, slurs sorted into tiers, the
  owner's extra words and an allow list of innocent words.

The two public lists are downloaded at run time from the exact commit in `lists.lock.json`
and checked against a SHA-256 fingerprint. A file that doesn't match is refused, not used.
If a public list can't be downloaded or doesn't match, the run goes on with the private
lists and holds everything it checked for the owner's review, so nothing slips through
unread.

## How it avoids false alarms

- Whole words only, ignoring case. A listed word inside a longer word doesn't count.
- Text is normalized first: accents folded, look-alike letters from other alphabets and
  small capitals mapped back, number and symbol swaps for letters undone, HTML entities
  turned into their letters, and invisible characters, HTML comments and tags removed.
- Text is also read with marks inside a word taken out (bold markers, hyphens, emoji),
  with spaced or dotted single letters joined, and with a letter typed three or more times
  squeezed to one. A phrase on a list is also caught written as one word. Numbers are
  never joined, so scores and step numbers stay as they are.
- Hate terms of four letters or more are also caught with -s or -'s after them. Swear
  words aren't, because several of them with an -s are ordinary words.
- The allow list overrides every other list.
- The owner's own posts and bots are skipped.

## Limits

- It reads text only. Images, hand signs, usernames and profile pictures need a person.
  A changed file that GitHub won't show as text (too large, or not text at all) is labeled
  for the owner's review instead of passing unread.
- Ordinary words used to hurt someone aren't on any list. GitHub's own tools cover those:
  hide, lock, block and report.
- GitHub sends watchers the full text of a new issue or comment by email before the filter
  can hide it.
- On a pull request from a fork, reviews and review comments run without write access or
  the private lists, which is how GitHub keeps forks safe. Those are checked against the
  public lists, and the run's summary says what it couldn't do.

## Running it yourself

A dry run reads the repo's existing issues and comments and the page files, and prints
counts by tier with links. It changes nothing.

```sh
python3 .github/word-filter/word_filter.py scan --dry-run --repo ysfish/ai-primer \
    --pages . --private-lists ../symphonyfromchaos/word-filter
```

The tests use made-up words in place of real ones:

```sh
cd .github/word-filter && python3 -m unittest -v
```
