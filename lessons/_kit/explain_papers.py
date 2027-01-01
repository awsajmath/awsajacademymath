"""The sentence start of an "explain" problem on the printed pages too (Tim, 25 Dec: "student papers get the same box").
Same words as the slide (player/explain_starts.json): "I know because" and an empty box to write in. Pre-K and Kindergarten say it,
so they get the sentence with a line. Nothing is written for a problem that is only on the slides, or for We Do 1 (Talk first
asks "I think ___ is right because ___" there).

    python3 explain_papers.py                  writes sheet.html and extra.html, prints the pages it changed
    python3 explain_papers.py --check          exit 1 if a printed problem has no start, or another one than its slide
    python3 explain_papers.py [--small|--line] slug/sheet@youdo-6 ...    a crowded page: the box beside the words, or only a line
Safe to run again (a start that is there keeps its size). Then, for the changed pages: reprint_text.py --remap, look at the PDF, add_keys.py,
publish.py --write. WeasyPrint prints them: blocks and a table, no flex.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explain_starts as X, extra_new as XN, students_say as SS, talk_first as TF

OLD = re.compile(r'<div class="why( small| line| say)?" style=.*?<!--/why--></div>', re.S)
# no room on the page: prime numbers has 3 lines that are the whole reason already; reasoning tasks is the teacher's own problem
SKIP = {('g4-prime-numbers', 'wedo-2'), ('g5-reasoning-tasks', 'ido-2')}
nz = lambda h: re.sub(r'[^0-9A-Za-z]', '', X.words(h))
FONT = "font:400 13pt/1.3 Andika,sans-serif"


def block(start, size, wide=180):
    """wide: how many mm the problem has. The box stands beside the words only when at least 45 mm are left for it"""
    s = TF.esc(start); beside = wide - len(X.words(s)) * 2.2 >= 45
    if size == 'say':
        return f'<div class="why say" style="margin:1.5mm 1.5mm .5mm;text-align:center;{FONT}">Say: “{s} <span style="display:inline-block;width:42mm;border-bottom:.35mm solid #333">&#160;</span>”<!--/why--></div>'
    if size and beside:
        box = 'border:.5mm solid #111;height:9mm;background:#fff' if size == 'small' else 'border:0;border-bottom:.35mm solid #333;height:7mm'
        return (f'<div class="why {size}" style="margin:{"1mm 1.5mm .5mm" if size == "small" else "0 1.5mm"};text-align:left"><table style="width:100%;border-collapse:collapse"><tr>'
                f'<td style="width:1%;white-space:nowrap;padding:0 2mm 0 0;border:0;vertical-align:{"middle" if size == "small" else "bottom"};font:400 12pt/1.15 Andika,sans-serif">{s}</td>'
                f'<td style="{box}">&#160;</td></tr></table><!--/why--></div>')
    p = {'': 'margin:.5mm 0 0;border:.5mm solid #111;border-radius:2mm;height:12mm', 'small': 'margin:.3mm 0 0;border:.5mm solid #111;border-radius:2mm;height:9mm', 'line': 'margin:0;border-bottom:.35mm solid #333;height:6.5mm'}[size]
    return (f'<div class="why{" " + size if size else ""}" style="margin:{"1.5mm" if not size else ".5mm"} 1.5mm .5mm;text-align:left;{FONT if not size else "font:400 12pt/1.2 Andika,sans-serif"}">{s}'
            f'<p style="{p};background:#fff"></p><!--/why--></div>')


def put(cell, start, size):
    """the problem's box with its start: in place of its empty writing lines, above the free space at its foot"""
    cell = OLD.sub('', cell); a, kids, z = TF.parts(cell); cls = re.search(r'class="([^"]*)"', a)[1].split()
    b = block(start, size, 72 if 'mstep' in cls else 176 if 'full' in cls else 84)
    kids = [k for k in kids if not k.startswith('<div class="wline"')]
    if ' mstep' in a and kids and kids[0].startswith('<div class="mleft"'):          # words at the left, squared paper at the right
        i, l, e = TF.parts(kids[0]); l = [k for k in l if not k.startswith('<div class="wline"')]
        return a + i + ''.join(l) + b + e + ''.join(kids[1:]) + z
    n = len(kids)
    if n and kids[-1].startswith('<div class="gapfill"'): n -= 1
    return a + ''.join(kids[:n]) + b + ''.join(kids[n:]) + z


def problems(slug, starts):
    """[(sheet or extra, problem id, start)] of the lesson's "explain" problems that are printed"""
    base = os.path.join(X.LES, slug); page = open(os.path.join(base, 'index.html'), encoding='utf-8').read()
    gp, gs = (SS.field(page, n)[2] for n in ('guideProblems', 'guideSlides'))
    secs = re.split(r'(?=<section)', page.split('id="deck"')[-1])[1:]
    papers = {n: open(f'{base}/{n}.html', encoding='utf-8').read() for n in ('sheet', 'extra') if os.path.exists(f'{base}/{n}.html')}
    out = []
    for n, a, ps in X.slides(slug):
        if 'class="talkf"' in secs[n - 1]: continue
        for q, _ in ps:
            v = starts.get(X.key(q, a))
            if not v: continue
            ids = [k for k, g in gp.items() if g['html'] in (gs[n - 1] or '')] if n - 1 < len(gs) else []; hit = []
            for name, h in papers.items():
                for i in dict.fromkeys(re.findall(r'<div data-q="([^"]+)"', h)):
                    c = XN.cell_at(h, i)
                    if c and nz(q) in nz(h[c[0]:c[1]]): hit.append((name, i))
            for name, i in [x for x in hit if x[1] in ids] or hit[:1]:
                if (slug, i) not in SKIP: out.append((name, i, v[0]))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; size = 'small' if '--small' in sys.argv else 'line' if '--line' in sys.argv else ''
    want = {a.replace('.html', '') for a in args}; bad = 0; changed = []; n = 0
    for slug, starts in json.load(open(X.DATA, encoding='utf-8')).items():
        if want and not any(w.startswith(slug + '/') for w in want): continue
        files = {}
        for name, i, start in problems(slug, starts):
            f = os.path.join(X.LES, slug, name + '.html'); h = files.get(f) or open(f, encoding='utf-8').read(); c = XN.cell_at(h, i); cell = h[c[0]:c[1]]
            if want and f'{slug}/{name}@{i}' not in want: continue
            m = OLD.search(cell); now = (m[1] or '').strip() if m else None; n += 1
            s = 'say' if re.match(r'pk-|k-', slug) else size if want else now or ''
            new = put(cell, start, s)
            if new == cell: continue
            if '--check' in sys.argv: bad += 1; print(slug, name, i, 'has no start' if not m else 'has another start'); continue
            files[f] = h[:c[0]] + new + h[c[1]:]
        for f, h in files.items(): open(f, 'w', encoding='utf-8').write(h); changed.append(f)
    if '--check' in sys.argv: print(n, 'printed "explain" problems,', bad, 'to write again'); sys.exit(1 if bad else 0)
    print(*changed, sep='\n')


if __name__ == '__main__': main()
