"""ChatGPT共有ページHTMLをsource.md + figureN.svg/png へ変換する。

chatgpt_share_convert.sh から呼び出す。単独実行しない。

共有ページは React Router の turbo-stream 形式で会話データを埋め込んでいる。
回答中の図は Svelte 風テンプレート({#each}/{#if}/{式})とJSX風属性名で書かれた
SVGなので、展開して通常のSVGにする。テンプレートの式は外部由来の入力なので
JavaScriptとして実行せず、必要な部分集合だけを解釈する小さな評価器で評価する。
"""

from __future__ import annotations

import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

PROG = "chatgpt_share_convert.sh"
TEXT_COLOR = "#1f2937"
FONT_FAMILY = "Noto Sans CJK JP"
BLOCK_TAGS = ("card", "grid", "box", "row", "column", "stack")
SVG_CAMEL_ATTRS = {
    "viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform",
    "patternUnits", "patternContentUnits", "patternTransform", "spreadMethod",
    "markerWidth", "markerHeight", "markerUnits", "refX", "refY", "stdDeviation",
    "textLength", "lengthAdjust", "pathLength", "clipPathUnits", "baseFrequency",
    "numOctaves", "startOffset",
}


def log(msg: str) -> None:
    print(f"{PROG}: {msg}", file=sys.stderr)


# ---------------------------------------------------------------- turbo-stream

def extract_payload(html: str) -> list:
    chunks = re.findall(r'streamController\.enqueue\(("(?:[^"\\]|\\.)*")\);', html, re.S)
    for chunk in chunks:
        text = json.loads(chunk)
        if '"loaderData"' in text:
            return json.loads(text)
    raise ValueError("会話データ(loaderData)が見つかりません")


def decode_turbo_stream(flat: list):
    memo: dict[int, object] = {}

    def dec(i):
        if isinstance(i, int) and i < 0:
            return None  # -5 undefined, -7 null など
        if i in memo:
            return memo[i]
        v = flat[i]
        if isinstance(v, dict):
            obj: dict = {}
            memo[i] = obj
            for k, vi in v.items():
                obj[flat[int(k[1:])]] = dec(vi)
            return obj
        if isinstance(v, list):
            if v and isinstance(v[0], str) and len(v[0]) == 1 and v[0].isupper():
                memo[i] = v  # Date, Promise 等の特殊型はそのまま
                return v
            arr: list = []
            memo[i] = arr
            arr.extend(dec(x) for x in v)
            return arr
        memo[i] = v
        return v

    return dec(0)


def find_conversation(node):
    stack = [node]
    seen = set()
    while stack:
        x = stack.pop()
        if id(x) in seen:
            continue
        seen.add(id(x))
        if isinstance(x, dict):
            if "linear_conversation" in x and "title" in x:
                return x
            stack.extend(x.values())
        elif isinstance(x, list):
            stack.extend(x)
    raise ValueError("linear_conversation が見つかりません")


def parse_share_input(raw: str) -> dict:
    """Accept both the embedded turbo stream and the public share API JSON."""
    if raw.lstrip().startswith("{"):
        return find_conversation(json.loads(raw))
    return find_conversation(decode_turbo_stream(extract_payload(raw)))


# ------------------------------------------------------- expression evaluator

class Unsupported(ValueError):
    pass


def js_str(v) -> str:
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else repr(v)
    if isinstance(v, list):
        return ",".join("" if x is None else js_str(x) for x in v)
    return str(v)


TOKEN_RE = re.compile(r"""\s*(?:
    (?P<num>\d+\.\d*|\.\d+|\d+)
  | (?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')
  | (?P<tpl>`(?:[^`\\]|\\.)*`)
  | (?P<id>[A-Za-z_$][\w$]*)
  | (?P<op>===|!==|==|!=|<=|>=|&&|\|\||[-+*/%<>!?:\[\](),.])
)""", re.X)


