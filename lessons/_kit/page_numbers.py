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
"""
import os, re, sys

MARK = '/* kid page number (style B'
PN_CSS = (MARK + ', Tim 6 Dec) */ .pfoot .pn.pnb, .phead .hdr > .pn.pnb { position: absolute; right: 0; bottom: -6mm; display: block;'
          ' width: 11.5mm; height: 11.5mm; margin: 0; padding: 0; border: 0; border-radius: 50%; background: #2b6cb0; color: #fff;'
          ' font: 700 7.5mm/11.5mm Lexend, Arial, sans-serif; text-align: center; white-space: nowrap; letter-spacing: -0.02em;'
          ' -webkit-print-color-adjust: exact; print-color-adjust: exact; }'
          ' /* S10, Tim 9 Dec: at the top right, its bottom on the Name / Date line */ .phead .hdr > .pn.pnb { bottom: -3px; }')
PN_RE = re.compile(r'<span class="pn">Page (\d+) of \d+</span>')


def add_css(html):
    """html with PN_CSS in its head (once)."""
    if MARK in html: return html
    return html.replace('</head>', f'<style>{PN_CSS}</style></head>', 1)


def kid(html):
    """a published student page with the kid page numbers; unchanged when it has no "Page n of N" footer."""
    h = PN_RE.sub(lambda m: f'<span class="pn pnb">{m.group(1)}</span>', html)
    return add_css(h) if 'class="pn pnb"' in h else html


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    args = sys.argv[1:]
    pdf = args[:1] == ['--pdf']
    if pdf: args = args[1:]
    fc = None
    if pdf:
        from weasyprint.text.fonts import FontConfiguration
        import answer_boxes as AB
        fc = FontConfiguration()
    bad = 0
    for f in args:
        h = open(f, encoding='utf-8', newline='').read()
        h2 = kid(h)
        if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2)
        if pdf and os.path.exists(os.path.splitext(f)[0] + '.pdf'):
            o, n = AB.reprint(f, fc)
            bad += o != n
            print(f, o, n, 'OK' if o == n else 'PAGE COUNT CHANGED', flush=True)
        elif h2 != h: print(f, flush=True)
    sys.exit(1 if bad else 0)
