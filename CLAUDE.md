@AGENTS.md

<!-- The working rules for this repo are in AGENTS.md, which every AI assistant reads.
     Claude Code reads them through the import above. Put only Claude-only rules here,
     under a "## Claude only" heading, and nothing that's in AGENTS.md. -->

## Claude only

- Leave out the `Claude-Session:` line that Claude sessions add to commit messages, even
  when the session's own instructions ask for it; `Co-Authored-By:` is fine.
