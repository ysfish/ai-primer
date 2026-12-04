"""Tests for word_filter.py. Run with: python3 -m unittest -v (in this folder).

The tests use made-up words (zorbel, quaxit, ...) in place of real ones, so nothing here
needs reading the real lists.
"""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import word_filter as wf


def make_lists():
    lists = wf.Lists()
    lists.add("zorbel", "block")
    lists.add("grim quaxit march", "block")
    lists.add("77", "review")
    lists.add("blorp", "review")
    lists.add("42", "context")
    lists.add("flimflam", "profanity")
    lists.add("snerk", "profanity")
    lists.allow.add(wf.entry_tokens("snerk tide"))
    return lists


class MatchingTests(unittest.TestCase):
    def setUp(self):
        self.m = wf.Matcher(make_lists())

    def tier(self, text):
        return self.m.check(text).tier

    def test_clean_text(self):
        self.assertIsNone(self.tier("A friendly note about line widths."))

    def test_whole_words_only(self):
        self.assertEqual(self.tier("you zorbel"), "block")
        self.assertIsNone(self.tier("zorbeling and unzorbel"))

    def test_case_and_accents(self):
        self.assertEqual(self.tier("ZÖRBÉL!"), "block")

    def test_invisible_characters(self):
        self.assertEqual(self.tier("zor​bel"), "block")

    def test_lookalike_letters(self):
        self.assertEqual(self.tier("zоrbеl"), "block")  # Cyrillic o and e

    def test_number_and_symbol_swaps(self):
        self.assertEqual(self.tier("z0rb3l"), "block")
        self.assertEqual(self.tier("flimfl@m"), "profanity")

    def test_phrases(self):
        self.assertEqual(self.tier("the GRIM, quaxit -- march"), "block")
        self.assertIsNone(self.tier("grim quaxit"))

    def test_numbers_stand_alone(self):
        self.assertEqual(self.tier("page 77 of the guide"), "review")
        self.assertIsNone(self.tier("1770 and 777 and v77"))

    def test_review_next_to_hate_counts_as_block(self):
        res = self.m.check("77 zorbel")
        self.assertEqual(res.tier, "block")
        self.assertEqual(res.escalated, 1)

    def test_two_review_terms_next_to_each_other(self):
        self.assertEqual(self.tier("blorp 77"), "block")

    def test_context_number_alone_is_ignored(self):
        self.assertIsNone(self.tier("step 42 of the guide"))

    def test_context_number_next_to_hate_counts_as_block(self):
        res = self.m.check("42 blorp")
        self.assertEqual(res.counts["block"], 2)
        self.assertEqual(res.escalated, 2)

    def test_review_far_from_hate_stays_review(self):
        far = "77 " + "word " * 10 + "blorp"
        res = self.m.check(far)
        self.assertEqual(res.counts["review"], 2)
        self.assertEqual(res.counts["block"], 0)

    def test_allow_list(self):
        self.assertIsNone(self.tier("the snerk tide came in"))
        self.assertEqual(self.tier("snerk"), "profanity")

    def test_allowed_entry_is_never_matched(self):
        lists = make_lists()
        lists.allow.add(wf.entry_tokens("zorbel"))
        self.assertIsNone(wf.Matcher(lists).check("zorbel").tier)

    def test_strongest_tier_wins(self):
        lists = wf.Lists()
        lists.add("blorp", "profanity")
        lists.add("blorp", "block")
        lists.add("blorp", "review")
        self.assertEqual(lists.terms[("blorp",)], "block")


class EvasionTests(unittest.TestCase):
    """Ways of writing a word that still show it on screen."""

    def setUp(self):
        self.m = wf.Matcher(make_lists())

    def tier(self, text):
        return self.m.check(text).tier

    def test_markup_inside_a_word(self):
        self.assertEqual(self.tier("zor**bel**"), "block")
        self.assertEqual(self.tier("zor<!-- -->bel"), "block")
        self.assertEqual(self.tier("zor<b></b>bel"), "block")
        self.assertEqual(self.tier("&#122;orbel"), "block")

    def test_marks_and_gaps_between_letters(self):
        self.assertEqual(self.tier("zor-bel"), "block")
        self.assertEqual(self.tier("zor_bel"), "block")
        self.assertEqual(self.tier("zor🙂bel"), "block")
        self.assertEqual(self.tier("z o r b e l"), "block")
        self.assertEqual(self.tier("z.o.r.b.e.l"), "block")

    def test_stretched_letters(self):
        self.assertEqual(self.tier("zorrrbelll"), "block")
        self.assertEqual(self.tier("fliiimflam"), "profanity")

    def test_small_capitals_and_8_for_b(self):
        self.assertEqual(self.tier("ᴢᴏʀʙᴇʟ"), "block")
        self.assertEqual(self.tier("zor8el"), "block")

    def test_plurals_of_hate_terms(self):
        self.assertEqual(self.tier("zorbels"), "block")
        self.assertEqual(self.tier("a zorbel's take"), "block")
        self.assertEqual(self.tier("grim quaxit marchs"), "block")

    def test_swear_words_take_no_plural(self):
        self.assertIsNone(self.tier("flimflams"))

    def test_short_words_take_no_plural(self):
        lists = make_lists()
        lists.add("zub", "block")
        self.assertIsNone(wf.Matcher(lists).check("zubs").tier)

    def test_phrase_written_as_one_word(self):
        self.assertEqual(self.tier("grimquaxitmarch"), "block")

    def test_ordinary_text_stays_clean(self):
        for text in (
            "Steps 1 2 3 and a b c.",
            "Score was 8-8, then 14-12.",
            "Visit www.example.com or read the README_FILE.",
            "Use `my_var` and <b>bold</b> text, then a <br> break.",
            "Wait... what?? Sooo good!!!",
        ):
            with self.subTest(text=text):
                self.assertIsNone(self.tier(text))

    def test_numbers_are_not_joined(self):
        lists = make_lists()
        lists.add("123", "review")
        self.assertIsNone(wf.Matcher(lists).check("1 2 3").tier)
        self.assertIsNone(wf.Matcher(lists).check("1-2-3").tier)

    def test_allow_list_covers_new_readings(self):
        self.assertIsNone(self.tier("snerk-tide"))
        self.assertIsNone(self.tier("snerktide"))


