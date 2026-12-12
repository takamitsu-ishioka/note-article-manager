import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).parents[1]


def load_script(name):
    path = ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ANCHORS = load_script("ensure_anchor_targets")
CLAUDE = load_script("check_claude_annotations")


class AnchorTargetsTest(unittest.TestCase):
    def test_adds_and_corrects_targets_without_other_edits(self):
        source = '<p><a href="/one">一</a> <a class="x" target="_self" href="/two">二</a> <a id="top">上</a></p>'
        expected = '<p><a href="/one" target="_blank">一</a> <a class="x" target="_blank" href="/two">二</a> <a id="top">上</a></p>'
        self.assertEqual(ANCHORS.normalize(source), (expected, 2))
        self.assertEqual(ANCHORS.normalize(expected), (expected, 0))

    def test_does_not_treat_data_href_as_link(self):
        self.assertEqual(ANCHORS.normalize('<a data-href="/x">test</a>'), ('<a data-href="/x">test</a>', 0))

    def test_does_not_rewrite_target_text_inside_url(self):
        source = '<a href="https://example.com/?target=inside">test</a>'
        expected = '<a href="https://example.com/?target=inside" target="_blank">test</a>'
        self.assertEqual(ANCHORS.normalize(source), (expected, 1))


class ClaudeAnnotationsTest(unittest.TestCase):
    DOC = '## 空（クウ）の呼吸\n## 収束性中心主義（DJC）\n'

    def test_reports_missing_note(self):
        article = '# 題\n\n「空の呼吸」を使う。\n\n次の段落。\n'
        self.assertEqual(CLAUDE.missing_annotations(article, self.DOC), [(3, '空の呼吸')])

    def test_accepts_adjacent_note_and_ignores_quote_and_code(self):
        article = '# 題\n\n「空の呼吸」を使う。\n\n> 原文と本文の関係を説明。\n\nDJCを使う。\n<blockquote>比較する意味。</blockquote>\n\n```text\nDJC\n```\n'
        self.assertEqual(CLAUDE.missing_annotations(article, self.DOC), [])


if __name__ == "__main__":
    unittest.main()
