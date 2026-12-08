import unittest

from ghw_challenge_tracker import (
    ChallengeItem,
    filter_challenges,
    parse_challenges_markdown,
    render_markdown_table,
)

SAMPLE_MD = """# Global Hack Week: Open Source Week Challenges

## Challenges

- [Introduction to GitHub](https://example.com/1.md): Introduction to GitHub
- [Getting Started with Copilot](https://example.com/2.md): Getting Started with Copilot
"""


class TestChallengeTracker(unittest.TestCase):
    def test_parse_and_filter(self) -> None:
        items = parse_challenges_markdown(SAMPLE_MD)
        self.assertEqual(len(items), 2)
        copilot_items = filter_challenges(items, "copilot")
        self.assertEqual(len(copilot_items), 1)
        self.assertEqual(copilot_items[0].title, "Getting Started with Copilot")

    def test_render_markdown_table(self) -> None:
        table = render_markdown_table([ChallengeItem("Demo", "https://example.com")])
        self.assertIn("| Demo | https://example.com | 待核对 |", table)


if __name__ == "__main__":
    unittest.main()
