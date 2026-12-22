"""ChatGPT の応答に埋め込まれた描画プログラム(DIL)から、SVG の図を取り出す。

Not run directly: chatgpt_saved_page_convert.py から呼ぶ部品。

背景: 2026-12-13、記事 388 の 2 枚目の図は、応答の fallbackMarkdown に無く、
DIL の "code"(JSX 風の式)と "constants"(文字列の表)にだけあった。
fallbackMarkdown だけを読むと、図が黙って消える。

方針:
- DIL のプログラムは実行しない(ページは外から来たデータ)。`__dil.jsx("svg", …)` の
  呼び出しを 1 つずつ切り出し、式の小さな部分集合だけを、この部品の中で評価する。
  対応するのは、数・文字列・テンプレート文字列・配列・オブジェクト・`__dilConstants[..]`・
  `__dil.jsx(...)`・`__dil.Fragment`・`__dilSafe(() => (...), ...)`・`(x) => 式`・
  `.map(...)`(要素と番号を渡す)・`a.b`・`+ - * / %`・`Math.floor`。それ以外が出たら Unsupported を投げ、呼び出し側が
  TODO 行にする(推測で描き直さない)。
- 座標・文字列・色は、プログラムに書かれた値をそのまま写す。
"""

from __future__ import annotations

import json
import math
import re

# JSX のプロパティ名のうち、SVG でもキャメルケースのまま使う名前
SVG_CAMEL_ATTRS = {
    "viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform",
    "patternUnits", "patternContentUnits", "patternTransform", "spreadMethod",
    "markerWidth", "markerHeight", "markerUnits", "refX", "refY", "stdDeviation",
    "textLength", "lengthAdjust", "pathLength", "clipPathUnits", "baseFrequency",
    "numOctaves", "startOffset",
}


class Unsupported(ValueError):
    pass


TOKEN_RE = re.compile(r"""\s*(?:
    (?P<num>\d+\.\d*|\.\d+|\d+)
  | (?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')
  | (?P<tpl>`(?:[^`\\]|\\.)*`)
  | (?P<id>[A-Za-z_$][\w$]*)
  | (?P<op>=>|[-+*/%\[\](){},.:])
)""", re.X)


def tokenize(src: str) -> list[tuple[str, str]]:
    tokens, pos = [], 0
    while pos < len(src):
        if src[pos:].strip() == "":
            break
        m = TOKEN_RE.match(src, pos)
        if not m:
            raise Unsupported(f"解釈できない字句: {src[pos:pos + 40]!r}")
        tokens.append((m.lastgroup, m.group(m.lastgroup)))
        pos = m.end()
    return tokens


class Element:
    def __init__(self, tag, props: dict, children: list):
        self.tag, self.props, self.children = tag, props, children


FRAGMENT = object()


class Func:
    def __init__(self, params: list[str], body: list[tuple[str, str]], env: dict):
        self.params, self.body, self.env = params, body, env

    def __call__(self, *args):
        env = dict(self.env)
        env.update(zip(self.params, args))
        return Parser(self.body, env).whole()


def js_str(v) -> str:
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return "" if v is None else str(v)


