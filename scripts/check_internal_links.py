#!/usr/bin/env python3
"""Check cross-references between Japanese Handbook files.

* Every relative Markdown link in handbook/ja/*.md must point to an existing file,
  and its #fragment (if any) must exist as an explicit <a id="..."></a> anchor.
* A link to the official English Handbook is allowed only when no Japanese file
  covers that chapter, or when it is the source attribution / a chapter's own original.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from check_jails_translation import markdown_blocks

ROOT = Path(__file__).resolve().parents[1]
JA = ROOT / 'handbook/ja'
# Official Handbook slug -> Japanese file in this repository.
SLUG_TO_JA = {
    'preface': '00-preface.md', 'introduction': '01-introduction.md', 'bsdinstall': '02-bsdinstall.md',
    'basics': '03-basics.md', 'ports': '04-ports.md', 'x11': '05-x11.md', 'wayland': '06-wayland.md',
    'network': '07-network.md', 'desktop': '07-desktop.md', 'multimedia': '08-multimedia.md',
    'kernelconfig': '09-kernelconfig.md', 'printing': '10-printing.md', 'linuxemu': '11-linuxemu.md',
    'wine': '12-wine.md', 'config': '13-config.md', 'boot': '14-boot.md', 'security': '15-security.md',
    'jails': '16-jails.md', 'containers': '17-containers.md', 'mac': '19-mac.md', 'audit': '20-audit.md',
    'disks': '21-disks.md', 'geom': '22-geom.md', 'zfs': '23-zfs.md', 'filesystems': '24-filesystems.md',
    'virtualization': '25-virtualization.md', 'l10n': '26-l10n.md', 'cutting-edge': '27-cutting-edge.md',
    'dtrace': '28-dtrace.md', 'usb-device-mode': '29-usb-device-mode.md', 'serialcomms': '30-serialcomms.md',
    'ppp-and-slip': '31-ppp-and-slip.md', 'mail': '32-mail.md', 'network-servers': '33-network-servers.md',
    'firewalls': '34-firewalls.md', 'advanced-networking': '35-advanced-networking.md',
    'mirrors': 'A-mirrors.md', 'bibliography': 'B-bibliography.md', 'eresources': 'C-eresources.md',
    'pgpkeys': 'D-pgpkeys.md',
}
EN_LINK = re.compile(r'https://docs\.freebsd\.org/en/books/handbook/([a-z0-9-]+)/?(?:#[^)\s]*)?')
ATTRIBUTION_LINES = 12


def anchors(path, cache={}):
    if path not in cache:
        _, prose = markdown_blocks(path.read_text())
        cache[path] = set(re.findall(r'<a id="([^"]+)"></a>', prose))
    return cache[path]


def main():
    errors, checked = [], 0
    for path in sorted(JA.glob('*.md')):
        _, prose = markdown_blocks(path.read_text())
        for number, line in enumerate(prose.splitlines(), 1):
            for target in re.findall(r'\]\(([^)\s]+)\)', line):
                if re.match(r'^[a-z][a-z0-9+.-]*:', target):
                    match = EN_LINK.fullmatch(target)
                    if not match:
                        continue
                    ja = SLUG_TO_JA.get(match[1])
                    allowed = (ja is None or ja == path.name
                               or (number <= ATTRIBUTION_LINES and 'FreeBSD Handbook（英語）' in line))
                    if not allowed:
                        errors.append(f'{path.name}: English link to translated chapter {ja}: {target}')
                    continue
                checked += 1
                filename, _, fragment = target.partition('#')
                linked = (path.parent / filename) if filename else path
                if not linked.is_file():
                    errors.append(f'{path.name}: missing linked file: {target}')
                elif fragment and fragment not in anchors(linked):
                    errors.append(f'{path.name}: missing anchor: {target}')
    for error in errors:
        print('FAIL:', error, file=sys.stderr)
    print(f'Checked {checked} relative links in handbook/ja; {len(errors)} problem(s).')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
