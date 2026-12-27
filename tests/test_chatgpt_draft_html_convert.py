import importlib.util
from pathlib import Path
import sys
import unittest


SCRIPT = Path(__file__).parents[1] / "tools" / "chatgpt_draft_html_convert.py"
SPEC = importlib.util.spec_from_file_location("chatgpt_draft_html_convert", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def convert(body):
    return MODULE.convert(f"<html><style>p{{}}</style><body><article><h1>題</h1>{body}</article></body></html>")


class ChatgptDraftHtmlConvertTest(unittest.TestCase):
    def test_every_kind_of_part(self):
        result = convert(
            '<p class="subtitle">副題</p><p>a &amp; <strong>太字</strong> <code>x_1</code>'
            '<a href="https://e.jp/">https://e.jp/</a> <a href="https://e.jp/b">名前</a></p>'
            '<blockquote><p>一<br>二</p><p class="caption">10:02　人</p></blockquote>'
            '<ul><li>あ</li></ul><ol><li>い</li><li>う</li></ol><pre><code>((a "b")\n (c))</code></pre>'
            '<table><thead><tr><th>A</th><th>B</th></tr></thead><tbody><tr><td>1</td><td>2</td></tr></tbody></table><hr>')
        self.assertEqual(result.split("\n\n\n"), [
            "# 題", "**副題**", "a & **太字** `x_1`https://e.jp/ [名前](https://e.jp/b)",
            "> 一\n> 二\n>\n> ― 10:02　人", "- あ", "1. い\n2. う", '```\n((a "b")\n (c))\n```',
            "| A | B |\n| --- | --- |\n| 1 | 2 |", "---\n"])

    def test_nothing_is_dropped_silently(self):
        for body in ('<p>a</p><img src="x.png">', "<p>a</p>はみ出した文<p>b</p>", "<svg></svg>"):
            with self.subTest(body=body), self.assertRaises(MODULE.DraftError):
                convert(body)

    def test_a_conversation_page_is_refused(self):
        with self.assertRaises(MODULE.DraftError):
            MODULE.convert("<html><body><p>会話</p></body></html>")


if __name__ == "__main__":
    unittest.main()
