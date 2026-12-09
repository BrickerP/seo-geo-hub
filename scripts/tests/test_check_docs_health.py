import os
import sys
import tempfile
import unittest
import urllib.error

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import check_docs_health as checker  # noqa: E402


class TestCheckDocsHealth(unittest.TestCase):
    def _scan_docs(self, docs: dict[str, str]) -> checker.ScanResult:
        with tempfile.TemporaryDirectory() as tmp:
            for rel, content in docs.items():
                path = os.path.join(tmp, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(content)
            return checker.scan_repo(tmp, sorted(docs))

    def test_offline_happy_path_lists_tables_and_code_blocks(self) -> None:
        scan = self._scan_docs(
            {
                "a.md": (
                    "# Doc A\n\n"
                    "- 📖 [Guide [v2]](https://example.com/guide) — 要点，含内联 `https://ignored.inline/`。〔文档 2026-04-20，核验 2026-12-09〕\n"
                    "- • [Portal](https://example.com/portal) — 官方文档目录入口\n"
                    "- [Paper](https://example.com/paper)\n\n"
                    "| 主题 | 说明 | 链接 |\n"
                    "|---|---|---|\n"
                    "| 📖 Topic | 要点〔文档日期未见，核验 2026-12-09〕 | https://example.com/topic |\n\n"
                    "```bash\n"
                    "git clone https://example.com/ignored-in-code\n"
                    "```\n"
                ),
                "b.md": (
                    "# Doc B\n\n"
                    "- 📖 [Guide](https://example.com/guide/) — 要点。〔文档 2026-04-20，核验 2026-12-09〕\n"
                ),
            }
        )
        self.assertEqual(len(scan.occurrences), 5)
        self.assertEqual(checker.check_offline(scan), [])

    def test_offline_catches_grade_date_length_and_table_errors(self) -> None:
        scan = self._scan_docs(
            {
                "a.md": (
                    "- 📖 [A](https://example.com/a) — 缺日期\n"
                    "- • [B](https://example.com/b) — 这是一段故意写得特别长并且肯定超过三十个汉字上限的摘要说明文字测试\n"
                    "| H1 | H2 |\n"
                    "|---|---|\n"
                    "| only one col |\n"
                ),
                "b.md": "- • [A](https://example.com/a/) — 冲突等级\n",
            }
        )
        joined = "\n".join(checker.check_offline(scan))
        self.assertIn("missing 〔文档", joined)
        self.assertIn("exceeds 30 Chinese chars", joined)
        self.assertIn("table column count mismatch", joined)
        self.assertIn("grade mismatch across files", joined)

    def test_extract_live_dates_and_drift_detection(self) -> None:
        self.assertEqual(
            checker.extract_live_dates("<footer>Last updated 2026-12-07 UTC.</footer>"),
            ("2026-12-07", None),
        )
        self.assertEqual(
            checker.extract_live_dates(
                '<head><meta property="article:modified_time" content="2026-11-25"></head>'
                '<body>Last updated <time datetime="2026-11-25">Nov 25, 2026</time></body>'
            ),
            ("2026-11-25", "2026-11-25"),
        )
        self.assertEqual(
            checker.extract_live_dates("<p>Published Date: September 04, 2026</p>"),
            ("2026-09-04", None),
        )
        self.assertEqual(
            checker.extract_live_dates("<p>Last Updated: Monday, November 21, 2016</p>"),
            ("2016-11-21", None),
        )
        self.assertEqual(
            checker.extract_live_dates(
                "<p>Update on December 7, 2026</p><p>Update on November 19, 2026</p>"
            ),
            ("2026-12-07", None),
        )
        self.assertEqual(
            checker.extract_live_dates(
                "<script>Last updated 2099-01-01</script><body>No date here</body>"
            ),
            (None, None),
        )

        # Visible date newer than recorded doc date -> drift
        self.assertEqual(
            checker.is_date_drifted("2026-12-01", "2026-12-09", "2026-12-10", None),
            (True, "2026-12-10"),
        )
        # Hidden meta modified_time older than verified date -> already read, no drift
        self.assertEqual(
            checker.is_date_drifted("2025-10-15", "2026-12-09", None, "2026-02-24"),
            (False, "2026-02-24"),
        )
        # Unchanged static visible publish date + post-verification meta update -> drift
        self.assertEqual(
            checker.is_date_drifted("2025-10-15", "2026-12-09", "2025-10-15", "2026-12-12"),
            (True, "2026-12-12"),
        )
        # Undated doc gains a post-verification update -> drift
        self.assertEqual(
            checker.is_date_drifted(None, "2026-12-09", "2026-12-15", None),
            (True, "2026-12-15"),
        )

    def test_error_classification_and_url_normalization(self) -> None:
        self.assertEqual(
            checker.normalize_url("HTTPS://Example.COM/docs/guide/#section"),
            checker.normalize_url("https://example.com/docs/guide"),
        )
        err_404 = urllib.error.HTTPError("https://x", 404, "Not Found", {}, None)
        err_429 = urllib.error.HTTPError("https://x", 429, "Too Many", {}, None)
        try:
            self.assertEqual(checker._classify_error(err_404, 15), ("broken", "HTTP 404"))
            self.assertEqual(checker._classify_error(err_429, 15)[0], "blocked")
        finally:
            err_404.close()
            err_429.close()
        self.assertEqual(
            checker._classify_error(TimeoutError("timed out"), 15),
            ("blocked", "Timeout after 15s"),
        )


if __name__ == "__main__":
    unittest.main()