def tokenize(src: str) -> list[tuple[str, str]]:
    tokens, pos = [], 0
    while pos < len(src):
        if src[pos:].strip() == "":
            break
        m = TOKEN_RE.match(src, pos)
        if not m:
            raise Unsupported(f"解釈できない式: {src!r}")
        kind = m.lastgroup
        tokens.append((kind, m.group(kind)))
        pos = m.end()
    return tokens


def evaluate(src: str, env: dict):
    tokens = tokenize(src)
    pos = 0

    def peek():
        return tokens[pos][1] if pos < len(tokens) else None

    def take(expected=None):
        nonlocal pos
        if pos >= len(tokens):
            raise Unsupported(f"式が途中で終わっています: {src!r}")
        tok = tokens[pos]
        if expected is not None and tok[1] != expected:
            raise Unsupported(f"{expected!r} が必要です: {src!r}")
        pos += 1
        return tok

    def ternary():
        cond = logic_or()
        if peek() == "?":
            take("?")
            a = ternary()
            take(":")
            b = ternary()
            return a if truthy(cond) else b
        return cond

    def truthy(v):
        return not (v is None or v is False or v == 0 or v == "")

    def logic_or():
        v = logic_and()
        while peek() == "||":
            take()
            r = logic_and()
            v = v if truthy(v) else r
        return v

    def logic_and():
        v = equality()
        while peek() == "&&":
            take()
            r = equality()
            v = r if truthy(v) else v
        return v

    def equality():
        v = comparison()
        while peek() in ("===", "!==", "==", "!="):
            op = take()[1]
            r = comparison()
            v = (v == r) if op in ("===", "==") else (v != r)
        return v

    def comparison():
        v = additive()
        while peek() in ("<", ">", "<=", ">="):
            op = take()[1]
            r = additive()
            v = {"<": v < r, ">": v > r, "<=": v <= r, ">=": v >= r}[op]
        return v

    def additive():
        v = multiplicative()
        while peek() in ("+", "-"):
            op = take()[1]
            r = multiplicative()
            if op == "+" and (isinstance(v, str) or isinstance(r, str)):
                v = js_str(v) + js_str(r)
            else:
                v = v + r if op == "+" else v - r
        return v

    def multiplicative():
        v = unary()
        while peek() in ("*", "/", "%"):
            op = take()[1]
            r = unary()
            v = v * r if op == "*" else (v / r if op == "/" else v % r)
        return v

    def unary():
        if peek() == "-":
            take()
            return -unary()
        if peek() == "+":
            take()
            return unary()
        if peek() == "!":
            take()
            return not truthy(unary())
        return postfix()

    def postfix():
        v = primary()
        while peek() in ("[", "."):
            if take()[1] == "[":
                idx = ternary()
                take("]")
                v = v[int(idx)] if isinstance(v, (list, str)) else v[idx]
            else:
                name = take()[1]
                if name != "length":
                    raise Unsupported(f"未対応のプロパティ .{name}: {src!r}")
                v = len(v)
        return v

    def primary():
        kind, val = take()
        if kind == "num":
            return float(val) if "." in val else int(val)
        if kind == "str":
            return json.loads('"' + val[1:-1].replace('"', '\\"') + '"') if val[0] == "'" else json.loads(val)
        if kind == "tpl":
            body = val[1:-1]
            out, i = [], 0
            while i < len(body):
                if body.startswith("${", i):
                    expr, end = read_brace(body, i + 1)
                    out.append(js_str(evaluate(expr, env)))
                    i = end
                else:
                    out.append(body[i])
                    i += 1
            return "".join(out)
        if kind == "id":
            if val in ("true", "false"):
                return val == "true"
            if val == "null":
                return None
            if val not in env:
                raise Unsupported(f"未定義の名前 {val}: {src!r}")
            return env[val]
        if val == "(":
            v = ternary()
            take(")")
            return v
        if val == "[":
            items = []
            while peek() != "]":
                items.append(ternary())
                if peek() == ",":
                    take(",")
            take("]")
            return items
        raise Unsupported(f"未対応の構文 {val!r}: {src!r}")

    result = ternary()
    if pos != len(tokens):
        raise Unsupported(f"余分なトークンがあります: {src!r}")
    return result