class ListLoadingTests(unittest.TestCase):
    def test_cuss_parser(self):
        js = "export const cuss = {\n  alpha: 2,\n  'beta gamma': 1,\n  \"delta\": 2\n}\n"
        self.assertEqual(wf.parse_cuss(js, 2), ["alpha", "delta"])

    def write_lock(self, folder, data, digest=None):
        lock = {"lists": [{
            "name": "test", "url": "https://example.com/list", "format": "lines",
            "tier": "profanity",
            "sha256": digest or hashlib.sha256(data).hexdigest(),
        }]}
        path = Path(folder) / "lock.json"
        path.write_text(json.dumps(lock))
        return path

    def test_fingerprint_match(self):
        data = b"flimflam\nsnerk\n"
        with tempfile.TemporaryDirectory() as d:
            lists = wf.Lists()
            wf.load_public(lists, self.write_lock(d, data), fetcher=lambda url: data)
            self.assertEqual(lists.sources["test"], 2)

    def test_fingerprint_mismatch_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            lock = self.write_lock(d, b"flimflam\n", digest="0" * 64)
            with self.assertRaises(wf.ListError) as err:
                wf.load_public(wf.Lists(), lock, fetcher=lambda url: b"changed\n")
            self.assertNotIn("changed", str(err.exception))

    def test_private_lists(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "coded.txt").write_text("# note\nblock\tzorbel\nreview\t77\nbad line\n")
            Path(d, "allow.txt").write_text("# note\nsnerk tide\n")
            lists = wf.Lists()
            wf.load_private(lists, Path(d))
            self.assertEqual(lists.terms[("zorbel",)], "block")
            self.assertEqual(lists.terms[("77",)], "review")
            self.assertIn(("snerk", "tide"), lists.allow)
            self.assertEqual(len(lists.warnings), 1)
            self.assertNotIn("bad line", lists.warnings[0])

    def test_missing_private_lists_warns(self):
        lists = wf.Lists()
        wf.load_private(lists, None)
        self.assertTrue(lists.warnings)


class FakeGitHub:
    def __init__(self, commits=(), files=()):
        self.repo = "owner/repo"
        self._commits, self._files = list(commits), list(files)

    def pages(self, path):
        return iter(self._commits if path.endswith("/commits") else self._files)


def event(**extra):
    base = {"repository": {"owner": {"login": "Owner"}}, "sender": {"login": "someone"}}
    base.update(extra)
    return base


