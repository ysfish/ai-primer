# Set me up, the technical way

<p class="github-only"><strong>Reading this on GitHub?</strong> The boxes on this page
are filled in when the website is built, so here they look empty. The files are in
<a href="https://github.com/ysfish/ai-primer/tree/main/setup">the setup folder</a>.</p>

Most people only need [Let your assistant set you up](SET-ME-UP.md): copy, paste, say
"set me up". This page is for two other ways to run the same walkthrough: building the
skill folder yourself, or opening a coding agent in a folder that holds it.

Both use the walkthrough from [the bottom of that page](SET-ME-UP.md#the-walkthrough).
Copy it from there and save it as `WALKTHROUGH.md`.

## Build the skill yourself

A skill is a folder of instructions an assistant follows when a job comes up. The
[ready-made zip](assets/downloads/skills/set-me-up.zip) is this folder, already zipped.
To build it by hand:

1. Make a folder called `set-me-up`.
2. Save the walkthrough in it as `WALKTHROUGH.md`.
3. Save the text below in it as `SKILL.md`.
4. Zip the folder itself, so `set-me-up/` is at the top of the zip, and upload it where
   your app keeps skills.

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/SKILL.md"
```

</div>

## With a coding agent

Coding agents such as Claude Code, Codex and Cursor read an instructions file in the
folder they open.

1. Make an empty folder.
2. Save the walkthrough in it as `WALKTHROUGH.md`.
3. Save the text below in it as `AGENTS.md`. Claude Code reads `CLAUDE.md` instead, so
   save a second copy under that name.
4. Open the agent in that folder and say "set me up".

<div class="walkthrough-text" markdown>

```markdown
--8<-- "setup/AGENTS.md"
```

</div>

In Claude Code, the whole skill set is also a plugin, set me up included. See
[the skill set](SKILL-SET.md#how-to-use-them) for the two commands.
