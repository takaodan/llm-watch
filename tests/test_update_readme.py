import unittest

from update_readme import START, END, render


class UpdateReadme(unittest.TestCase):
    def test_preserves_manual_content_and_relocates_links(self):
        before = '# 手動タイトル\n\nユーザーの概要\n\n' + START
        after = END + '\n\n## 手動の説明\nそのまま残す\n'
        readme = before + '\n古い結果\n' + after
        report = START + '\n[詳細](judgments/run/README.md) [外部](https://example.com)\n' + END
        updated = render(readme, report)
        self.assertTrue(updated.startswith(before))
        self.assertTrue(updated.endswith(after))
        self.assertIn('[詳細](reports/judgments/run/README.md)', updated)
        self.assertIn('[外部](https://example.com)', updated)
        self.assertEqual(render(updated, report), updated)

    def test_rejects_missing_duplicate_reversed_or_empty_sections(self):
        valid = START + '\n結果\n' + END
        for invalid in ['', START + valid, END + START]:
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    render(invalid, valid)
                with self.assertRaises(ValueError):
                    render(valid, invalid)
        with self.assertRaises(ValueError):
            render(valid, START + '\n\n' + END)