class EventTests(unittest.TestCase):
    def setUp(self):
        self.m = wf.Matcher(make_lists())

    def test_comment_block_is_hidden_and_labeled(self):
        ev = event(issue={"number": 3}, comment={
            "body": "zorbel", "html_url": "u", "node_id": "N1", "user": {"login": "x"}})
        (f,) = wf.handle_event("issue_comment", ev, FakeGitHub(), self.m)
        self.assertEqual(f.actions, ["hide", "label"])
        self.assertEqual((f.number, f.node_id), (3, "N1"))

    def test_issue_block_is_closed_and_locked(self):
        ev = event(issue={"number": 4, "title": "hi", "body": "zorbel", "html_url": "u",
                          "user": {"login": "x"}})
        (f,) = wf.handle_event("issues", ev, FakeGitHub(), self.m)
        self.assertEqual(f.actions, ["close", "lock", "label"])

    def test_profanity_in_comment_is_label_only(self):
        ev = event(issue={"number": 3}, comment={
            "body": "flimflam", "html_url": "u", "node_id": "N", "user": {"login": "x"}})
        (f,) = wf.handle_event("issue_comment", ev, FakeGitHub(), self.m)
        self.assertEqual(f.actions, ["label"])

    def test_owner_is_skipped(self):
        ev = event(sender={"login": "owner"}, issue={"number": 3}, comment={
            "body": "zorbel", "html_url": "u", "node_id": "N", "user": {"login": "OWNER"}})
        self.assertEqual(wf.handle_event("issue_comment", ev, FakeGitHub(), self.m), [])

    def test_pr_profanity_in_a_page_fails_the_check(self):
        gh = FakeGitHub(files=[{"filename": "FAQ.md", "status": "modified",
                                "patch": "@@ -1 +1 @@\n-old\n+new flimflam"}])
        ev = event(pull_request={"number": 9, "title": "t", "body": "", "html_url": "u",
                                 "user": {"login": "x"}})
        (f,) = wf.handle_event("pull_request_target", ev, gh, self.m)
        self.assertTrue(f.fails_check)
        self.assertEqual(f.actions, ["label"])

    def test_pr_profanity_outside_pages_passes(self):
        gh = FakeGitHub(files=[{"filename": "assets/x.js", "status": "modified",
                                "patch": "+flimflam"}])
        ev = event(pull_request={"number": 9, "title": "t", "body": "", "html_url": "u",
                                 "user": {"login": "x"}})
        (f,) = wf.handle_event("pull_request_target", ev, gh, self.m)
        self.assertFalse(f.fails_check)

    def test_pr_removed_lines_are_not_checked(self):
        gh = FakeGitHub(files=[{"filename": "FAQ.md", "status": "modified",
                                "patch": "-zorbel\n+clean"}])
        ev = event(pull_request={"number": 9, "title": "t", "body": "", "html_url": "u",
                                 "user": {"login": "x"}})
        (f,) = wf.handle_event("pull_request_target", ev, gh, self.m)
        self.assertIsNone(f.result.tier)

    def test_pr_commit_message_block_fails(self):
        gh = FakeGitHub(commits=[{"commit": {"message": "add zorbel"}}])
        ev = event(pull_request={"number": 9, "title": "t", "body": "", "html_url": "u",
                                 "user": {"login": "x"}})
        (f,) = wf.handle_event("pull_request_target", ev, gh, self.m)
        self.assertTrue(f.fails_check)
        self.assertEqual(f.actions, ["label", "lock"])

    def test_report_mode_refuses_writes(self):
        gh = wf.GitHub("owner/repo", None, act=False)
        with self.assertRaises(RuntimeError):
            gh.add_label(1)

    def test_summary_never_holds_the_text(self):
        ev = event(issue={"number": 3}, comment={
            "body": "zorbel", "html_url": "https://x/1", "node_id": "N",
            "user": {"login": "x"}})
        findings = wf.handle_event("issue_comment", ev, FakeGitHub(), self.m)
        text = wf.summarize("report", make_lists(), findings, [[]])
        self.assertIn("block: 1", text)
        self.assertIn("Would: hide it as abusive", text)
        self.assertNotIn("zorbel", text)


if __name__ == "__main__":
    unittest.main()

    def test_unreadable_pr_file_waits_for_review(self):
        gh = FakeGitHub(files=[{"filename": "big.bin", "status": "added"}])
        ev = event(pull_request={"number": 9, "title": "t", "body": "", "html_url": "u",
                                 "user": {"login": "x"}})
        (f,) = wf.handle_event("pull_request_target", ev, gh, self.m)
        self.assertIsNone(f.result.tier)
        self.assertEqual(f.actions, ["label"])
        self.assertFalse(f.fails_check)
        text = wf.summarize("report", make_lists(), [f], [[]])
        self.assertIn("too large or binary", text)


class ListFailureTests(unittest.TestCase):
    def test_missing_public_lists_hold_everything_for_review(self):
        import os
        from unittest import mock

        with tempfile.TemporaryDirectory() as tmp:
            ev_path = Path(tmp) / "event.json"
            ev_path.write_text(json.dumps(event(issue={"number": 3}, comment={
                "body": "a friendly note", "html_url": "u", "node_id": "N",
                "user": {"login": "x"}})), encoding="utf-8")
            env = {"FILTER_MODE": "report", "GITHUB_EVENT_NAME": "issue_comment",
                   "GITHUB_EVENT_PATH": str(ev_path), "GITHUB_REPOSITORY": "owner/repo",
                   "GITHUB_STEP_SUMMARY": str(Path(tmp) / "summary.md")}
            args = mock.Mock(dry_run=False, private_lists=None)
            with mock.patch.dict(os.environ, env), \
                    mock.patch.object(wf, "load_public", side_effect=wf.ListError("couldn't download it")), \
                    mock.patch("sys.stdout"):
                self.assertEqual(wf.run_event(args), 0)
            summary = (Path(tmp) / "summary.md").read_text(encoding="utf-8")
        self.assertIn("Couldn't download it", summary)
        self.assertIn("Would: label it", summary)

