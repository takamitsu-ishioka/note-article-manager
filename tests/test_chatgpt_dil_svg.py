import importlib.util
from pathlib import Path
import sys
import unittest


SCRIPT = Path(__file__).parents[1] / "tools" / "chatgpt_dil_svg.py"
SPEC = importlib.util.spec_from_file_location("chatgpt_dil_svg", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

# 記事 388 の 2 枚目の図と同じ形(map・テンプレート文字列・__dilSafe・Fragment)を縮めたもの
CODE = ('__dil.jsx("caption",null,__dilConstants["0"]),'
        '__dil.jsx("svg",{"viewBox":__dilConstants["1"],"width":"100%"},'
        '__dilSafe(()=>(([{x:4,t:"教師"},{x:92,t:"子供"}]).map((n)=>__dilSafe(()=>('
        '__dil.jsx(__dil.Fragment,null,'
        '__dil.jsx("rect",{"x":n.x,"y":37,"fillOpacity":".13"}),'
        '__dil.jsx("text",{"x":n.x+34,"textAnchor":"middle"},n.t))),null))),[]),'
        '__dil.jsx("path",{"d":`M${76} 63 h12`,"strokeDasharray":"4 3"}))')
CONSTANTS = {"0": "提案", "1": "0 0 340 146"}


class DilSvgTest(unittest.TestCase):
    def test_reads_svg_without_running_the_program(self):
        [svg] = MODULE.dil_svgs(CODE, CONSTANTS)
        self.assertEqual(
            svg,
            '<svg viewBox="0 0 340 146" width="100%" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="4" y="37" fill-opacity=".13" /><text x="38" text-anchor="middle">教師</text>'
            '<rect x="92" y="37" fill-opacity=".13" /><text x="126" text-anchor="middle">子供</text>'
            '<path d="M76 63 h12" stroke-dasharray="4 3" /></svg>')

    def test_inserts_missing_figure_after_its_caption(self):
        md, warnings = MODULE.add_missing_svgs("前\n\n提案\n\n後", CODE, CONSTANTS)
        self.assertIn("提案\n\n```svg\n<svg viewBox=\"0 0 340 146\"", md)
        self.assertTrue(md.endswith("```\n\n後"))
        self.assertEqual(len(warnings), 1)

    def test_keeps_figure_already_in_markdown(self):
        md = '提案\n\n```svg\n<svg viewBox="0 0 340 146"></svg>\n```'
        self.assertEqual(MODULE.add_missing_svgs(md, CODE, CONSTANTS), (md, []))

    def test_unreadable_program_becomes_todo_not_a_guess(self):
        code = '__dil.jsx("svg",{"viewBox":window.foo})'
        md, warnings = MODULE.add_missing_svgs("本文", code, {})
        self.assertIn("TODO: 図が 1 枚あるが読めなかった(DIL)", md)
        self.assertEqual(len(warnings), 1)


if __name__ == "__main__":
    unittest.main()


class GridLayoutTest(unittest.TestCase):
    # 記事 398 の図と同じ形: map の番号 i と、% ・ Math.floor で格子に並べる
    def test_index_modulo_floor(self):
        code = ('__dil.jsx("svg",{"viewBox":"0 0 10 10"},'
                '(["a","b","c","d"]).map((t,i)=>__dil.jsx("text",'
                '{"x":4+(i%3)*10,"y":8+Math.floor(i/3)*5},t)))')
        svg = MODULE.dil_svgs(code, {})[0]
        self.assertIn('<text x="4" y="8">a</text>', svg)
        self.assertIn('<text x="24" y="8">c</text>', svg)
        self.assertIn('<text x="4" y="13">d</text>', svg)
