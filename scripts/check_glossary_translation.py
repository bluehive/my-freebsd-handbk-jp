#!/usr/bin/env python3
"""Check the FreeBSD Glossary translation (handbook/ja/glossary.md) against its pinned source."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from check_jails_translation import markdown_blocks

ROOT = Path(__file__).resolve().parents[1]


def source_items(source):
    body = source.split('This glossary contains', 1)[1]
    body = re.sub(r'crossref:glossary\[([^\]]*)\n([^\]]*)\]', r'crossref:glossary[\1 \2]', body)
    letters = re.findall(r'^\[discrete\]\n== (\S+)$', body, re.M)
    anchors = re.findall(r'^\[\[([^\]]+)\]\]$', source, re.M)
    abbrs = re.findall(r'^([^\n\[]+)::\nSee crossref:glossary\[([^,\]]+),', body, re.M)
    empty = re.findall(r'^\[\[([^\]]+)\]\]\n[^\n]+::\n\{empty\}$', body, re.M)
    return letters, anchors, abbrs, empty


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-complete', action='store_true')
    args = parser.parse_args()
    manifest = json.loads((ROOT / 'docs/translation-glossary.json').read_text())
    errors, pending = [], []
    for entry in manifest['chapters']:
        source = (ROOT / entry['source_path']).read_text()
        if hashlib.sha256(source.encode()).hexdigest() != entry['source_sha256']:
            errors.append('source hash mismatch')
        if entry['status'] == 'pending':
            pending.append(entry['id'])
            continue
        path = ROOT / entry['translation_path']
        text = path.read_text()
        try:
            _, prose = markdown_blocks(text)
        except ValueError as error:
            errors.append(str(error))
            continue
        letters, anchors, abbrs, empty = source_items(source)
        actual = re.findall(r'^<a id="([^"]+)"></a>$', prose, re.M)
        for anchor in anchors:
            if actual.count(anchor) != 1:
                errors.append(f'anchor {anchor}: expected exactly once, found {actual.count(anchor)}')
        if [a for a in actual if a in anchors] != anchors:
            errors.append('glossary entries are missing or not in source order')
        headings = re.findall(r'^## (\S+)$', prose, re.M)
        if [h for h in headings if h in letters] != letters:
            errors.append('letter sections missing or reordered')
        for term, target in abbrs:
            if not re.search(r'^- \*\*' + re.escape(term) + r'\*\*: \[[^\]]+\]\(#' + re.escape(target) + r'\)$', prose, re.M):
                errors.append(f'abbreviation {term} -> {target} missing')
        for index, anchor in enumerate(anchors[1:], 1):
            start = prose.find(f'<a id="{anchor}"></a>')
            end = prose.find('<a id=', start + 1)
            chunk = prose[start:end if end > 0 else len(prose)]
            chunk = re.sub(r'^<a id=.*$|^\*\*[^\n]*$|^#+ .*$|^- .*$|^略語:$', '', chunk, flags=re.M)
            if not re.search(r'[\u3040-\u30ff\u3400-\u9fff]', chunk):
                errors.append(f'{anchor}: Japanese explanation missing')
        for target in re.findall(r'\]\(#([^)]+)\)', prose):
            if target not in actual:
                errors.append('Broken internal link: #' + target)
        if re.search(r'^\[\[|^\[discrete\]|^\[glossary\]|crossref:|extref:|man:\w+\[\d+\]|\{empty\}$|^\+$', prose, re.M):
            errors.append('AsciiDoc structure remains in prose')
        if any(re.search(r'[ \t]+$', line) for line in text.splitlines()):
            errors.append('Trailing whitespace')
        if not text.endswith('\n') or text.endswith('\n\n'):
            errors.append('Expected exactly one final newline')
        print(f"{entry['id']}: anchors={len(anchors)} letters={len(letters)} abbreviations={len(abbrs)} empty_in_source={len(empty)}")
    if args.require_complete and pending:
        errors.append('Incomplete: ' + ', '.join(pending))
    for error in errors:
        print('FAIL:', error)
    print('Pending:', pending)
    print('Checks source and structure; does not prove prose accuracy.')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
