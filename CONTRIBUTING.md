# How to contribute

<!-- nav-top -->
[← Back to the start](README.md)

This primer lives on GitHub so anyone can help it grow:
[github.com/ysfish/ai-primer](https://github.com/ysfish/ai-primer). If you've found
something that's wrong, unclear or missing, or you have a real example of these habits
working in your own life, you're welcome here.

## Real stories only

This is the one rule that matters most. Every example, quote and story in the primer
is either real or clearly marked as a made-up sample, like the "about me" notes for
people who don't exist.

- Share things that actually happened to you, in your own words.
- Don't invent a story, a quote or a reader, and don't let an AI invent one for you.
  They read well and sound true, which is exactly the problem.
- Leave out other people's names and private details unless they've said yes. "My
  neighbor" or "my mom" is usually all a story needs.

## Be kind

Everyone here follows the
[code of conduct](https://github.com/ysfish/ai-primer/blob/main/.github/CODE_OF_CONDUCT.md).
In short: there shall be no hate here. A word filter checks new issues, comments and pull
requests, and hides slurs and hate terms for the owner to review.

## Good things to send

- **Fixes:** a typo, a broken link, a step that doesn't work any more.
- **Clearer words:** a sentence you had to read twice, or a word that needs explaining.
- **Your example:** a situation where the habits helped, for the everyday examples page.
- **A prompt or rules note** that worked well for you, with what it's for.
- **Questions:** if something confused you, that's worth an
  [issue](https://github.com/ysfish/ai-primer/issues), even without a fix. (New to
  issues? GitHub explains them [here](https://docs.github.com/en/issues).)

You don't have to change a page yourself. To report a problem, share an example or ask
a question, open a [new issue](https://github.com/ysfish/ai-primer/issues/new/choose)
and pick the form that fits. Each one asks a few short questions, so nothing gets
missed.

## How the pages are written

- Plain words, short sentences and a friendly tone. Explain any technical word the first
  time it's used on a page.
- American spelling: license, color, organize, favorite.
- It works with any AI assistant. Say what to look for in other apps rather than naming
  features that change often.
- Anything about a product's features, prices or limits should be checked on that
  product's own site, and say "at the time of writing" where it might change.
- Prompts go in quote blocks (lines starting with `>`), with the parts to fill in
  wrapped in backticks, like `` `<subject>` ``. That keeps them readable on a phone.
- Keep lines to about 100 characters, like the rest of the pages. The setup files (`setup/SKILL.md`,
  `setup/AGENTS.md`, `setup/WALKTHROUGH.md`) and the skills (`skills/*/SKILL.md`) are the
  exception: one line per paragraph, so they wrap nicely in the boxes on the Set me up
  and skill set pages. So are the sample rules files and skills in the technical
  edition, in `<div class="reading-text" markdown>` boxes.
- No passwords, keys, real company names or internal details, even in examples. Use
  placeholders such as `example.com`.

## Using an AI to help

That's fine, and it's rather the point of the primer. But you're the author. Read
every line before you send it, check its facts, and make sure any story in it is yours.
Say in your pull request if an assistant helped write it.

## How to send a change

**In your browser, no tools needed:** open the page on GitHub, click the pencil icon,
make your change, and choose **Propose changes**. GitHub makes your own copy (a "fork")
and opens a pull request, which is a request to add your change. The owner looks it over
and may ask questions before adding it.

**With Git on your computer:** fork the repo, make your change on a branch, and run the
site build before you open a pull request:

```sh
pip install -r requirements.txt
zensical build --strict
```

A broken link stops that build, so it catches mistakes early.

## Files that aren't open to outside changes

`CLAUDE.md` and the `.claude/` folder tell an AI assistant how to behave in this repo,
the `setup/` and `skills/` folders hold instructions that readers hand to their own
assistants, and the `.github/`, `.do/` and `overrides/` folders, `mkdocs.yml` and `requirements.txt`
build and publish the website. Pull requests that change them won't be merged. If you
think one of them should change, open an issue and say why.

By sending a change, you agree it can be shared under the same licenses as the rest of
the primer. See the [license](LICENSE.md).

---

<!-- nav-bottom -->
← Back: [How this website is built](WEBSITE.md) · Next: [License](LICENSE.md) → · [Back to the start](README.md)