# --------------------------------------------------------- template expansion

def read_brace(s: str, i: int) -> tuple[str, int]:
    """s[i] == '{'。対応する '}' までの中身と、その直後の位置を返す。"""
    depth, quote, j = 0, None, i
    while j < len(s):
        c = s[j]
        if quote:
            if c == "\\":
                j += 2
                continue
            if quote == "`" and s.startswith("${", j):
                depth += 1
                j += 2
                continue
            if c == quote:
                quote = None
            elif quote == "`" and c == "}" and depth > 1:
                depth -= 1
        elif c in "\"'`":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise Unsupported("波括弧が閉じていません")


def parse_template(src: str):
    """テンプレートを木にする。要素: str | ('expr', e, in_attr) | ('each', ...) | ('if', ...)"""
    root: list = []
    stack: list = [("root", root)]
    lit = []
    i = 0

    def flush():
        if lit:
            stack[-1][1].append("".join(lit))
            lit.clear()

    while i < len(src):
        if src[i] != "{":
            lit.append(src[i])
            i += 1
            continue
        body, i = read_brace(src, i)
        t = body.strip()
        m = re.match(r"#each\s+([\s\S]+?)\s+as\s+(\w+)(?:\s*,\s*(\w+))?$", t)
        if m:
            flush()
            node = ["each", m.group(1), m.group(2), m.group(3), []]
            stack[-1][1].append(node)
            stack.append(("each", node[4]))
        elif t.startswith("#if "):
            flush()
            node = ["if", [(t[4:], [])]]
            stack[-1][1].append(node)
            stack.append(("if", node[1][0][1], node))
        elif t.startswith(":else"):
            flush()
            frame = stack.pop()
            if frame[0] != "if":
                raise Unsupported("{:else} の位置が不正です")
            cond = t[len(":else"):].strip()
            cond = cond[3:].strip() if cond.startswith("if ") else "true"
            branch = (cond, [])
            frame[2][1].append(branch)
            stack.append(("if", branch[1], frame[2]))
        elif t in ("/each", "/if"):
            flush()
            frame = stack.pop()
            if frame[0] != t[1:]:
                raise Unsupported(f"{{{t}}} の対応が取れていません")
        else:
            in_attr = "".join(lit).endswith("=")
            flush()
            stack[-1][1].append(("expr", t, in_attr))
    flush()
    if len(stack) != 1:
        raise Unsupported("{#each}/{#if} が閉じていません")
    return root


def xml_escape(s: str, attr: bool) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if attr else s


def render_template(nodes, env: dict) -> str:
    out = []
    for n in nodes:
        if isinstance(n, str):
            out.append(n)
        elif n[0] == "expr":
            v = js_str(evaluate(n[1], env))
            out.append('"' + xml_escape(v, True) + '"' if n[2] else xml_escape(v, False))
        elif n[0] == "each":
            _, arr, var, idx, body = n
            for k, item in enumerate(evaluate(arr, env)):
                child = dict(env, **{var: item})
                if idx:
                    child[idx] = k
                out.append(render_template(body, child))
        elif n[0] == "if":
            for cond, body in n[1]:
                if evaluate(cond, env) not in (None, False, 0, ""):
                    out.append(render_template(body, env))
                    break
    return "".join(out)


def hex_blend(color: str, alpha: float) -> str | None:
    m = re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", color)
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[k:k + 2], 16) for k in (0, 2, 4)]
    return "#" + "".join(f"{round(c * alpha + 255 * (1 - alpha)):02x}" for c in rgb)


