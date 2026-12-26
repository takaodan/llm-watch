import unittest

from update_readme import START, END, render, sample_rows


class UpdateReadme(unittest.TestCase):
    def test_short_sample(self):
        header = '| 新着 | 判定 |\n| --- | --- |\n'
        for n in (1, 2):
            table = header + '| New [記事](https://example.com) | 保留 |\n' * n
            self.assertEqual(sample_rows(table), table.strip())
        with self.assertRaises(ValueError):
            sample_rows(header)

    def test_dated_sample(self):
        report = '| 2026-12-21 10:30:53 | 根拠 | 入力 |\n| 新着 | 判定 |\n| --- | --- |\n'
        report += '| New [記事](https://example.com) | 保留 |\n' * 5
        sample = sample_rows(report)
        self.assertTrue(sample.startswith('<p align="right">Updated 2026-12-21 10:30:53（JST）</p>\n\n| 新着'))
        self.assertEqual(sample.count('2026-12-21'), 1)
        self.assertEqual(sample.count('| New [記事]'), 3)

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

    def test_published_links_points_to_reports_branch(self):
        readme = START + '\n古い結果\n' + END
        report = START + '\n[詳細](judgments/new-run/README.md) [外部](https://example.com)\n' + END
        updated = render(readme, report, published_links=True)
        self.assertIn('[詳細](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/new-run/README.md)', updated)
        self.assertIn('[外部](https://example.com)', updated)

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
