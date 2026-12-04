#!/usr/bin/env python3
"""One-off sweep (Tim, 4 Dec, site size): saved HTML pages carry their fonts as base64 (about 92 KB a page, 286 MB over
3,080 sheets, Extra Practice pages and assessment papers). Replace each embedded font that is byte-identical to a file
in lessons/player/fonts/ with a relative url() to that file (the same rule as render_sheet_weasy._save_html now uses).
Anything else is left alone. PDFs are not touched.

  python3 lessons/_kit/unembed_fonts.py --check        list the pages that still embed a font, and the MB to save (no writes)
  python3 lessons/_kit/unembed_fonts.py [--only DIR..]  rewrite (git-tracked .html under lessons/, or only under DIR)
  --skip LIST   (before --only) a text file of paths to leave alone: a file path, or a folder (every page under it)

Writes keep each file's own line endings (no CRLF noise). Run between merges: every sheet and assessment folder changes."""
import base64, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(ROOT, 'lessons', 'player', 'fonts')
DATA = re.compile(rb"url\((['\"]?)data:font/woff2?;base64,([A-Za-z0-9+/=]+)\1\)")


def site_fonts():
    out = {}
    for n in sorted(os.listdir(FONTS)):
        if n.endswith(('.woff', '.woff2')):
            b = open(os.path.join(FONTS, n), 'rb').read()
            out.setdefault(b, os.path.join(FONTS, n))      # the first name wins (stable)
    return out


def pages(only):
    fs = subprocess.run(['git', 'ls-files', '-z', 'lessons'], cwd=ROOT, capture_output=True, check=True).stdout.decode().split('\0')
    fs = [f for f in fs if f.endswith('.html') and not f.startswith('lessons/_kit/')]
    if only: fs = [f for f in fs if any(f.startswith(o.rstrip('/') + '/') for o in only)]
    return fs


def main(argv):
    check = '--check' in argv
    only = argv[argv.index('--only') + 1:] if '--only' in argv else []
    skip = [l.strip().rstrip('/') for l in open(argv[argv.index('--skip') + 1], encoding='utf-8') if l.strip()] if '--skip' in argv else []
    skip_f = set(skip); skip_d = tuple(x + '/' for x in skip)
    F = site_fonts()
    n_pages = n_fonts = saved = left = 0
    skipped = 0
    for f in pages(only):
        if f in skip_f or f.startswith(skip_d): skipped += 1; continue
        p = os.path.join(ROOT, f)
        b = open(p, 'rb').read()
        if b'data:font/' not in b: continue
        d = os.path.dirname(p)
        def rep(m):
            nonlocal n_fonts, saved, left
            same = F.get(base64.b64decode(m.group(2)))
            if not same: left += 1; return m.group(0)
            u = os.path.relpath(same, d).replace(os.sep, '/').encode()
            n_fonts += 1; new = b"url('" + u + b"')"; saved += len(m.group(0)) - len(new)
            return new
        nb = DATA.sub(rep, b)
        if nb == b: continue
        n_pages += 1
        if check: print('embeds a font:', f)
        else: open(p, 'wb').write(nb)
    print(f'{"to change" if check else "changed"}: {n_pages} pages, {n_fonts} fonts, {saved / 1e6:.1f} MB; '
          f'{left} embedded fonts with no site copy (left as they are); {skipped} pages skipped (--skip)')
    return 1 if check and n_pages else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
