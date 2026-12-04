# Set me up by hand

<p class="github-only"><strong>Reading this on GitHub?</strong> The boxes on this page
are filled in when the website is built, so here they look empty. The files are in
<a href="https://github.com/ysfish/ai-primer/tree/main/setup">the setup folder</a>.</p>

Two more ways to run the [set-me-up walkthrough](../SET-ME-UP.md): build the skill folder
yourself, or open a coding agent in a folder that holds it. Both start the same way:
copy the walkthrough from [the bottom of that page](../SET-ME-UP.md#the-walkthrough), or
fetch it with [a one-liner](TERMINAL.md), and save it as `WALKTHROUGH.md`.

## Build the skill yourself

A skill is a folder of instructions an assistant follows when a job comes up. The
[ready-made zip](../assets/downloads/skills/set-me-up.zip) is this folder, already zipped.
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

In Claude Code, the plugin above installs set me up along with the rest of the set.