class Parser:
    def __init__(self, tokens: list[tuple[str, str]], env: dict):
        self.t, self.i, self.env = tokens, 0, env

    def peek(self, k=0):
        return self.t[self.i + k][1] if self.i + k < len(self.t) else None

    def take(self, expected=None):
        if self.i >= len(self.t):
            raise Unsupported("式が途中で終わっています")
        tok = self.t[self.i]
        if expected is not None and tok[1] != expected:
            raise Unsupported(f"{expected!r} が必要な所に {tok[1]!r}")
        self.i += 1
        return tok

    def whole(self):
        v = self.expr()
        if self.i != len(self.t):
            raise Unsupported(f"余分な字句: {self.peek()!r}")
        return v

    def expr(self):
        v = self.term()
        while self.peek() in ("+", "-"):
            op = self.take()[1]
            r = self.term()
            if op == "+" and (isinstance(v, str) or isinstance(r, str)):
                v = js_str(v) + js_str(r)
            elif op == "+":
                v = v + r
            else:
                v = v - r
        return v

    def term(self):
        v = self.unary()
        while self.peek() in ("*", "/", "%"):
            op = self.take()[1]
            r = self.unary()
            v = v * r if op == "*" else v / r if op == "/" else math.fmod(v, r)
        return v

    def unary(self):
        if self.peek() == "-":
            self.take()
            return -self.unary()
        return self.postfix()

    def args(self):
        self.take("(")
        out = []
        while self.peek() != ")":
            out.append(self.expr())
            if self.peek() == ",":
                self.take(",")
        self.take(")")
        return out

    def postfix(self):
        v = self.primary()
        while self.peek() in (".", "[", "("):
            op = self.peek()
            if op == "[":
                self.take("[")
                key = self.expr()
                self.take("]")
                v = v[int(key)] if isinstance(v, list) else v[key if isinstance(key, str) else js_str(key)]
            elif op == ".":
                self.take(".")
                name = self.take()[1]
                if isinstance(v, dict) and name in v:
                    v = v[name]
                elif isinstance(v, list) and name == "map":
                    lst = v
                    v = lambda f, lst=lst: [f(x, i) for i, x in enumerate(lst)]
                else:
                    raise Unsupported(f"未対応のプロパティ .{name}")
            else:
                a = self.args()
                if not callable(v):
                    raise Unsupported("関数でないものの呼び出し")
                v = v(*a)
        return v

    def arrow_ahead(self) -> bool:
        """今の位置が `(a, b) =>` または `() =>` か。"""
        if self.peek() != "(":
            return False
        k = 1
        while self.peek(k) not in (")", None):
            if self.t[self.i + k][0] != "id" and self.peek(k) != ",":
                return False
            k += 1
        return self.peek(k + 1) == "=>"

    def arrow(self):
        params = []
        self.take("(")
        while self.peek() != ")":
            params.append(self.take()[1])
            if self.peek() == ",":
                self.take(",")
        self.take(")")
        self.take("=>")
        start = self.i
        self.skip_expr()
        return Func(params, self.t[start:self.i], self.env)

    def skip_expr(self):
        """本体の式の終わり(深さ 0 の , ) ] }) まで進める。"""
        depth = 0
        while self.i < len(self.t):
            tok = self.peek()
            if tok in ("(", "[", "{"):
                depth += 1
            elif tok in (")", "]", "}", ","):
                if depth == 0:
                    return
                if tok != ",":
                    depth -= 1
            self.i += 1

    def primary(self):
        if self.arrow_ahead():
            return self.arrow()
        kind, val = self.take()
        if kind == "num":
            return float(val) if "." in val else int(val)
        if kind == "str":
            return json.loads(val) if val[0] == '"' else json.loads('"' + val[1:-1].replace('"', '\\"') + '"')
        if kind == "tpl":
            return self.template(val[1:-1])
        if kind == "id":
            if val in ("null", "undefined"):
                return None
            if val in ("true", "false"):
                return val == "true"
            if val not in self.env:
                raise Unsupported(f"未定義の名前 {val}")
            return self.env[val]
        if val == "(":
            v = self.expr()
            self.take(")")
            return v
        if val == "[":
            items = []
            while self.peek() != "]":
                items.append(self.expr())
                if self.peek() == ",":
                    self.take(",")
            self.take("]")
            return items
        if val == "{":
            obj = {}
            while self.peek() != "}":
                k_kind, key = self.take()
                key = json.loads(key) if k_kind == "str" and key[0] == '"' else key
                self.take(":")
                obj[key] = self.expr()
                if self.peek() == ",":
                    self.take(",")
            self.take("}")
            return obj
        raise Unsupported(f"未対応の構文 {val!r}")

    def template(self, body: str) -> str:
        out, i = [], 0
        while i < len(body):
            if body.startswith("${", i):
                depth, j = 1, i + 2
                while depth:
                    depth += {"{": 1, "}": -1}.get(body[j], 0)
                    j += 1
                out.append(js_str(Parser(tokenize(body[i + 2:j - 1]), self.env).whole()))
                i = j
            else:
                out.append(body[i])
                i += 1
        return "".join(out)


