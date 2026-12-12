import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).parents[1] / "tools" / "normalize_tex_math.py"
SPEC = importlib.util.spec_from_file_location("normalize_tex_math", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class NormalizeTexMathTest(unittest.TestCase):
    def test_converts_article_362_example(self):
        source = "税収は\n\\[\nT(t)=t\\times B(t)\n\\]\n\n- \\(t\\)：税率\n- \\(B(t)\\)：総量\n"
        expected = "税収は\n```text\nT(t) = t × B(t)\n```\n\n- t：税率\n- B(t)：総量\n"
        result, count = MODULE.normalize(source)
        self.assertEqual(result, expected)
        self.assertEqual(count, 3)
        self.assertEqual(MODULE.normalize(result), (result, 0))

    def test_keeps_fenced_code_untouched(self):
        source = "```text\n\\(x\\)\n```\n外側は \\(x\\)\n"
        result, count = MODULE.normalize(source)
        self.assertEqual(result, "```text\n\\(x\\)\n```\n外側は x\n")
        self.assertEqual(count, 1)

    def test_unknown_command_does_not_write_partial_result(self):
        source = "正常 \\(x\\)\n異常 \\(\\sqrt{x}\\)\n"
        with tempfile.TemporaryDirectory() as directory:
            article = Path(directory) / "article.md"
            article.write_text(source, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "sqrt"):
                MODULE.convert(article)
            self.assertEqual(article.read_text(encoding="utf-8"), source)

    def test_unclosed_display_fails(self):
        with self.assertRaisesRegex(ValueError, "対応する"):
            MODULE.normalize("\\[\nx + y\n")


if __name__ == "__main__":
    unittest.main()