def normalize_svg(svg: str) -> str:
    """JSX風属性名と半透明指定を、ImageMagickが描けるSVGへ寄せる。"""

    def fix_tag(m):
        tag, attrs, slash = m.group(1), m.group(2), m.group(3)
        attrs = re.sub(
            r"(\s)([a-z]+[A-Z][A-Za-z]*)=",
            lambda a: a.group(0) if a.group(2) in SVG_CAMEL_ATTRS
            else a.group(1) + re.sub(r"[A-Z]", lambda c: "-" + c.group(0).lower(), a.group(2)) + "=",
            attrs,
        )
        attrs = attrs.replace(" className=", " class=")
        attrs = attrs.replace("currentColor", TEXT_COLOR)
        # ImageMagick内蔵描画は fill-opacity/stroke-opacity/opacity を無視するため白地で事前合成する
        get = lambda name: re.search(rf'\s{name}="([^"]*)"', attrs)
        opacity = get("opacity")
        for paint in ("fill", "stroke"):
            color, own = get(paint), get(f"{paint}-opacity")
            alpha = float(own.group(1)) if own else 1.0
            if opacity:
                alpha *= float(opacity.group(1))
            if color and alpha < 1.0:
                blended = hex_blend(color.group(1), alpha)
                if blended:
                    attrs = attrs.replace(color.group(0), f' {paint}="{blended}"')
                    if own:
                        attrs = attrs.replace(own.group(0), "")
        paints = [get(p).group(1) for p in ("fill", "stroke") if get(p)]
        if opacity and paints and all(c == "none" or hex_blend(c, 1) for c in paints):
            attrs = attrs.replace(opacity.group(0), "")
        return f"<{tag}{attrs}{slash}>"

    svg = re.sub(r"<([A-Za-z][\w:-]*)((?:\s[^<>]*?)?)(/?)>", fix_tag, svg)

    def fix_root(m):
        attrs = m.group(1)
        vb = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)"', attrs)
        attrs = re.sub(r'\s(width|height|xmlns)="[^"]*"', "", attrs)
        extra = ' xmlns="http://www.w3.org/2000/svg"'
        if vb:
            w, h = float(vb.group(1)), float(vb.group(2))
            extra += f' width="{w * 2:g}" height="{h * 2:g}"'
        if "font-family=" not in attrs:
            extra += f' font-family="{FONT_FAMILY}"'
        return f"<svg{extra}{attrs}>"

    return re.sub(r"<svg((?:\s[^<>]*)?)>", fix_root, svg, count=1).strip() + "\n"


def expand_svg(template: str) -> str:
    return normalize_svg(render_template(parse_template(template), {}))


# ------------------------------------------------------------ message text

def strip_utm(url: str) -> str:
    url = re.sub(r"([?&])utm_source=chatgpt\.com&?", r"\1", url)
    return re.sub(r"[?&]$", "", url)


def collect_refs(meta) -> dict[str, tuple[str, str]]:
    refs: dict[str, tuple[str, str]] = {}
    stack = [meta]
    while stack:
        x = stack.pop()
        if isinstance(x, dict):
            if isinstance(x.get("ref_id"), str) and isinstance(x.get("url"), str):
                refs[x["ref_id"]] = (x.get("title") or x["url"], strip_utm(x["url"]))
            stack.extend(x.values())
        elif isinstance(x, list):
            stack.extend(x)
    return refs


def source_links(pairs) -> str:
    return " （出典：" + "、".join(f"[{t}]({u})" for t, u in pairs) + "）"


def apply_citations(text: str, meta: dict) -> str:
    refs = collect_refs(meta)

    def cite(m):
        ids = re.findall(r'"([^"]+)"', m.group(1))
        pairs = [refs[i] for i in ids if i in refs]
        missing = [i for i in ids if i not in refs]
        if missing:
            log(f"warning: citation source not found: {', '.join(missing)}")
        return source_links(pairs) if pairs else ""

    text = re.sub(r"<Cite\s+refs=\{\[(.*?)\]\}\s*/>", cite, text)
    for ref in meta.get("content_references") or []:
        matched = ref.get("matched_text") or ""
        if not matched or matched not in text:
            continue
        items = [i for i in ref.get("items") or [] if isinstance(i, dict) and i.get("url")]
        if items:
            text = text.replace(matched, source_links((i.get("title") or i["url"], strip_utm(i["url"])) for i in items))
        elif ref.get("alt") is not None:
            text = text.replace(matched, ref["alt"])
    return text


