#!/usr/bin/env python3
"""The small lines on every printed sheet (Tim, 24 Dec): no school name, and a tiny "© 2027 Cultivating the Digital" at the bottom.

  python3 lessons/_kit/sheet_lines.py            the sheets' pages (.html) and their saved PDFs (only the ones that need it)
  python3 lessons/_kit/sheet_lines.py --check    lists what still needs it, changes nothing
  python3 lessons/_kit/sheet_lines.py FILE ...   only these

A PDF is not printed again: the name is cut out of the one text command that writes it ("Grade 2 · 2.OA.C.4 · Awsaj
Academy" keeps "Grade 2 · 2.OA.C.4"), so nothing else on the page can move; the copyright line goes in the empty strip
under the foot (on a landscape key: in the empty part of the foot). Safe to run again. Needs pymupdf.
The page's own copyright line is the CSS in COPY_CSS; a sheet printed again from its .html has it already."""
import re, subprocess, sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME = 'Awsaj Academy'
COPY = '© 2027 Cultivating the Digital'
COPY_CSS = ('<style data-copy>.page::after { content: "' + COPY + '"; position: absolute; left: 0; right: 0; bottom: 3mm; '
            'text-align: center; font: 6pt Arial, "Liberation Sans", sans-serif; color: #666; pointer-events: none; }</style>')
# old samples and reviews, never printed for a class
SKIP = ('lessons/_kit/handoff/', 'handoff/', 'preview/', 'pd/', 'lessons/pd/')   # the PD guides have their own builders
CUT = re.compile(r'\s*·\s*Awsaj\s+Academy|^\s*Awsaj\s+(?:Academy|Math)\s*·\s*|^\s*Awsaj\s+(?:Academy|Math)\s*$')
OLD = re.compile(r'Awsaj\s+(?:Academy|Math)\b')
TJ = re.compile(rb'/([^\s/\[\]<>()]+)\s+[-\d.]+\s+Tf|\[((?:\s*<[0-9A-Fa-f]*>|\s*-?[\d.]+)*)\s*\]\s*TJ|<([0-9A-Fa-f]+)>\s*Tj')


def files(ext):
    out = subprocess.check_output(['git', 'ls-files', '-z', '*' + ext], cwd=ROOT, text=True).split('\0')
    return [f for f in out if f and not f.startswith(SKIP)]


# ---------------------------------------------------------------- pages
SPAN = re.compile(r'(?:\s|&nbsp;)*(?:·|&middot;)(?:\s|&nbsp;)*Awsaj Academy(?=\s*(?:<|·|$))|(?<=>)Awsaj Academy(?:\s*·\s*(?=[^<\s])|(?=</span>))')


def is_sheet(f):
    return f.startswith('lessons/tests/') or re.search(r'/(sheet|extra)[^/]*\.html$', f) is not None or f.startswith('lessons/cards/')


def do_html(f, check):
    p = ROOT / f
    t = p.read_text(encoding='utf-8')
    n = SPAN.sub('', t)
    if 'class="page' in n and 'data-copy' not in n: n = n.replace('</head>', COPY_CSS + '</head>', 1)
    if n == t: return 2 if NAME in n else 0
    if not check: p.write_text(n, encoding='utf-8')
    return 1 if check else (0 if NAME not in n else 2)


# ---------------------------------------------------------------- PDFs
def cmap(doc, xref, memo):
    """glyph code -> text of a font, from its ToUnicode table"""
    if xref in memo: return memo[xref]
    out = {}
    k, v = doc.xref_get_key(xref, 'ToUnicode')
    if k == 'xref':
        s = doc.xref_stream(int(v.split()[0])).decode('latin1')
        u = lambda h: bytes.fromhex(h).decode('utf-16-be', 'replace')
        for b in re.findall(r'beginbfchar(.*?)endbfchar', s, re.S):
            for a, c in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', b): out[int(a, 16)] = u(c)
        for b in re.findall(r'beginbfrange(.*?)endbfrange', s, re.S):
            for a, z, c in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', b):
                for i in range(int(a, 16), int(z, 16) + 1): out[i] = u('%04x' % (int(c, 16) + i - int(a, 16)))
    memo[xref] = out
    return out


