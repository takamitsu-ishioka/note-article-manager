"""Check a ChatGPT page saved with the browser ("Web page, complete") before
it becomes article material. Not run directly: chatgpt_saved_page_check.sh
checks the arguments and calls this.

Each check is one record: check, status (ok|ng|info), detail. Secrets are
counted, never printed. Exit 0 when nothing is ng, 2 otherwise.
"""

import json
import os
import re
import sys

BASENAME = "chatgpt_saved_page_check.sh"

# Credentials a logged-in ChatGPT page embeds. Values are never printed.
CREDENTIAL_PATTERNS = [
    ("accessToken", re.compile(rb'"accessToken"\s*:\s*"[^"]')),
    ("session_cookie_name", re.compile(rb"__Secure-next-auth")),
    ("user_id", re.compile(rb"\buser-[A-Za-z0-9]{20,}")),
    # "email":"<address>"; the logged-out page has "email":"あなたのメールアドレス" (a label)
    ("email_value", re.compile(rb'"email"\s*:\s*"[^"@\s]+@[^"\s]+"')),
]
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")


def log(msg):
    print("%s: %s" % (BASENAME, msg), file=sys.stderr)


def main():
    saved_dir, fmt = sys.argv[1], sys.argv[2]
    htmls = sorted(f for f in os.listdir(saved_dir)
                   if f.lower().endswith(".html") and os.path.isfile(os.path.join(saved_dir, f)))
    records = []

    def add(check, status, detail):
        records.append({"check": check, "status": status, "detail": detail})

    if len(htmls) != 1:
        add("html_file", "ng", "expected exactly 1 .html directly in the folder, found %d" % len(htmls))
    else:
        add("html_file", "ok", htmls[0])

    # credentials: every file in the folder, the _files folder included
    hits = {name: [] for name, _ in CREDENTIAL_PATTERNS}
    for root, _, files in os.walk(saved_dir):
        for f in files:
            path = os.path.join(root, f)
            with open(path, "rb") as fh:
                data = fh.read()
            for name, pat in CREDENTIAL_PATTERNS:
                n = len(pat.findall(data))
                if n:
                    hits[name].append("%s(%d)" % (os.path.relpath(path, saved_dir), n))
    found = {k: v for k, v in hits.items() if v}
    if found:
        add("credentials", "ng", "; ".join("%s in %s" % (k, ", ".join(v)) for k, v in found.items()))
    else:
        add("credentials", "ok", "none of " + ", ".join(hits))

    if len(htmls) == 1:
        with open(os.path.join(saved_dir, htmls[0]), encoding="utf-8", errors="replace") as fh:
            text = fh.read()

        states = sorted(set(re.findall(r'"authStatus"\s*:\s*"([a-z_]+)"', text)))
        if "logged_in" in states:
            add("login_state", "ng", "authStatus logged_in: saved while signed in")
        else:
            add("login_state", "ok", "authStatus " + (",".join(states) if states else "absent"))

        blobs = len(re.findall(r'<img\b[^>]*\bsrc="blob:', text))
        saved = sorted(f for f in os.listdir(saved_dir) if f.lower().endswith(IMAGE_EXT))
        if blobs > len(saved):
            add("images", "ng", "%d blob: image(s) in the page, %d image file(s) saved next to it; save %d more with the download button"
                % (blobs, len(saved), blobs - len(saved)))
        else:
            add("images", "ok", "%d blob: image(s), %d saved: %s" % (blobs, len(saved), ", ".join(saved) or "-"))

        add("turns_keyed", "info", "%d data-turn-key (logged-in page markup)" % len(re.findall(r"data-turn-key", text)))
        add("turns_virtualized", "info", "%d data-virtualized-turn (turns left out of the saved HTML)"
            % len(re.findall(r"data-virtualized-turn", text)))

    if fmt == "json":
        print(json.dumps(records, ensure_ascii=False, indent=1))
    else:
        for r in records:
            print("%s\t%s\t%s" % (r["check"], r["status"], r["detail"]))

    ng = [r["check"] for r in records if r["status"] == "ng"]
    if ng:
        log("ng: " + ", ".join(ng))
        log("Next: credentials/login_state が ng なら、フォルダーを消してシークレットウィンドウで保存し直す。"
            "images が ng なら、足りない画像を ↓ ボタンで同じフォルダーへ保存して再実行する")
        sys.exit(2)
    log("all ok")
    log("Next: 会話が最後まで入っているかを目で確かめてから、記事の材料にする")


if __name__ == "__main__":
    main()