def find_blocks(text: str):
    """行頭から始まるUI部品ブロック(<card>, <grid>等)の (開始, 終了, タグ) を列挙する。"""
    pattern = re.compile(r"^<(" + "|".join(BLOCK_TAGS) + r")\b", re.M)
    pos = 0
    while True:
        m = pattern.search(text, pos)
        if not m:
            return
        tag = m.group(1)
        depth, j = 0, m.start()
        tag_re = re.compile(rf"<(/?){tag}\b[^>]*?(/?)>")
        for t in tag_re.finditer(text, m.start()):
            if t.group(1):
                depth -= 1
            elif not t.group(2):
                depth += 1
            j = t.end()
            if depth == 0:
                break
        else:
            raise ValueError(f"<{tag}> が閉じていません")
        yield m.start(), j, tag
        pos = j


class Converter:
    def __init__(self):
        self.figures: list[tuple[str, str]] = []  # (name, svg)
        self.components: list[str] = []

    def add_component(self, raw: str) -> str:
        self.components.append(raw)
        n = len(self.components)
        return f"TODO: component{n}.png\n\n```genui\n{raw.strip()}\n```"

    def convert_block(self, raw: str) -> str:
        svgs = re.findall(r"<svg\b.*?</svg>", raw, re.S)
        rest = re.sub(r"<svg\b.*?</svg>", "", raw, flags=re.S)
        captions = re.findall(r"<caption>(.*?)</caption>", rest, re.S)
        residue = re.sub(r"<caption>.*?</caption>|</?card\b[^>]*>|<divider\s*/>", "", rest, flags=re.S)
        if not svgs or residue.strip():
            return self.add_component(raw)
        try:
            expanded = [expand_svg(s) for s in svgs]
        except (Unsupported, ArithmeticError, IndexError, KeyError, TypeError) as exc:
            log(f"warning: SVG template not expanded ({exc}); kept as component")
            return self.add_component(raw)
        out = []
        for svg in expanded:
            name = f"figure{len(self.figures) + 1}"
            self.figures.append((name, svg))
            out.append(f"![図{len(self.figures)}]({name}.png)")
        out.extend(f"*{c.strip()}*" for c in captions)
        return "\n\n".join(out)

    def convert_text(self, text: str) -> str:
        out, pos = [], 0
        for start, end, _tag in list(find_blocks(text)):
            between = text[pos:start]
            out.append("\n\n" if pos and between == "\n" else between)  # 連続ブロックを段落として分ける
            out.append(self.convert_block(text[start:end]))
            pos = end
        out.append(text[pos:])
        return "".join(out)


def message_text(msg: dict) -> str:
    parts = []
    for p in msg["content"].get("parts") or []:
        if isinstance(p, str):
            parts.append(p)
        elif isinstance(p, dict):
            kind = p.get("content_type", "unknown")
            parts.append(f"\n\nTODO: {kind}（共有ページからは取得できない添付）\n\n")
    return "".join(parts)


def visible_messages(conv: dict) -> list[dict]:
    result = []
    for node in conv["linear_conversation"]:
        msg = node.get("message")
        if not msg:
            continue
        meta = msg.get("metadata") or {}
        if msg["author"]["role"] not in ("user", "assistant"):
            continue
        if meta.get("is_visually_hidden_from_conversation"):
            continue
        if msg["content"].get("content_type") not in ("text", "multimodal_text"):
            continue
        if msg.get("recipient", "all") != "all":
            continue
        if not message_text(msg).strip():
            continue
        result.append(msg)
    return result


def local_time(ts: float) -> datetime.datetime:
    return datetime.datetime.fromtimestamp(ts).astimezone()


def header_time(ts: float) -> str:
    t = local_time(ts)
    return f"{t.month}/{t.day}/{t.year} {t.hour}:{t:%M:%S}"


def message_time(ts: float) -> str:
    t = local_time(ts)
    return f"{t.year}/{t.month}/{t.day} {t.hour}:{t:%M:%S}"


