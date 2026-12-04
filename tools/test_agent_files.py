"""Tests for agent_files.py. Run with: python3 -m unittest discover -s tools

The plain copies for AI assistants rewrite links into full web addresses. Code must
come out exactly as written, because a regex or a script with a link-shaped piece in
it would stop working (this once broke the guardrails hook in the plain copies).
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agent_files  # noqa: E402

URL = "https://example.org/"


class OutsideCode(unittest.TestCase):
    def rewrite(self, text):
        return agent_files.outside_code(text, lambda part: part.replace("](a.md)", "](" + URL + "a.md)"))

    def test_link_outside_code_is_rewritten(self):
        self.assertEqual(self.rewrite("See [A](a.md)."), "See [A](" + URL + "a.md).")

    def test_fenced_code_is_untouched(self):
        text = "```bash\nre='[A](a.md)'\n```\nSee [A](a.md).\n"
        out = self.rewrite(text)
        self.assertIn("re='[A](a.md)'", out)
        self.assertIn("See [A](" + URL + "a.md).", out)

    def test_tilde_and_longer_fences(self):
        for fence in ("~~~", "````"):
            text = f"{fence}\n[A](a.md)\n```\n[A](a.md)\n{fence}\nafter [A](a.md)\n"
            out = self.rewrite(text)
            self.assertEqual(out.count("[A](a.md)"), 2, fence)
            self.assertIn("after [A](" + URL + "a.md)", out)

    def test_indented_fence(self):
        text = "1. Step\n\n    ```sh\n    [A](a.md)\n    ```\n"
        self.assertEqual(self.rewrite(text), text)

    def test_inline_code_is_untouched(self):
        self.assertEqual(self.rewrite("Type `[A](a.md)` here."), "Type `[A](a.md)` here.")
        self.assertEqual(self.rewrite("Type ``a ` [A](a.md)`` here."), "Type ``a ` [A](a.md)`` here.")

    def test_unclosed_fence_runs_to_the_end(self):
        text = "```\n[A](a.md)\n"
        self.assertEqual(self.rewrite(text), text)


class RealPages(unittest.TestCase):
    def test_every_code_block_comes_out_byte_identical(self):
        url, _, pages = agent_files.settings()
        for page in pages + agent_files.EXTRAS:
            source = (agent_files.ROOT / page).read_text(encoding="utf-8")
            source = agent_files.SNIPPET.sub(
                lambda m: (agent_files.ROOT / m.group(1)).read_text(encoding="utf-8").rstrip("\n"), source)
            out = agent_files.plain(page, url)
            for block in agent_files.FENCE.finditer(source):
                with self.subTest(page=page, line=source[:block.start()].count("\n") + 1):
                    self.assertIn(block.group(0).rstrip("\n"), out)


if __name__ == "__main__":
    unittest.main()
