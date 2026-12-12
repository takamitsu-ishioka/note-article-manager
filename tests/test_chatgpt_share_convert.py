import importlib.util
import json
from pathlib import Path
import sys
import unittest


SCRIPT = Path(__file__).parents[1] / "tools" / "chatgpt_share_convert.py"
SPEC = importlib.util.spec_from_file_location("chatgpt_share_convert", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def encode_turbo(obj) -> list:
    """テスト用の最小 turbo-stream エンコーダ(デコーダと独立に実装)。"""
    flat: list = []

    def enc(v):
        if v is None:
            return -5
        idx = len(flat)
        flat.append(None)
        if isinstance(v, dict):
            d = {}
            for k, x in v.items():
                kidx = len(flat)
                flat.append(k)
                d[f"_{kidx}"] = enc(x)
            flat[idx] = d
        elif isinstance(v, list):
            flat[idx] = [enc(x) for x in v]
        else:
            flat[idx] = v
        return idx

    enc(obj)
    return flat


def share_html(conv: dict) -> str:
    payload = json.dumps(encode_turbo({"loaderData": {"routes/share": {"serverResponse": {"data": conv}}}}),
                         ensure_ascii=False)
    return f"<script>streamController.enqueue({json.dumps(payload, ensure_ascii=False)});</script>"


def msg(role, text, hidden=None, meta=None, ts=1795666493.0):
    m = {"author": {"role": role}, "content": {"content_type": "text", "parts": [text]},
         "recipient": "all", "create_time": ts, "metadata": dict(meta or {})}
    if hidden:
        m["metadata"]["is_visually_hidden_from_conversation"] = True
    return {"message": m}


class EvaluatorTest(unittest.TestCase):
    def test_arithmetic_index_and_template_literal(self):
        env = {"x": 48, "i": 1}
        self.assertEqual(MODULE.evaluate("x-43", env), 5)
        self.assertEqual(MODULE.evaluate('["A","B","C"][i]', env), "B")
        self.assertEqual(MODULE.evaluate("`M ${x} 98 L ${x+1} 78`", env), "M 48 98 L 49 78")
        self.assertEqual(MODULE.evaluate("87+i*27", env), 114)
        self.assertEqual(MODULE.evaluate("i<4 ? 'y' : 'n'", env), "y")

    def test_rejects_code_execution(self):
        for src in ("require('fs')", "process.exit(1)", "x.constructor", "(()=>1)()"):
            with self.assertRaises(MODULE.Unsupported, msg=src):
                MODULE.evaluate(src, {"x": 1})


class TemplateTest(unittest.TestCase):
    def test_each_if_and_attributes(self):
        tpl = ('<svg viewBox="0 0 100 50" width="100%">'
               '{#each [10,20] as x,i}<rect x={x-5} fillOpacity=".5" fill="#000000"/>'
               '{#if i<1}<text textAnchor="middle" fill="currentColor">{["a","b"][i]}</text>{/if}{/each}</svg>')
        svg = MODULE.expand_svg(tpl)
        self.assertIn('width="200" height="100"', svg)
        self.assertIn('xmlns="http://www.w3.org/2000/svg"', svg)
        self.assertIn('<rect x="5" fill="#808080"/>', svg)
        self.assertIn('<rect x="15" fill="#808080"/>', svg)
        self.assertIn('text-anchor="middle"', svg)
        self.assertIn(f'fill="{MODULE.TEXT_COLOR}">a</text>', svg)
        self.assertNotIn(">b<", svg)
        self.assertIn('viewBox="0 0 100 50"', svg)
        self.assertNotIn("view-box", svg)

    def test_opacity_removed_when_fill_none(self):
        svg = MODULE.normalize_svg('<svg viewBox="0 0 1 1"><rect fill="none" stroke="#000000" opacity=".5"/></svg>')
        self.assertIn('<rect fill="none" stroke="#808080"/>', svg)


class ConversionTest(unittest.TestCase):
    def conv(self, messages):
        return {"title": "題", "conversation_id": "abc-1", "create_time": 1795666493.0,
                "update_time": 1795666494.0, "linear_conversation": messages}

    def test_accepts_shared_api_json_as_well_as_embedded_html(self):
        conv = self.conv([msg("user", "質問"), msg("assistant", "回答")])
        self.assertEqual(MODULE.parse_share_input(json.dumps(conv)), conv)
        self.assertEqual(MODULE.parse_share_input(share_html(conv)), conv)

    def test_end_to_end_markdown(self):
        refs = {"model_dil_v2": {"appData": {"r": {"items": [
            {"ref_id": "t0s0", "title": "Pricing", "url": "https://e.com/p?m=1&utm_source=chatgpt.com"}]}}},
            "model_slug": "gpt-x"}
        answer = ("前文<Cite refs={[\"t0s0\"]}/>\n\n"
                  "<card gap={3}>\n  <svg viewBox=\"0 0 10 10\" width=\"100%\"><rect x={1+1}/></svg>\n"
                  "  <caption>説明</caption>\n</card>\n"
                  "<grid columns={2}>\n  <box>中身</box>\n</grid>\n"
                  "<box>次</box>\n\n後文")
        conv = self.conv([
            msg("system", ""),
            msg("user", "質問"),
            msg("assistant", "途中の隠れた断片", hidden=True),
            msg("assistant", answer, meta=refs),
        ])
        conv_obj = MODULE.Converter()
        md = MODULE.build_markdown(MODULE.find_conversation(
            MODULE.decode_turbo_stream(MODULE.extract_payload(share_html(conv)))), conv_obj)
        self.assertTrue(md.startswith("# 題\n\n**Created:** "))
        self.assertIn("**Link:** [https://chatgpt.com/share/abc-1](https://chatgpt.com/share/abc-1)", md)
        self.assertIn("## Prompt:\n", md)
        self.assertIn("質問", md)
        self.assertNotIn("隠れた断片", md)
        self.assertIn(" · gpt-x\n", md)
        self.assertIn("前文 （出典：[Pricing](https://e.com/p?m=1)）", md)
        self.assertIn("![図1](figure1.png)\n\n*説明*", md)
        self.assertIn('<rect x="2"/>', conv_obj.figures[0][1])
        self.assertIn("TODO: component1.png\n\n```genui\n<grid", md)
        self.assertIn("```\n\nTODO: component2.png", md)
        self.assertIn("後文", md)

    def test_unsafe_svg_template_kept_as_component(self):
        conv_obj = MODULE.Converter()
        out = conv_obj.convert_text('<card>\n<svg viewBox="0 0 1 1">{require("fs")}</svg>\n</card>\n')
        self.assertEqual(conv_obj.figures, [])
        self.assertIn("TODO: component1.png", out)


if __name__ == "__main__":
    unittest.main()
