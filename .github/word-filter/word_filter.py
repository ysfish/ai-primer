#!/usr/bin/env python3
"""Word filter for this repo's issues, comments and pull requests.

It checks text against three kinds of list and sorts every match into a tier:

  block      slurs, clear-cut hate terms, hate slogans and group names
  review     coded hate that also has innocent uses, like short numbers and acronyms
  profanity  swearing that isn't hate

A private list can also put an entry in the context tier: a common number that only counts
when it sits next to another hate term, and is then treated as block. On its own it's
ignored, so dates and step numbers don't fill the review queue.

The lists are never stored in this repo and never printed. The two public lists are
downloaded at run time from a fixed version and checked against a SHA-256 fingerprint
(see lists.lock.json). The private lists come from the owner's private repo. Output
only ever names tiers, counts and links, never a matched word or the text checked,
because the logs of a public repo are public.

Two ways to run it:

  In GitHub Actions (the workflow word-filter.yml):
      python3 word_filter.py event
  FILTER_MODE=report (the default) acts on nothing and writes what it would have done to
  the run's summary page. FILTER_MODE=enforce hides, labels, closes and locks.

  On your own computer, changing nothing:
      python3 word_filter.py scan --dry-run --repo OWNER/NAME --pages . \
          --private-lists PATH/TO/symphonyfromchaos/word-filter
  It reads the repo's existing issues and comments and the page files on disk, and prints
  counts by tier with links. Set GITHUB_TOKEN for a higher API rate limit (optional on a
  public repo).

Python 3.9 or newer, standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK_FILE = HERE / "lists.lock.json"
LABEL = "word-filter-review"
LABEL_COLOR = "b60205"
LABEL_TEXT = "Caught by the word filter, waiting for the owner's review"
TIERS = ("block", "review", "profanity")
RANKS = ("block", "review", "context", "profanity")  # strongest first
ESCALATE_WINDOW = 5  # tokens either side for a review hit to count as "next to" another
API = "https://api.github.com"


# ---------------------------------------------------------------------------------------
# Normalizing text
# ---------------------------------------------------------------------------------------

# Characters that print as nothing, used to split a word so a filter misses it.
INVISIBLE = dict.fromkeys(
    map(ord, "­͏؜ᅟᅠ឴឵᠎​‌‍"
             "‎‏‪‫‬‭‮⁠⁡⁢⁣"
             "⁤⁦⁧⁨⁩ㅤ﻿ﾠ"),
    None,
)

# Letters from other alphabets that look like Latin ones.
LOOKALIKES = str.maketrans({
    # Cyrillic
    "а": "a", "в": "b", "е": "e", "ё": "e", "з": "3", "і": "i", "ї": "i", "ј": "j",
    "к": "k", "м": "m", "н": "h", "о": "o", "п": "n", "р": "p", "с": "c", "т": "t",
    "у": "y", "х": "x", "ѕ": "s", "ԁ": "d", "ԛ": "q", "ԝ": "w", "ь": "b", "г": "r",
    # Greek
    "α": "a", "β": "b", "γ": "y", "ε": "e", "η": "n", "ι": "i", "κ": "k", "μ": "u",
    "ν": "v", "ο": "o", "ρ": "p", "τ": "t", "υ": "u", "χ": "x", "ω": "w", "ς": "s",
    # Other look-alikes
    "ı": "i", "ł": "l", "ø": "o", "đ": "d", "ß": "ss", "æ": "ae", "œ": "oe",
})

# Symbols swapped in for letters. Applied only in the second ("swapped") reading.
SYMBOL_SWAPS = str.maketrans({"@": "a", "$": "s", "!": "i", "|": "l", "€": "e", "£": "l"})
# Digits swapped in for letters. Applied only inside tokens that also hold a letter,
# so a bare number stays a number.
DIGIT_SWAPS = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t"})

TOKEN = re.compile(r"[a-z0-9]+")


def _base(text: str) -> str:
    """Fold width, case, accents and look-alikes; drop invisible characters."""
    text = unicodedata.normalize("NFKC", text).translate(INVISIBLE).casefold()
    text = text.translate(LOOKALIKES)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    # An apostrophe inside a word joins it ("don't" reads as "dont").
    return re.sub(r"(?<=\w)['’](?=\w)", "", text)


def readings(text: str) -> list[list[str]]:
    """Return two token lists for the text: as written, and with swaps undone."""
    base = _base(text)
    plain = TOKEN.findall(base)
    swapped = []
    for tok in TOKEN.findall(base.translate(SYMBOL_SWAPS)):
        if not tok.isdigit() and any(ch.isdigit() for ch in tok):
            tok = tok.translate(DIGIT_SWAPS)
        swapped.append(tok)
    return [plain, swapped]


def entry_tokens(term: str) -> tuple[str, ...]:
    """Tokens for a list entry, normalized the same way as text, without swaps."""
    return tuple(TOKEN.findall(_base(term)))


# ---------------------------------------------------------------------------------------
# Lists
# ---------------------------------------------------------------------------------------

class ListError(Exception):
    """A list couldn't be loaded or failed its fingerprint check."""


