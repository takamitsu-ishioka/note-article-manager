import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path


TOOLS = Path(__file__).parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import export_note_import  # noqa: E402
import sync_article_title  # noqa: E402


class SyncArticleTitleTest(unittest.TestCase):
    def make_article(self, root: Path) -> tuple[Path, Path]:
        article = root / "articles" / "001_旧題"
        article.mkdir(parents=True)
        (article / "backup").mkdir()
        (article / "backup" / "source.md").write_text("# 原題\n", encoding="utf-8")
        (article / "article.md").write_text("# 旧題\n\n# 本文の見出し\n本文は保持。\n", encoding="utf-8")
        (article / "article.html").write_text(
            "<html><head><title>旧題</title></head><body>\n"
            "<!-- NOTE_TITLE_START --><h1>新題</h1><!-- NOTE_TITLE_END -->\n"
            "<!-- NOTE_BODY_START --><p>編集済み本文</p><!-- NOTE_BODY_END -->\n"
            "</body></html>\n", encoding="utf-8",
        )
        (article / "title_image.md").write_text(
            "タイトル：旧題\n画風：維持\n\nタイトル：テンプレートの例\n", encoding="utf-8"
        )
        date = datetime(2026, 12, 4, 3, 30, 40)
        old_xml = export_note_import.wxr_document(
            [export_note_import.wxr_item_from_html("001", "旧題", "<p>旧本文</p>", date)]
        )
        (article / "note_import.xml").write_text(old_xml, encoding="utf-8")
        index = root / "index.md"
        index.write_text(
            "# 記事索引\n\n"
            "1. 2026-12-04 03:30:40 — [旧題](<articles/001_旧題/article.md>)\n",
            encoding="utf-8",
        )
        return article, index

    def test_syncs_title_and_rebuilds_existing_xml_without_touching_backup(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            article, index = self.make_article(root)
            self.assertEqual(sync_article_title.sync(article, index, check=True), 1)
            self.assertEqual(sync_article_title.sync(article, index), 0)
            renamed = root / "articles" / "001_新題"
            self.assertFalse(article.exists())
            self.assertTrue(renamed.is_dir())
            self.assertIn("<title>新題</title>", (renamed / "article.html").read_text(encoding="utf-8"))
            self.assertTrue((renamed / "article.md").read_text(encoding="utf-8").startswith("# 新題\n"))
            self.assertIn("# 本文の見出し", (renamed / "article.md").read_text(encoding="utf-8"))
            self.assertEqual((renamed / "title_image.md").read_text(encoding="utf-8"),
                             "タイトル：新題\n画風：維持\n\nタイトル：テンプレートの例\n")
            self.assertIn("[新題](<articles/001_新題/article.md>)", index.read_text(encoding="utf-8"))
            self.assertEqual((renamed / "backup" / "source.md").read_text(encoding="utf-8"), "# 原題\n")
            item = ET.parse(renamed / "note_import.xml").getroot().find("./channel/item")
            self.assertEqual(item.findtext("title"), "新題")
            self.assertIn("編集済み本文", item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded"))
            self.assertEqual(sync_article_title.sync(renamed, index, check=True), 0)

    def test_existing_destination_aborts_without_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            article, index = self.make_article(root)
            (root / "articles" / "001_新題").mkdir()
            before = (article / "article.html").read_bytes()
            with self.assertRaisesRegex(ValueError, "移動先が既に存在"):
                sync_article_title.sync(article, index)
            self.assertEqual((article / "article.html").read_bytes(), before)
            self.assertIn("001_旧題", index.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
