# `<subject>`

`<One line on what this repo holds.>`

Part of a personal reference library. The index and sync script live in the
[library](https://github.com/<your-account>/library) repo.

## Contents

One line per project folder. Keep this list current when a folder is added.

| Folder | What it is |
|--------|------------|
| _(nothing yet)_ | |

The someday list is in `IDEAS.md`. Where-we-left-off notes, so a new session can pick
up where the last one stopped, are in the `handoffs/` folder.

## Layout

Each project gets its own top-level folder with its own `README.md`:

```
<subject>/
├── README.md
├── AGENTS.md
├── CLAUDE.md
└── <project>/
    ├── README.md
    ├── <files>
    └── config.example.*
```

- `README.md`: this index.
- `AGENTS.md`: working rules for this repo, for any AI assistant.
- `CLAUDE.md`: one line, `@AGENTS.md`, so Claude Code reads the same rules.
- `<project>/README.md`: what it does, how to use it, how to test it.
- `<project>/config.example.*`: placeholder config; the real one is git-ignored.

## Getting one folder only

```sh
git clone --filter=blob:none --sparse https://github.com/<your-account>/<subject>.git
cd <subject>
git sparse-checkout set <project>
```
