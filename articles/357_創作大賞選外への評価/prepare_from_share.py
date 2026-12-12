#!/usr/bin/env python3
"""Prepare article 357 from its archived ChatGPT share conversation.

Run once before rendering tables. The untouched source remains in backup/source.md.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
REF_OVERRIDE = {
    # The shared conversation attached an unrelated NAP page to this passage.
    'turn629661search11': 'https://research.vu.nl/en/publications/patent-abolition-a-real-life-historical-case-study/',
}


def reference_urls() -> dict[str, str]:
    conversation = json.loads((HERE / 'backup/conversation.json').read_text(encoding='utf-8'))
    refs = {}
    for node in conversation['linear_conversation']:
        message = node.get('message') or {}
        for group in (message.get('metadata') or {}).get('search_result_groups') or []:
            for entry in group.get('entries') or []:
                ref = entry.get('ref_id') or {}
                if ref.get('turn_index') is None:
                    continue
                key = f"turn{ref['turn_index']}{ref['ref_type']}{ref['ref_index']}"
                refs[key] = entry['url'].split('?utm_source=chatgpt.com', 1)[0]
    refs.update(REF_OVERRIDE)
    return refs


def main() -> None:
    article = HERE / 'article.md'
    subprocess.run([sys.executable, str(ROOT / 'tools/prepare_note_article.py'),
                    str(HERE / 'backup/source.md'), str(article)], check=True)
    text = article.read_text(encoding='utf-8')
    refs = reference_urls()

    def citation(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in refs:
            raise ValueError(f'Unresolved citation: {key}')
        return f'（[出典]({refs[key]})）'

    text = re.sub(r'<Cite ref="([^"]+)"\s*/>', citation, text)
    text = re.sub(r'<Entity\b[^>]*value="([^"]+)"[^>]*/>', lambda m: m.group(1), text)
    text = re.sub(r'</?WritingBlock\b[^>]*>', '', text)
    text = re.sub(r'<MemoryCite\s*/>', '', text)

    # Images are generated from the original genui blocks by render_components.py.
    text, count = re.subn(r'\n```genui\n.*?\n```', '', text, flags=re.DOTALL)
    if count != 9:
        raise ValueError(f'Expected 9 UI diagrams, found {count}')
    text = re.sub(r'^<caption>(.*?)</caption>$', r'*\1*', text, flags=re.MULTILINE)
    text, mermaid_count = re.subn(r'```mermaid\n.*?\n```', 'TODO: component10.png', text, flags=re.DOTALL)
    if mermaid_count != 1:
        raise ValueError(f'Expected one Mermaid diagram, found {mermaid_count}')
    text = re.sub(r'\n---\n\nIf you want, I can:.*\Z', '', text, flags=re.DOTALL)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = text.rstrip() + '\n\n#シン・対話篇 #創作大賞 #AI共創 #文学賞 #哲学 #DARP #特許制度\n'
    article.write_text(text, encoding='utf-8')
    print(f'Prepared {article}: 10 diagrams, {len(re.findall(r"\[出典\]", text))} resolved citations')


if __name__ == '__main__':
    main()
