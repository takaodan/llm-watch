import unittest

from update_readme import START, END, SAMPLE_START, SAMPLE_END, render, sample_rows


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

    header = '| 新着 | 判定 |\n| --- | --- |\n'
    table = header + '| New [詳細](judgments/run/README.md) | 保留 |\n'
    report = START + '\n## 最新の検証\n非掲載の概要\n' + table + END
    readme = SAMPLE_START + '旧表示' + SAMPLE_END

    def test_preserves_manual_content_and_relocates_links(self):
        before = '# 手動タイトル\n\nユーザーの概要\n\n' + SAMPLE_START
        after = SAMPLE_END + '\n\n## 手動の説明\nそのまま残す\n'
        report = self.report.replace(END, '| New [外部](https://example.com) | 保留 |\n' + END)
        updated = render(before + '古い結果' + after, report)
        self.assertTrue(updated.startswith(before))
        self.assertTrue(updated.endswith(after))
        self.assertIn('[詳細](reports/judgments/run/README.md)', updated)
        self.assertIn('[外部](https://example.com)', updated)
        self.assertNotIn('非掲載の概要', updated)
        self.assertEqual(render(updated, report), updated)

    def test_published_links_points_to_reports_branch(self):
        updated = render(self.readme, self.report, published_links=True)
        self.assertIn('[詳細](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/run/README.md)', updated)
        self.assertEqual(render(updated, self.report, published_links=True), updated)

    def test_rejects_missing_duplicate_reversed_or_empty_sections(self):
        for invalid in ['', SAMPLE_START + self.readme, SAMPLE_END + SAMPLE_START, START + END]:
            with self.subTest(readme=invalid), self.assertRaises(ValueError):
                render(invalid, self.report)
        for invalid in ['', START + self.report, END + START, START + END, START + self.header + END]:
            with self.subTest(report=invalid), self.assertRaises(ValueError):
                render(self.readme, invalid)

    def test_project_readme_only_shows_three_rows(self):
        from pathlib import Path
        page = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        rows = ''.join(f'| New [候補{i}](https://example.com/{i}) | 保留 |\n' for i in range(5))
        report = START + '非掲載の概要\n' + self.header + rows + END
        for published in (False, True):
            updated = render(page, report, published_links=published)
            self.assertNotIn(START, updated)
            self.assertNotIn('非掲載の概要', updated)
            self.assertEqual(updated.count('| New ['), 3)
            self.assertNotIn('[候補3]', updated)
            self.assertEqual(render(updated, report, published_links=published), updated)