def widths(doc, xref):
    """glyph code -> width (thousandths of the letter size) of a font"""
    k, v = doc.xref_get_key(xref, 'DescendantFonts')
    m = re.search(r'(\d+) 0 R', doc.xref_object(int(v.split()[0])) if k == 'xref' else v)
    if not m: return {}
    k, w = doc.xref_get_key(int(m.group(1)), 'W')
    if k == 'xref': w = doc.xref_object(int(w.split()[0]))
    out, tk, i = {}, re.findall(r'\[|\]|-?[\d.]+', (w or '').strip()[1:-1]), 0
    while i < len(tk):
        a = int(tk[i])
        if tk[i + 1] == '[':
            i += 2
            while tk[i] != ']': out[a] = float(tk[i]); a += 1; i += 1
            i += 1
        else:
            for c in range(a, int(tk[i + 1]) + 1): out[c] = float(tk[i + 2])
            i += 3
    return out


TM = re.compile(rb'(1 0 0 -1 )(-?[\d.]+)( (-?[\d.]+) Tm)')


def middle(block, x0, full, left, page):
    """the small line under a title sits in the middle of the page: what is left of it goes back to the middle"""
    m = TM.search(block)
    if not m or not left: return block
    w, h = page
    if float(m.group(4)) > .5 * h or abs(float(m.group(2)) + x0 + full / 2 - w / 2) > 3: return block
    return block[:m.start(2)] + b'%.4f' % (float(m.group(2)) + (full - left) / 2) + block[m.end(2):]


def cut_stream(s, fonts, wid, page):
    """the stream without the name; None when it is not there"""
    hit, font, moves = False, None, []

    def sub(m):
        nonlocal hit, font
        if m.group(1): font = m.group(1).decode('latin1'); return m.group(0)
        cm = fonts.get(font)
        if not cm: return m.group(0)
        arr = m.group(2) is not None
        body = m.group(2) if arr else b'<' + m.group(3) + b'>'
        atoms = []   # (raw, text): one per glyph or number
        for x in re.findall(rb'<[0-9A-Fa-f]*>|-?[\d.]+', body):
            if x[:1] == b'<':
                h = x[1:-1]
                for i in range(0, len(h), 4): atoms.append((b'<' + h[i:i + 4] + b'>', cm.get(int(h[i:i + 4], 16), '')))
            else: atoms.append((x, ''))
        text = ''.join(a[1] for a in atoms)
        if 'Awsaj' not in text: return m.group(0)
        r = CUT.search(text)
        if not r: return m.group(0)
        hit = True
        at, keep, full, left = 0, [], 0, 0
        for raw, c in atoms:
            d = wid[font].get(int(raw[1:-1], 16), 0) if raw[:1] == b'<' else -float(raw)
            full += d
            if not (r.start() <= at < r.end()): keep.append(raw); left += d
            at += len(c)
        moves.append((m.start(), full / 1000, left / 1000))
        return b'[' + b''.join(keep) + b'] TJ'
    n = TJ.sub(sub, s)
    # each line that lost the name, back to the middle when it was there (matched by its place in the unchanged stream)
    if moves:
        out, at, k = b'', 0, 0
        for old, new in zip(re.finditer(rb'\bBT\b.*?\bET\b', s, re.S), re.finditer(rb'\bBT\b.*?\bET\b', n, re.S)):
            b = new.group(0)
            z = re.search(rb'([-\d.]+)\s+Tf', b)
            for p, f, l in moves:
                if old.start() <= p < old.end() and z: b = middle(b, 0, f * float(z.group(1)), l * float(z.group(1)), page)
            out += n[at:new.start()] + b
            at = new.end()
        n = out + n[at:]

    # Chromium writes one letter at a time ("<0024> Tj 8.0 0 Td <0057> Tj"): the letters go, the moves stay
    def run(m):
        nonlocal hit
        f = re.search(rb'/([^\s/]+)\s+[-\d.]+\s+Tf', m.group(0))
        cm = fonts.get(f.group(1).decode('latin1')) if f else None
        if not cm: return m.group(0)
        L = list(re.finditer(rb'<([0-9A-Fa-f]{4})>\s*Tj', m.group(0)))
        r = CUT.search(''.join(cm.get(int(x.group(1), 16), '?')[:1] or '?' for x in L))
        if not r: return m.group(0)
        hit, out, at = True, b'', 0
        size, W = float(re.search(rb'([-\d.]+)\s+Tf', m.group(0)).group(1)) / 1000, wid[f.group(1).decode('latin1')]
        w = [W.get(int(x.group(1), 16), 0) * size for x in L]
        for i, x in enumerate(L):
            out += m.group(0)[at:x.start()] + (b'' if r.start() <= i < r.end() else x.group(0))
            at = x.end()
        return middle(out + m.group(0)[at:], 0, sum(w), sum(v for i, v in enumerate(w) if not (r.start() <= i < r.end())), page)
    n = re.sub(rb'\bBT\b.*?\bET\b', run, n, flags=re.S)
    return n if hit else None


