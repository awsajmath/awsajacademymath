"""Re-print published papers after a text-only change (D0-2 "fourth", 11 Dec), in place, after S10.
For each HTML given: re-print its PDF (answer_boxes.reprint); the page count must not change and no page may overflow.
For a sheet.html: the lesson's sheetMap (where each problem sits, for the PDF view) is measured again from the
new layout; the problems must be the same list.
    python3 lessons/_kit/reprint_text.py [--remap] lessons/<slug>/sheet.html ...
--remap: when the sheetMap lists the problems in another order than the sheet, or misses one (a stale map), write the
map again from the sheet as printed (job 3, 11 Dec: k-compare-any-two-numbers, k-1-more-1-less, pk-create-own-maps).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_boxes as AB, render_sheet_weasy as RW, students_say as S
from weasyprint import HTML
from weasyprint.text.fonts import FontConfiguration


def measure(f, fc):
    h = open(f, encoding='utf-8').read()
    if AB.NOTES_AT in h: h = h[:h.index(AB.NOTES_AT)] + h[h.rindex('</body>'):]
    with RW._patched():
        doc = HTML(string=h, base_url=os.path.dirname(os.path.abspath(f)) + '/').render(font_config=fc)
    return RW._report(doc, None)


REMAP = False   # --remap: a stale map (other order or a problem missing) is written again from the sheet itself


def main(files):
    fc, bad = FontConfiguration(), 0
    for f in files:
        rep = measure(f, fc)
        msg = []
        if rep['overflow']: bad += 1; print(f, 'NOT PRINTED: overflow on page', rep['overflow'], flush=True); continue
        if os.path.basename(f) == 'sheet.html':
            ip = os.path.join(os.path.dirname(f), 'index.html'); t = open(ip, encoding='utf-8').read()
            fl = S.field(t, 'sheetMap')
            if fl:
                j, e, old = fl
                if [m['q'] for m in old] != [m['q'] for m in rep['map']] and not REMAP:
                    msg.append('problem list changed: sheetMap left')
                elif old != rep['map']:
                    open(ip, 'w', encoding='utf-8').write(t[:j] + json.dumps(rep['map'], ensure_ascii=False) + t[e:]); msg.append('sheetMap moved')
        if any(m.startswith('problem') for m in msg):
            bad += 1; print(f, 'NOT PRINTED:', '; '.join(msg), flush=True); continue
        o, n = AB.reprint(f, fc)
        if o != n: bad += 1; msg.append('PAGE COUNT CHANGED')
        print(f, o, n, 'OK' if o == n else 'FAIL', '; '.join(msg), flush=True)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    if '--remap' in sys.argv: REMAP = True; sys.argv.remove('--remap')
    main(sys.argv[1:])
