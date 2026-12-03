#!/usr/bin/env python3
"""Build the skill set's downloads from the skill files.

Writes one zip per skill, with the skill's folder at the top of the zip (the shape
apps that take skill uploads expect), and one zip with the whole set:

  assets/downloads/skills/<skill>.zip
  assets/downloads/symphonic-method-skills.zip

The set-me-up skill is built from setup/SKILL.md and setup/WALKTHROUGH.md, so there's
only ever one copy of the walkthrough. The zips are the same byte for byte each time
the skill files are the same, so rebuilding without changes changes nothing.

Run it from the top of the repo after changing any skill:

  python3 skills/make_zips.py --dry-run   # show what it would write, write nothing
  python3 skills/make_zips.py             # write the zips
  python3 skills/make_zips.py --check     # exit 1 if any zip is missing or out of date
"""

import argparse
import io
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "downloads"
SET_NAME = "symphonic-method-skills"

# Each skill: its folder name in the zip, and the files that go in it
# (name in the zip, path in the repo).
SKILLS = {
    "set-me-up": [("SKILL.md", "setup/SKILL.md"), ("WALKTHROUGH.md", "setup/WALKTHROUGH.md")],
    "new-subject": [("SKILL.md", "skills/new-subject/SKILL.md")],
    "handoff": [("SKILL.md", "skills/handoff/SKILL.md")],
    "sound-check": [("SKILL.md", "skills/sound-check/SKILL.md")],
    "tidy-notes": [("SKILL.md", "skills/tidy-notes/SKILL.md")],
}

FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # every entry gets the same date, so builds repeat exactly


def build(entries):
    """Return zip bytes for a list of (name in zip, repo path)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        for name, src in entries:
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_STORED  # no compression: the same bytes on any machine
            info.external_attr = 0o644 << 16
            zf.writestr(info, (ROOT / src).read_bytes())
    return buf.getvalue()


def planned():
    """Every zip to write: (output path, bytes)."""
    out, whole = [], []
    for skill, files in SKILLS.items():
        for name, src in files:
            if not (ROOT / src).is_file():
                sys.exit(f"Missing skill file: {src}")
        entries = [(f"{skill}/{name}", src) for name, src in files]
        out.append((OUT / "skills" / f"{skill}.zip", build(entries)))
        whole += [(f"{SET_NAME}/{e[0]}", e[1]) for e in entries]
    out.append((OUT / f"{SET_NAME}.zip", build(whole)))
    return out


def main():
    parser = argparse.ArgumentParser(description="Build the skill set's zip downloads.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="show what would be written, write nothing")
    mode.add_argument("--check", action="store_true", help="exit 1 if any zip is missing or out of date")
    args = parser.parse_args()

    stale = 0
    for path, data in planned():
        rel = path.relative_to(ROOT)
        same = path.is_file() and path.read_bytes() == data
        if args.check:
            if not same:
                print(f"out of date: {rel}")
                stale += 1
        elif same:
            print(f"unchanged:   {rel}")
        elif args.dry_run:
            print(f"would write: {rel} ({len(data):,} bytes)")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            print(f"wrote:       {rel} ({len(data):,} bytes)")

    if args.check:
        if stale:
            print("Run: python3 skills/make_zips.py")
            sys.exit(1)
        print("All zips are up to date.")


if __name__ == "__main__":
    main()
