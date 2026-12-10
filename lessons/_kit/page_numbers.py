"""Kid-friendly page numbers on printed student pages (Tim, 6 Dec, style B).

Student sheets and Extra Practice (render_sheet_weasy.build_pdf), and the paper player's printed warm-ups, homework
and exit tickets (lessons/paper/paper.js, its own copy of this look), show the page number ALONE (no "Page", no
"of N") as a big white bold number in a solid blue circle at the bottom right. Assessments keep "Page n of N".

Where it sits (S10, Tim 9 Dec): at the TOP right, in the Name / Date line (render_sheet_weasy._page puts it there): its
right edge on the problems' right edge, its bottom on the Name / Date line, and the Date moves left by the circle's width
and a small gap (render_sheet2.LAYOUT_CSS). It is absolutely placed, so nothing else on the page moves and no page count
changes. Pages printed before S10 have it in the footer (bottom right, over the right end of the footer line); this CSS
still draws those, so restyling an older page in place keeps working.

    python3 page_numbers.py files...        restyles published sheet.html / extra.html pages in place (no re-render):
                                            "Page n of N" -> "n" with the circle's CSS. Safe to run twice.
    python3 page_numbers.py --pdf files...  the same, then re-prints each PDF from its HTML with the sheet builder's
                                            own WeasyPrint set-up (answer_boxes.reprint); the page count must not change.
    python3 page_numbers.py --top [--pdf] files...
                                            S10: moves the page number of published pages (sheets, Extra Practice,
                                            assessments and keys, unit and strand assessments, diagnostic rungs) from
                                            the footer to the top right, in place (top()), then (--pdf) re-prints the
                                            PDF. Safe to run twice. Rerun it for a list of lessons with their files,
                                            e.g. lessons/<slug>/sheet.html lessons/<slug>/extra.html.
"""
import os, re, sys

MARK = '/* kid page number (style B'
PN_CSS = (MARK + ', Tim 6 Dec) */ .pfoot .pn.pnb, .phead .hdr > .pn.pnb { position: absolute; right: 0; bottom: -6mm; display: block;'
          ' width: 11.5mm; height: 11.5mm; margin: 0; padding: 0; border: 0; border-radius: 50%; background: #2b6cb0; color: #fff;'
          ' font: 700 7.5mm/11.5mm Lexend, Arial, sans-serif; text-align: center; white-space: nowrap; letter-spacing: -0.02em;'
          ' -webkit-print-color-adjust: exact; print-color-adjust: exact; }'
          ' /* S10, Tim 9 Dec: at the top right, its bottom on the Name / Date line */ .phead .hdr > .pn.pnb { bottom: -3px; }')
PN_RE = re.compile(r'<span class="pn">Page (\d+) of \d+</span>')

# S10 (Tim, 9 Dec): the CSS a published page needs for its number at the top right (the same rules as
# render_sheet2.LAYOUT_CSS and PN_CSS above, in one block, so a page printed before S10 can be moved in place)
TOP_MARK = '/* page number at the top right (S10'
TOP_CSS = (TOP_MARK + ', Tim 9 Dec) */ .phead .hdr { position: relative; }'
           ' .phead .hdr > .pn { position: absolute; right: 0; bottom: 0; margin: 0; border: 0; white-space: nowrap;'
           ' font: 7.5pt Andika, sans-serif; color: #777; }'
           ' .phead .hdr > .hdate { margin-right: calc(14mm + 22px); } .phead .hdr > .hdate.hkid { margin-right: calc(11.5mm + 22px); }'
           ' .pfoot .pnslot { visibility: hidden; }'
           ' .phead .hdr > .pn.pnb { position: absolute; right: 0; bottom: -3px; display: block; width: 11.5mm; height: 11.5mm;'
           ' margin: 0; padding: 0; border: 0; border-radius: 50%; background: #2b6cb0; color: #fff;'
           ' font: 700 7.5mm/11.5mm Lexend, Arial, sans-serif; text-align: center; white-space: nowrap; letter-spacing: -0.02em;'
           ' -webkit-print-color-adjust: exact; print-color-adjust: exact; }')
_FOOT_PN = re.compile(r'<span class="pn( pnb)?">([^<]*)</span>')
_DATE = re.compile(r'<div>(Date:.*?</div>)(</div>)', re.S)


def add_css(html):
    """html with PN_CSS in its head (once)."""
    if MARK in html: return html
    return html.replace('</head>', f'<style>{PN_CSS}</style></head>', 1)


def kid(html):
    """a published student page with the kid page numbers; unchanged when it has no "Page n of N" footer."""
    h = PN_RE.sub(lambda m: f'<span class="pn pnb">{m.group(1)}</span>', html)
    return add_css(h) if 'class="pn pnb"' in h else html


def top(html):
    """(html, pages moved, pages left): a published page with each page's number moved from the footer to the top right,
    after the Date of its Name / Date line (as render_sheet_weasy._page prints it). A page whose header has no Date, or
    whose footer has no page number, is left as it is (counted in pages left). Pages already moved count as moved."""
    parts = html.split('<div class="page">')
    moved = left = 0
    for i in range(1, len(parts)):
        c = parts[i]
        if 'class="hdate' in c.split('<div class="pbody', 1)[0]: moved += 1; continue
        m, d = _FOOT_PN.search(c), _DATE.search(c)
        if not m or not d or d.start() > c.find('<div class="pbody'): left += 1; continue
        kid, num = bool(m.group(1)), m.group(2)
        span = f'<span class="pn{" pnb" if kid else ""}">{num}</span>'
        slot = '' if kid else f'<span class="pn pnslot" aria-hidden="true">{num}</span>'
        c = c[:m.start()] + slot + c[m.end():]                          # the footer first: it comes after the header
        c = c[:d.start()] + f'<div class="hdate{" hkid" if kid else ""}">{d.group(1)}{span}{d.group(2)}' + c[d.end():]
        parts[i] = c; moved += 1
    h = '<div class="page">'.join(parts)
    if moved and TOP_MARK not in h: h = h.replace('</head>', f'<style>{TOP_CSS}</style></head>', 1)
    return h, moved, left


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    args = sys.argv[1:]
    move = '--top' in args
    if move: args.remove('--top')
    pdf = '--pdf' in args
    if pdf: args.remove('--pdf')
    fc = None
    if pdf:
        from weasyprint.text.fonts import FontConfiguration
        import answer_boxes as AB
        fc = FontConfiguration()
    bad = 0
    for f in args:
        h = open(f, encoding='utf-8', newline='').read()
        if move:
            h2, nm, nl = top(h)
            if nl: print(f, f'{nl} page(s) with no Date or no page number: left as they were', flush=True); bad += 1
        else:
            h2 = kid(h)
        if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2)
        if pdf and os.path.exists(os.path.splitext(f)[0] + '.pdf'):
            o, n = AB.reprint(f, fc)
            bad += o != n
            print(f, o, n, 'OK' if o == n else 'PAGE COUNT CHANGED', flush=True)
        elif h2 != h: print(f, flush=True)
    sys.exit(1 if bad else 0)
