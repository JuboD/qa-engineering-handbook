#!/usr/bin/env python3
"""Check relative Markdown link targets; external URLs and anchors are out of scope."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

root = Path(__file__).resolve().parents[2]
errors = []
for source in root.rglob('*.md'):
    if '.git' in source.parts:
        continue
    text = source.read_text(encoding='utf-8')
    # Ordinary inline Markdown links; this is not a complete Markdown parser.
    for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^\s)]+)(?:\s+[^)]*)?\)', text):
        url = urlsplit(target.strip('<>'))
        if url.scheme or url.netloc or not url.path:
            continue
        path = (source.parent / unquote(url.path)).resolve()
        if not path.exists():
            errors.append(f'{source.relative_to(root)}: missing {target}')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print('Local Markdown link targets exist (anchors and external links not checked).')