def build_markdown(conv: dict, conv_obj: Converter) -> str:
    share_id = conv.get("conversation_id") or ""
    link = f"https://chatgpt.com/share/{share_id}" if share_id else ""
    lines = [f"# {conv.get('title') or 'Untitled'}", ""]
    if conv.get("create_time"):
        lines.append(f"**Created:** {header_time(conv['create_time'])}  ")
    if conv.get("update_time"):
        lines.append(f"**Updated:** {header_time(conv['update_time'])}  ")
    if link:
        lines.append(f"**Link:** [{link}]({link})  ")
    lines.append("")
    for msg in visible_messages(conv):
        role = msg["author"]["role"]
        stamp = message_time(msg["create_time"]) if msg.get("create_time") else ""
        text = message_text(msg)
        if role == "assistant":
            text = conv_obj.convert_text(apply_citations(text, msg.get("metadata") or {}))
            model = (msg.get("metadata") or {}).get("model_slug")
            stamp = f"{stamp} · {model}" if model else stamp
        lines += ["## Prompt:" if role == "user" else "## Response:", stamp, "", text.rstrip(), ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------- main

def main(argv: list[str]) -> int:
    out_dir = Path(argv[0])
    dry_run = "--dry-run" in argv[1:]
    confirm = "--confirm" in argv[1:]
    try:
        conv = parse_share_input(sys.stdin.read())
        conv_obj = Converter()
        md = build_markdown(conv, conv_obj)
    except (ValueError, KeyError, json.JSONDecodeError) as exc:
        log(f"error: {exc}")
        log("Next: 入力が chatgpt_share_fetch.sh の出力(共有ページHTML)か確認してください。"
            "ページ形式が変わった場合はこのツールの修正が必要です")
        return 1

    n_msgs = md.count("\n## Prompt:") + md.count("\n## Response:")
    log(f"input: stdin (share page of '{conv.get('title')}', conversation_id={conv.get('conversation_id')})")
    log(f"output: {out_dir}/source.md ({n_msgs} messages)")
    for name, _ in conv_obj.figures:
        log(f"output: {out_dir}/{name}.svg, {name}.png")
    log(f"output: {out_dir}/_conversation.json")
    if conv_obj.components:
        log(f"note: {len(conv_obj.components)} non-SVG UI component(s) kept as 'TODO: componentN.png' + genui block")
    if dry_run:
        log("(dry-run: 何も書き込みません)")
        return 0
    if confirm:
        with open("/dev/tty") as tty:
            print("上記のとおり作成しますか？ [y/N] ", end="", file=sys.stderr, flush=True)
            if tty.readline().strip() not in ("y", "Y"):
                log("Aborted.")
                return 1

    out_dir.mkdir(parents=True, exist_ok=False)
    written = []
    for name, svg in conv_obj.figures:
        svg_path, png_path = out_dir / f"{name}.svg", out_dir / f"{name}.png"
        svg_path.write_text(svg, encoding="utf-8")
        if re.search(r"\smarker-(start|mid|end)=", svg):
            log(f"warning: {svg_path.name} uses markers; ImageMagick does not draw them (arrowheads may be missing in PNG)")
        proc = subprocess.run(["convert", "-background", "white", str(svg_path), str(png_path)],
                              capture_output=True, text=True)
        if proc.returncode != 0 or not png_path.exists():
            log(f"error: PNG conversion failed for {svg_path}: {proc.stderr.strip()}")
            log(f"Next: {svg_path} を確認し、{out_dir} を削除してから再実行してください")
            return 1
        written += [svg_path, png_path]
    (out_dir / "source.md").write_text(md, encoding="utf-8")
    (out_dir / "_conversation.json").write_text(json.dumps(conv, ensure_ascii=False, indent=1), encoding="utf-8")
    written += [out_dir / "source.md", out_dir / "_conversation.json"]
    for p in written:
        print(p)
    log(f"done: {len(written)} files")
    if conv_obj.components:
        log("Next: source.md の 'TODO: componentN.png' を、直後の genui ブロックを参考に図へ描き直してください")
    else:
        log("Next: PNGを目視確認してください。記事化する場合は instructions_to_ai_agent.md の手順へ進んでください")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    sys.exit(main(sys.argv[1:]))