@dataclass
class Lists:
    # token tuple -> tier; the strongest tier wins when lists overlap
    terms: dict[tuple[str, ...], str] = field(default_factory=dict)
    allow: set[tuple[str, ...]] = field(default_factory=set)
    sources: dict[str, int] = field(default_factory=dict)  # list name -> entries used
    warnings: list[str] = field(default_factory=list)

    def add(self, term: str, tier: str) -> bool:
        toks = entry_tokens(term)
        if not toks or tier not in RANKS:
            return False
        old = self.terms.get(toks)
        if old is None or RANKS.index(tier) < RANKS.index(old):
            self.terms[toks] = tier
        return True


def parse_cuss(text: str, min_rating: int) -> list[str]:
    """Read the cuss module (a JavaScript object of word: rating) without running it."""
    found = re.findall(
        r"^\s*(?:'([^']*)'|\"([^\"]*)\"|([A-Za-z_$][\w$]*))\s*:\s*([0-9])\s*,?\s*$",
        text,
        re.M,
    )
    return [a or b or c for a, b, c, rating in found if int(rating) >= min_rating]


def parse_lines(text: str) -> list[str]:
    return [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]


def fetch(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "word-filter"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def load_public(lists: Lists, lock_path: Path = LOCK_FILE, fetcher=fetch) -> None:
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    for item in lock["lists"]:
        name = item["name"]
        try:
            data = fetcher(item["url"])
        except (urllib.error.URLError, OSError) as err:
            raise ListError(f"couldn't download the {name} list ({type(err).__name__})")
        digest = hashlib.sha256(data).hexdigest()
        if digest != item["sha256"]:
            raise ListError(
                f"the {name} list doesn't match its fingerprint, so it wasn't used "
                f"(expected {item['sha256'][:12]}…, got {digest[:12]}…)"
            )
        text = data.decode("utf-8")
        if item["format"] == "cuss-js":
            words = parse_cuss(text, int(item.get("min_rating", 2)))
        else:
            words = parse_lines(text)
        lists.sources[name] = sum(lists.add(w, item["tier"]) for w in words)


def load_private(lists: Lists, folder: Path | None) -> None:
    """Load tier<TAB>term files and the allow list from the owner's private repo."""
    if folder is None or not folder.is_dir():
        lists.warnings.append(
            "The private lists weren't available, so only the public lists were used."
        )
        return
    for path in sorted(folder.glob("*.txt")):
        if path.name == "allow.txt":
            for line in parse_lines(path.read_text(encoding="utf-8")):
                toks = entry_tokens(line)
                if toks:
                    lists.allow.add(toks)
            lists.sources[path.name] = len(lists.allow)
            continue
        used = 0
        for n, line in enumerate(parse_lines(path.read_text(encoding="utf-8")), 1):
            tier, sep, term = line.partition("\t")
            if not sep or tier.strip() not in RANKS:
                lists.warnings.append(f"{path.name}: entry {n} has no valid tier, skipped.")
                continue
            used += lists.add(term, tier.strip())
        lists.sources[path.name] = used


# ---------------------------------------------------------------------------------------
# Matching
# ---------------------------------------------------------------------------------------

@dataclass
class Result:
    counts: dict[str, int] = field(default_factory=lambda: dict.fromkeys(TIERS, 0))
    escalated: int = 0  # review or context hits counted as block, for what sat next to them

    @property
    def tier(self) -> str | None:
        for t in TIERS:
            if self.counts[t]:
                return t
        return None

    def merge(self, other: Result) -> None:
        for t in TIERS:
            self.counts[t] += other.counts[t]
        self.escalated += other.escalated


class Matcher:
    def __init__(self, lists: Lists):
        self.lists = lists
        self.by_first: dict[str, list[tuple[str, ...]]] = {}
        for toks in lists.terms:
            if toks in lists.allow:
                continue
            self.by_first.setdefault(toks[0], []).append(toks)
        self.allow_first: dict[str, list[tuple[str, ...]]] = {}
        for toks in lists.allow:
            self.allow_first.setdefault(toks[0], []).append(toks)

    @staticmethod
    def _find(tokens: list[str], index: dict[str, list[tuple[str, ...]]]):
        for i, tok in enumerate(tokens):
            for entry in index.get(tok, ()):
                if tuple(tokens[i:i + len(entry)]) == entry:
                    yield i, entry

    def check(self, text: str) -> Result:
        """Count matches by tier. Each distinct entry counts once per text."""
        found: dict[tuple[str, ...], str] = {}
        for tokens in readings(text or ""):
            covered: set[int] = set()
            for i, entry in self._find(tokens, self.allow_first):
                covered.update(range(i, i + len(entry)))
            hits = []
            for i, entry in self._find(tokens, self.by_first):
                span = range(i, i + len(entry))
                if all(j in covered for j in span):
                    continue
                hits.append((i, entry, self.lists.terms[entry]))
            for i, entry, tier in hits:
                if tier in ("review", "context") and any(
                    other != entry and o_tier in ("block", "review", "context")
                    and abs(j - i) <= ESCALATE_WINDOW
                    for j, other, o_tier in hits
                ):
                    tier = "escalated"
                if tier == "context":
                    continue  # a common number on its own: ignored
                old = found.get(entry)
                if old is None or (old == "review" and tier == "escalated"):
                    found[entry] = tier
                elif old == "review" or old == "escalated":
                    continue
                else:
                    found[entry] = tier
        result = Result()
        for tier in found.values():
            if tier == "escalated":
                result.counts["block"] += 1
                result.escalated += 1
            else:
                result.counts[tier] += 1
        return result


# ---------------------------------------------------------------------------------------
# GitHub API
# ---------------------------------------------------------------------------------------

class GitHub:
    def __init__(self, repo: str, token: str | None, act: bool):
        self.repo = repo
        self.token = token
        self.act = act  # False: reads only, every write is refused

    def _call(self, method: str, url: str, body=None):
        if method != "GET" and not self.act:
            raise RuntimeError("a write was attempted in report-only mode")
        if not url.startswith("http"):
            url = f"{API}{url}"
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "word-filter",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
        return json.loads(raw) if raw else None

    def get(self, path: str):
        return self._call("GET", path)

    def pages(self, path: str):
        sep = "&" if "?" in path else "?"
        page = 1
        while True:
            batch = self.get(f"{path}{sep}per_page=100&page={page}")
            if not batch:
                return
            yield from batch
            if len(batch) < 100:
                return
            page += 1

    def ensure_label(self) -> None:
        try:
            self.get(f"/repos/{self.repo}/labels/{LABEL}")
        except urllib.error.HTTPError as err:
            if err.code != 404:
                raise
            self._call("POST", f"/repos/{self.repo}/labels",
                       {"name": LABEL, "color": LABEL_COLOR, "description": LABEL_TEXT})

    def add_label(self, number: int) -> None:
        if not self.act:
            raise RuntimeError("a write was attempted in report-only mode")
        self.ensure_label()
        self._call("POST", f"/repos/{self.repo}/issues/{number}/labels", {"labels": [LABEL]})

    def lock(self, number: int) -> None:
        self._call("PUT", f"/repos/{self.repo}/issues/{number}/lock", {})

    def close_not_planned(self, number: int) -> None:
        self._call("PATCH", f"/repos/{self.repo}/issues/{number}",
                   {"state": "closed", "state_reason": "not_planned"})

    def hide(self, node_id: str) -> None:
        query = ("mutation($id: ID!) { minimizeComment(input: {subjectId: $id, "
                 "classifier: ABUSE}) { minimizedComment { isMinimized } } }")
        out = self._call("POST", f"{API}/graphql",
                         {"query": query, "variables": {"id": node_id}})
        if out and out.get("errors"):
            raise RuntimeError("GitHub refused to hide it")


# ---------------------------------------------------------------------------------------
# Deciding what to do with an event
# ---------------------------------------------------------------------------------------

@dataclass
class Finding:
    what: str  # e.g. "Comment", "Issue title or body", "Pull request"
    link: str
    result: Result
    actions: list[str] = field(default_factory=list)
    fails_check: bool = False


def is_trusted(user: dict | None, owner: str) -> bool:
    if not user:
        return False
    return user.get("type") == "Bot" or user.get("login", "").lower() == owner.lower()


def plan_issue_like(kind: str, number: int, node_id: str | None, result: Result) -> list[str]:
    """Actions for an issue, a comment or a review, by tier."""
    tier = result.tier
    if tier == "block":
        if kind == "comment" and node_id:
            return ["hide", "label"]
        if kind == "issue":
            return ["close", "lock", "label"]
        return ["label", "lock"]  # a pull request's own title or body
    if tier in ("review", "profanity"):
        return ["label"]
    return []


def added_lines(patch: str | None) -> str:
    if not patch:
        return ""
    return "\n".join(
        ln[1:] for ln in patch.splitlines() if ln.startswith("+") and not ln.startswith("+++")
    )


def is_page(path: str) -> bool:
    """Pages are the website: Markdown files outside the dot folders."""
    return path.endswith(".md") and not any(p.startswith(".") for p in path.split("/"))


def check_pull_request(gh: GitHub, matcher: Matcher, pr: dict) -> Finding:
    number = pr["number"]
    total = Result()
    total.merge(matcher.check(f"{pr.get('title') or ''}\n{pr.get('body') or ''}"))
    for commit in gh.pages(f"/repos/{gh.repo}/pulls/{number}/commits"):
        total.merge(matcher.check(commit.get("commit", {}).get("message", "")))
    page_profanity = 0
    unchecked = 0
    for f in gh.pages(f"/repos/{gh.repo}/pulls/{number}/files"):
        if f.get("status") != "removed" and "patch" not in f:
            unchecked += 1
        res = matcher.check(added_lines(f.get("patch")))
        if is_page(f.get("filename", "")):
            page_profanity += res.counts["profanity"]
        total.merge(res)
    finding = Finding("Pull request", pr.get("html_url", ""), total)
    if total.counts["block"]:
        finding.actions = ["label", "lock"]
        finding.fails_check = True
    elif page_profanity:
        finding.actions = ["label"]
        finding.fails_check = True
    elif total.tier:
        finding.actions = ["label"]
    if unchecked:
        finding.what += f" ({unchecked} changed file(s) too large or binary to check)"
    return finding


def handle_event(name: str, event: dict, gh: GitHub, matcher: Matcher) -> list[Finding]:
    owner = event["repository"]["owner"]["login"]
    sender = event.get("sender")
    findings: list[Finding] = []

    def skip(author):
        return is_trusted(author, owner) and is_trusted(sender, owner)

    if name == "issues":
        issue = event["issue"]
        if skip(issue.get("user")):
            return []
        res = matcher.check(f"{issue.get('title') or ''}\n{issue.get('body') or ''}")
        f = Finding("Issue title or body", issue["html_url"], res)
        f.actions = plan_issue_like("issue", issue["number"], None, res)
        findings.append(f)
    elif name in ("issue_comment", "pull_request_review_comment"):
        comment = event["comment"]
        number = (event.get("issue") or event.get("pull_request"))["number"]
        if skip(comment.get("user")):
            return []
        res = matcher.check(comment.get("body") or "")
        f = Finding("Comment", comment["html_url"], res)
        f.actions = plan_issue_like("comment", number, comment.get("node_id"), res)
        f.number, f.node_id = number, comment.get("node_id")
        findings.append(f)
    elif name == "pull_request_review":
        review = event["review"]
        if skip(review.get("user")):
            return []
        res = matcher.check(review.get("body") or "")
        f = Finding("Review", review.get("html_url", ""), res)
        f.actions = plan_issue_like("comment", 0, review.get("node_id"), res)
        f.number, f.node_id = event["pull_request"]["number"], review.get("node_id")
        findings.append(f)
    elif name in ("pull_request_target", "pull_request"):
        pr = event["pull_request"]
        if skip(pr.get("user")):
            return []
        f = check_pull_request(gh, matcher, pr)
        f.number = pr["number"]
        findings.append(f)
    for f in findings:
        if not hasattr(f, "number"):
            f.number = event.get("issue", {}).get("number")
        if not hasattr(f, "node_id"):
            f.node_id = None
    return findings


def carry_out(gh: GitHub, f: Finding) -> list[str]:
    """Do a finding's actions. Returns what happened, one line each."""
    done = []
    for action in f.actions:
        try:
            if action == "hide":
                gh.hide(f.node_id)
                done.append("hidden as abusive")
            elif action == "label":
                gh.add_label(f.number)
                done.append(f"labeled {LABEL}")
            elif action == "lock":
                gh.lock(f.number)
                done.append("conversation locked")
            elif action == "close":
                gh.close_not_planned(f.number)
                done.append("closed as not planned")
        except Exception as err:  # keep going, and say what failed
            done.append(f"couldn't {action} ({type(err).__name__})")
            if action == "hide" and "lock" not in f.actions:
                try:
                    gh.lock(f.number)
                    done.append("conversation locked instead")
                except Exception:
                    pass
    return done


WOULD = {
    "hide": "hide it as abusive",
    "label": f"label it {LABEL}",
    "lock": "lock the conversation",
    "close": "close it as not planned",
}


def tier_line(result: Result) -> str:
    parts = [f"{t}: {result.counts[t]}" for t in TIERS if result.counts[t]]
    if result.escalated:
        parts.append(f"({result.escalated} of them counted as block for what sat nearby)")
    return ", ".join(parts) or "nothing"


def summarize(mode: str, lists: Lists, findings: list[Finding], outcomes) -> str:
    lines = [f"## Word filter ({mode})", ""]
    lines.append("Lists used: " + ", ".join(f"{k} ({v})" for k, v in lists.sources.items()))
    for w in lists.warnings:
        lines.append(f"- ⚠️ {w}")
    lines.append("")
    hits = [f for f in findings if f.result.tier]
    if not hits:
        lines.append("Nothing caught.")
    for f, outcome in zip(findings, outcomes):
        if not f.result.tier:
            continue
        lines.append(f"- {f.what}: {f.link}")
        lines.append(f"  - Matches by tier: {tier_line(f.result)}")
        if mode == "enforce":
            lines.append(f"  - Done: {', '.join(outcome) or 'nothing'}")
        else:
            would = ", ".join(WOULD[a] for a in f.actions) or "nothing"
            lines.append(f"  - Would: {would}")
        if f.fails_check:
            lines.append("  - The check " + ("fails" if mode == "enforce" else "would fail"))
    return "\n".join(lines) + "\n"


def run_event(args) -> int:
    mode = os.environ.get("FILTER_MODE", "report").strip().lower()
    if mode not in ("report", "enforce") or args.dry_run:
        mode = "report"
    name = os.environ["GITHUB_EVENT_NAME"]
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    repo = os.environ["GITHUB_REPOSITORY"]
    lists = Lists()
    try:
        load_public(lists)
    except ListError as err:
        print(f"::error::{err}")
        return 2
    load_private(lists, Path(args.private_lists) if args.private_lists else None)
    matcher = Matcher(lists)
    gh = GitHub(repo, os.environ.get("GITHUB_TOKEN"), act=(mode == "enforce"))
    findings = handle_event(name, event, gh, matcher)
    outcomes = [carry_out(gh, f) if mode == "enforce" else [] for f in findings]
    text = summarize(mode, lists, findings, outcomes)
    print(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(text)
    if mode == "enforce" and any(f.fails_check for f in findings):
        print("::error::The word filter caught something in this pull request.")
        return 1
    return 0


# ---------------------------------------------------------------------------------------
# Local scan (--dry-run): existing issues, comments and pages
# ---------------------------------------------------------------------------------------

def run_scan(args) -> int:
    if not args.dry_run:
        print("scan only runs as a dry run: add --dry-run. It never changes anything.")
        return 2
    lists = Lists()
    try:
        load_public(lists)
    except ListError as err:
        print(f"Error: {err}")
        return 2
    load_private(lists, Path(args.private_lists) if args.private_lists else None)
    matcher = Matcher(lists)
    print("DRY RUN: reading only. Nothing is changed. Matched words are never shown.")
    print("Lists used: " + ", ".join(f"{k} ({v})" for k, v in lists.sources.items()))
    for w in lists.warnings:
        print(f"Warning: {w}")
    totals = Result()
    caught = 0

    def report(where: str, res: Result) -> None:
        nonlocal caught
        totals.merge(res)
        if res.tier:
            caught += 1
            print(f"  [{res.tier}] {where}  ({tier_line(res)})")

    if args.repo:
        gh = GitHub(args.repo, os.environ.get("GITHUB_TOKEN"), act=False)
        print(f"\nIssues, pull requests and comments in {args.repo}:")
        for item in gh.pages(f"/repos/{args.repo}/issues?state=all"):
            report(item["html_url"], matcher.check(f"{item['title']}\n{item.get('body') or ''}"))
        for c in gh.pages(f"/repos/{args.repo}/issues/comments"):
            report(c["html_url"], matcher.check(c.get("body") or ""))
        for c in gh.pages(f"/repos/{args.repo}/pulls/comments"):
            report(c["html_url"], matcher.check(c.get("body") or ""))
    if args.pages:
        root = Path(args.pages)
        print(f"\nPage files under {root}:")
        for path in sorted(root.rglob("*.md")):
            rel = path.relative_to(root).as_posix()
            if not is_page(rel) or rel.startswith(("site/", ".venv/")):
                continue
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                report(f"{rel}:{n}", matcher.check(line))
    print(f"\n{caught} place(s) caught. Matches by tier: {tier_line(totals)}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    ev = sub.add_parser("event", help="check the GitHub Actions event that started this run")
    sc = sub.add_parser("scan", help="read existing issues, comments and pages (dry run only)")
    for p in (ev, sc):
        p.add_argument("--dry-run", action="store_true", help="change nothing")
        p.add_argument("--private-lists", help="folder with the private tier lists")
    sc.add_argument("--repo", help="OWNER/NAME of the repo whose issues to read")
    sc.add_argument("--pages", help="folder holding the page files")
    args = parser.parse_args(argv)
    return run_event(args) if args.command == "event" else run_scan(args)


if __name__ == "__main__":
    sys.exit(main())
