"""Margin scan: does anything on a printed page run past its page body into the bottom margin?

Lays each published page out again from its saved HTML with the sheet builder's own WeasyPrint set-up (as
answer_boxes.reprint prints it; a key's teacher-notes pages are left out) and, on every page, compares the lowest
border box inside .pbody with the body's bottom. Reports the pages over by more than 1 px and the element that is lowest.

    python3 lessons/_kit/handoff/team/tests/margin_scan.py [files...]       default: every assessment page in lessons/tests
    python3 lessons/_kit/handoff/team/tests/margin_scan.py --sheets         every lesson sheet.html and extra.html

Exit code 1 when a page is over. (6 Dec: g4-fractions-a priority and standard pre keys, page 2, were 11.3 px over: the
key's answer-note line under the prompt; assessment_space.CSS now lets the picture box under it shrink to its picture.)
"""
import glob, os, sys
KIT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, KIT)
LESSONS = os.path.dirname(KIT)


def scan(f, fc):
    import render_sheet_weasy as RW, answer_boxes as AB
    from weasyprint import HTML
    h = open(f, encoding='utf-8').read()
    if AB.NOTES_AT in h: h = h[:h.index(AB.NOTES_AT)] + h[h.rindex('</body>'):]
    with RW._patched():
        doc = HTML(string=h, base_url=os.path.dirname(os.path.abspath(f)) + '/').render(font_config=fc)
    out = []
    for pi, pg in enumerate(doc.pages):
        body, worst = None, (0, '')
        for b, anc in RW._walk(pg._page_box):
            el = getattr(b, 'element', None)
            if el is None or not hasattr(b, 'border_height'): continue
            cl = el.get('class') or ''
            if body is None and 'pbody' in cl.split(): body = b; continue
            if body is None or body.element not in anc: continue
            over = b.position_y + b.margin_top + b.border_height() - (body.content_box_y() + body.height)
            if over > worst[0]: worst = (over, f'{el.tag}.{cl[:40]}')
        if worst[0] > 1: out.append((pi + 1, round(worst[0], 1), worst[1]))
    return len(doc.pages), out


def main(args):
    from weasyprint.text.fonts import FontConfiguration
    if args[:1] == ['--sheets']:
        files = sorted(glob.glob(os.path.join(LESSONS, '*', 'sheet.html')) + glob.glob(os.path.join(LESSONS, '*', 'extra.html')))
    else:
        files = args or sorted(f for f in glob.glob(os.path.join(LESSONS, 'tests', '**', '*.html'), recursive=True)
                               if 'id="pages"' in open(f, encoding='utf-8').read())
    fc = FontConfiguration()
    n_over = 0
    for f in files:
        try: n, out = scan(f, fc)
        except Exception as e: print('ERROR', f, type(e).__name__, e, flush=True); n_over += 1; continue
        if out: n_over += 1
        print('OVER' if out else 'FIT', os.path.relpath(f, os.path.dirname(LESSONS)), n, ' '.join(f'p{p}:{px}px:{el}' for p, px, el in out), flush=True)
    print(f'{len(files)} files, {n_over} with a page over the margin', flush=True)
    return 1 if n_over else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