def call_span(code: str, start: int) -> int:
    """code[start:] が `name(` で始まる呼び出しの、閉じ括弧の直後の位置。"""
    i = code.index("(", start)
    depth, quote = 0, None
    while i < len(code):
        c = code[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise Unsupported("閉じていない呼び出し")


def flatten(children):
    for c in children:
        if isinstance(c, list):
            yield from flatten(c)
        elif c is not None and c is not False:
            yield c


def attr_name(name: str) -> str:
    if name in SVG_CAMEL_ATTRS:
        return name
    if name == "className":
        return "class"
    return re.sub(r"[A-Z]", lambda m: "-" + m.group(0).lower(), name)


def esc(s: str, attr: bool) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if attr else s


def to_svg(node) -> str:
    if isinstance(node, Element):
        inner = "".join(to_svg(c) for c in flatten(node.children))
        if node.tag is FRAGMENT:
            return inner
        attrs = "".join(f' {attr_name(k)}="{esc(js_str(v), True)}"'
                        for k, v in node.props.items() if v is not None)
        if node.tag == "svg" and "xmlns" not in node.props:
            attrs += ' xmlns="http://www.w3.org/2000/svg"'
        return f"<{node.tag}{attrs}>{inner}</{node.tag}>" if inner else f"<{node.tag}{attrs} />"
    return esc(js_str(node), False)


def dil_svgs(code: str, constants: dict) -> list[str]:
    """code の中の `__dil.jsx("svg", …)` を、出てくる順に SVG 文字列にする。

    1 つでも評価できなければ Unsupported を投げる。
    """
    env = {
        "__dilConstants": constants,
        "__dil": {
            "jsx": lambda tag, props=None, *children: Element(tag, props or {}, list(children)),
            "Fragment": FRAGMENT,
        },
        "__dilSafe": lambda f, fallback=None: f(),
        "Math": {"floor": lambda x: int(math.floor(x))},
    }
    out = []
    for m in re.finditer(r'__dil\.jsx\("svg"', code):
        end = call_span(code, m.start())
        node = Parser(tokenize(code[m.start():end]), env).whole()
        out.append(to_svg(node))
    return out


def viewbox(svg: str) -> str | None:
    m = re.search(r'viewBox="([^"]*)"', svg)
    return m.group(1) if m else None


def caption_before_svgs(code: str, constants: dict) -> list[str | None]:
    """各 svg の直前にある caption の文字列(無ければ None)。図を本文のどこに置くかに使う。"""
    out = []
    for m in re.finditer(r'__dil\.jsx\("svg"', code):
        before = code[:m.start()]
        cap = re.search(r'__dil\.jsx\("caption",null,__dilConstants\["(\d+)"\]\),\s*$', before)
        out.append(constants.get(cap.group(1)) if cap else None)
    return out


def add_missing_svgs(markdown: str, code: str, constants: dict) -> tuple[str, list[str]]:
    """fallbackMarkdown に無い DIL の図を ```svg ブロックとして足す。

    置き場所は、図の直前の caption と同じ文字列の行の直後。置けない図・評価できない図は、
    Markdown の末尾に TODO 行として足す。戻り値は (新しい Markdown, 警告の一覧)。
    """
    warnings = []
    try:
        svgs = dil_svgs(code, constants)
    except (Unsupported, KeyError, IndexError, TypeError, ValueError) as exc:
        n = len(re.findall(r'__dil\.jsx\("svg"', code))
        missing = n - markdown.count("```svg")
        if missing > 0:
            warnings.append(f"{missing} figure(s) in the DIL program could not be read ({exc})")
            markdown = markdown.rstrip("\n") + "\n\nTODO: 図が %d 枚あるが読めなかった(DIL)\n" % missing
        return markdown, warnings
    captions = caption_before_svgs(code, constants)
    for svg, cap in zip(svgs, captions):
        vb = viewbox(svg)
        if vb and f'viewBox="{vb}"' in markdown:
            continue  # 本文に既にある図
        block = "```svg\n" + svg + "\n```"
        lines = markdown.split("\n")
        idx = [i for i, line in enumerate(lines) if cap and line.strip() == cap]
        if len(idx) == 1:
            lines[idx[0]:idx[0] + 1] = [lines[idx[0]], "", block]
            markdown = "\n".join(lines)
            warnings.append(f"added a figure from the DIL program after {cap!r}")
        else:
            markdown = markdown.rstrip("\n") + "\n\nTODO: 置き場所の分からない図(DIL)\n\n" + block + "\n"
            warnings.append(f"added a figure from the DIL program at the end (caption {cap!r} not found once)")
    return markdown, warnings
