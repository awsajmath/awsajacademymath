"""S18 standing rule (Tim, 11 Dec): when a problem is re-printed and a number sentence wraps onto 2 lines with room, its
lines get clear space (line-height 2.1, as on g5-numbers-to-1000000 p5). Not a site-wide redo: run it on the pages a job
re-prints, after the render.

    python3 lessons/_kit/wrap_space.py PORT lessons/<slug>/sheet.html lessons/<slug>/extra.html ...
        (a static server on PORT at the repo root) finds the wrapped number sentences with wrap_space.js, gives them
        style="line-height:2.1" where the problem's box has room (nothing moves out of its cell), re-prints the PDF
        (answer_boxes.reprint) and puts the page back if the page count would change. Safe to run twice.
"""
import json, os, re, subprocess, sys
KIT = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
U_RE = re.compile(r'<span class="u[ "][^>]*>')


def apply(html, idx):
    ms = list(U_RE.finditer(html)); out, last, n = [], 0, 0
    for i in sorted(set(idx)):
        if i >= len(ms): continue
        t = ms[i].group(0)
        if 'line-height:2.1' in t: continue
        new = t.replace(' style="', ' style="line-height:2.1;', 1) if ' style="' in t else t[:-1] + ' style="line-height:2.1">'
        out.append(html[last:ms[i].start()]); out.append(new); last = ms[i].end(); n += 1
    out.append(html[last:]); return ''.join(out), n


def main(argv):
    port, files = argv[0], argv[1:]
    import answer_boxes
    res = subprocess.run(['node', os.path.join(KIT, 'wrap_space.js'), port] + files, cwd=ROOT, capture_output=True, text=True, timeout=1800)
    tot = 0
    for ln in res.stdout.splitlines():
        r = json.loads(ln); f = os.path.join(ROOT, r['file'])
        if not r['units']: continue
        h = open(f, encoding='utf-8').read(); h2, n = apply(h, r['units'])
        if not n: continue
        open(f, 'w', encoding='utf-8').write(h2)
        pdf = os.path.splitext(f)[0] + '.pdf'
        if os.path.exists(pdf):
            keep = open(pdf, 'rb').read()
            old, new = answer_boxes.reprint(f)
            if old != new:                         # the page count must not change: put the page back
                open(f, 'w', encoding='utf-8').write(h); open(pdf, 'wb').write(keep)
                print(r['file'], 'skipped (pages', old, '->', new, ')'); continue
        tot += n; print(r['file'], n, 'sentences spaced')
    print('wrap_space:', tot, 'sentences in', len(files), 'pages')


if __name__ == '__main__':
    main(sys.argv[1:])
