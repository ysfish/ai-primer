# Templates

<!-- nav-top -->
[← Technical edition start](../README.md) · [The friendly primer](../../README.md)

Starting points for the [technical edition](../README.md). Copy one into your repo,
fill in the parts in angle brackets, and drop `.example` from the name. They end in
`.example.md` so an agent working in this folder doesn't mistake them for real
instructions.

For finished rules files, see [RULES-FILES.md](../RULES-FILES.md). For the starter
permission settings and the hook script, see [GUARDRAILS.md](../GUARDRAILS.md).

| File | What it is | Where it goes |
|------|------------|---------------|
| [AGENTS.example.md](AGENTS.example.md) | A repo rules file, blank | `AGENTS.md` in the repo root (`CLAUDE.md` for Claude Code) |
| [PLAN.example.md](PLAN.example.md) | A plan in small steps, each a pull request with a check | `PLAN.md` on the feature branch |
| [HANDOFF.example.md](HANDOFF.example.md) | A where-we-left-off note | `HANDOFF.md` on the branch, updated at every stop |
| [RUNBOOK.example.md](RUNBOOK.example.md) | A runbook for one service or one job | `runbooks/<service>.md` |
| [EVAL.example.md](EVAL.example.md) | What an eval set covers, and how to run it | `evals/README.md`, next to `cases.jsonl` |
| [ADR.example.md](ADR.example.md) | A decision record: what was decided, and why | `docs/decisions/NNNN-<title>.md` |

Plans and handoff notes are working files. Some teams commit them on the branch and
delete them before merging; others keep them out of git with a line in
`.git/info/exclude`. Either works, as long as the next session can read them.

---

<!-- nav-bottom -->
← Back: [The technical cheat sheet](../CHEATSHEET.md) · [Technical edition start](../README.md)