def do_pdf(f, check):
    import pymupdf
    p = ROOT / f
    d = pymupdf.open(p)
    texts = [g.get_text() for g in d]
    has = [i for i, x in enumerate(texts) if OLD.search(x)]
    bare = [i for i, x in enumerate(texts) if x.strip() and COPY not in x]   # a page of pictures only (cards to cut out) stays clean
    if not has and not bare: return 0
    if check: return 1
    memo, wmemo, seen = {}, {}, set()
    for i in has:
        g = d[i]
        fonts = {x[4]: cmap(d, x[0], memo) for x in g.get_fonts(full=True)}
        for x in g.get_fonts(full=True):
            if fonts.get(x[4]) and x[0] not in wmemo: wmemo[x[0]] = widths(d, x[0])
        wid = {x[4]: wmemo.get(x[0], {}) for x in g.get_fonts(full=True)}
        for xr in g.get_contents() + [x[0] for x in g.get_xobjects()]:
            if xr in seen: continue
            n = cut_stream(d.xref_stream(xr), fonts, wid, (g.rect.width / .75, g.rect.height / .75))
            if n is not None: d.update_stream(xr, n); seen.add(xr)
    for i in bare: stamp(pymupdf, d[i])
    data = d.tobytes(garbage=1, deflate=True, use_objstms=1)
    left = any(OLD.search(g.get_text()) for g in pymupdf.open(stream=data))
    p.write_bytes(data)
    return 2 if left else 0


def stamp(pymupdf, g):
    """the copyright line, tiny, in the empty strip under the foot; no room there: in the gap of the foot's own line"""
    W, H, size = g.rect.width, g.rect.height, 6
    w = pymupdf.get_text_length(COPY, 'helv', size)
    low = [pymupdf.Rect(l['bbox']) for b in g.get_text('dict')['blocks'] for l in b.get('lines', []) if l['bbox'][3] > H - 40]
    low += [r for x in g.get_drawings() for r in [x['rect']] if r.y1 > H - 40 and r.height < H * .5 and r.width < W * .97]
    for y in (H - 12, H - 7.5, H - 17, H - 24):
        row = [r for r in low if r.y1 > y - size and r.y0 < y + 2]
        for x in ((W - w) / 2, W * .62 - w / 2, W * .38 - w / 2):
            if not any(r.x0 < x + w + 4 and r.x1 > x - 4 for r in row):
                return g.insert_text((x, y), COPY, fontsize=size, fontname='helv', color=(.4, .4, .4))
    return g.insert_text(((W - w) / 2, H - 4), COPY, fontsize=size, fontname='helv', color=(.4, .4, .4))


def one(a):
    f, check = a
    try: return f, (do_pdf if f.endswith('.pdf') else do_html)(f, check)
    except Exception as e: return f, 'ERR ' + str(e)[:80]


def main():
    check = '--check' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('-')]
    todo = only or [f for f in files('.html') if is_sheet(f)] + files('.pdf')
    with Pool(4) as P: r = [x for x in P.imap_unordered(one, [(f, check) for f in todo], 20) if x[1]]
    for f, w in sorted(r)[:40]: print(f, {1: 'needs its lines', 2: 'still has the name'}.get(w, w))
    print(f'{len(todo)} sheets, {len(r)} to fix')
    return 1 if r else 0


if __name__ == '__main__': sys.exit(main())
