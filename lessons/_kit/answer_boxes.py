"""Joined answer box (Option 2, Tim, 4 Dec): the style of a number's digit boxes on every sheet, key and assessment.

handoff/DESIGN_RULES.md section 1; picture: handoff/mockups/answer-boxes-joined/answer-box-options.png (Option 2 row).
The digit spaces of one number touch inside ONE box with a thick solid outer border (about 2.5 px, slightly rounded
corners); light gray dashed lines (2 px, #888) divide the digit spaces. A comma or decimal point sits on a divider.
Keys keep the same box with the digits in red.

The markup is the digit strip render_sheet2.digit_strip() already prints (span.box.dstrip > span.dc / span.dsep, keys
add span.kd), so only the CSS changes. render_sheet2 appends JOINED_CSS to FRAC_SHEET_CSS, which every renderer
(sheets, extra practice, unit, strand and rung assessments) puts in its page style. The joined box is never wider or
taller than the old strip, so no line or page moves.

The outer border width is a CSS variable (--jbw) so render_sheet_weasy._chrome_borders (which snaps border widths to
whole pixels) leaves it at 2.5 px.

    python3 answer_boxes.py [files...]   restyles already published pages in place (no re-render): inserts
                                         JOINED_CSS right after the FRAC_SHEET_CSS text, where a re-render puts it.
                                         With no files: every lessons/**/*.html with a digit strip. Safe to run twice.
    python3 answer_boxes.py --pdf files...  re-prints each page's PDF (x.html -> x.pdf) from the saved HTML with the
                                         sheet builder's own WeasyPrint set-up (render_sheet_weasy._patched), which
                                         gives the published PDF pixel for pixel. A key whose HTML carries the teacher
                                         notes: only its answer pages are re-printed; the notes pages are kept.
"""
import os, re, sys, glob

JOINED_CSS = (
    " /* joined answer box (Option 2, Tim, 4 Dec): one box per number, dashed lines between the digit spaces */"
    " .box.dstrip, body.fillg p.ans .box.dstrip { --jbw: 2.5px; border: var(--jbw) solid #111 !important;"
    " border-radius: 1.4mm; background: #fff; box-sizing: border-box; width: auto !important; overflow: visible; }"
    " .box.dstrip .dc { width: calc(var(--dsq) - 0.3mm); height: calc(var(--dsq) - 5px); border: 0; border-radius: 0;"
    " background: none; margin: 0; box-sizing: border-box; }"
    " .box.dstrip .dc + .dc, .box.dstrip .dsep + .dc { border-left: 2px dashed #888; margin-left: 0; }"
    " .box.dstrip .dsep { position: relative; z-index: 1; width: calc(var(--dsq) * .4);"
    " margin: 0 calc(var(--dsq) * -.2 - 1px) 0 calc(var(--dsq) * -.2 + 1px); height: calc(var(--dsq) - 5px);"
    " font-size: calc(var(--dsq) * .7); line-height: calc(var(--dsq) * 1.06); color: #111; }"
    " .box.dstrip .dc .kd { line-height: calc(var(--dsq) - 5px); }")
MARK = '/* joined answer box (Option 2'
ANCHOR = '.cell:not(.calcA) .sfrac > .fd { padding-bottom: 0.2em; }'      # the end of render_sheet2.FRAC_SHEET_CSS


def restyle(html):
    """html with JOINED_CSS added (unchanged when it has no digit strip or already has the style)."""
    if 'class="box dstrip"' not in html or MARK in html: return html
    if html.count(ANCHOR) == 1: return html.replace(ANCHOR, ANCHOR + JOINED_CSS, 1)
    return html.replace('</head>', f'<style>{JOINED_CSS}</style></head>', 1)


NOTES_AT = '<style>@media screen { .knotes'                    # render_test.append_notes_to_html adds the notes here


def reprint(html_path, fc=None):
    """re-print html_path's PDF beside it. Returns (old pages, new pages)."""
    import render_sheet_weasy as RW
    from weasyprint import HTML
    from pypdf import PdfReader, PdfWriter
    pdf = os.path.splitext(html_path)[0] + '.pdf'
    h = open(html_path, encoding='utf-8').read()
    notes = NOTES_AT in h
    if notes: h = h[:h.index(NOTES_AT)] + h[h.rindex('</body>'):]
    with RW._patched():
        doc = HTML(string=h, base_url=os.path.dirname(os.path.abspath(html_path)) + '/').render(font_config=fc)
    old = len(PdfReader(pdf).pages)
    if not notes:
        doc.write_pdf(pdf); return old, len(doc.pages)
    n = len(doc.pages)
    student = pdf.replace('-key.pdf', '.pdf')                # the key is printed on the student's page plan
    if os.path.exists(student) and student != pdf and len(PdfReader(student).pages) != n:
        raise RuntimeError(f'{pdf}: {n} answer pages, the student PDF has {len(PdfReader(student).pages)}')
    tmp = pdf + '.answers.tmp'
    doc.write_pdf(tmp)
    w = PdfWriter(); w.append(tmp); w.append(pdf, pages=(n, old))
    with open(pdf + '.tmp', 'wb') as f: w.write(f)
    os.replace(pdf + '.tmp', pdf); os.remove(tmp)
    return old, len(PdfReader(pdf).pages)


def main(files):
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    files = files or sorted(glob.glob(os.path.join(root, '**', '*.html'), recursive=True))
    n = 0
    for f in files:
        try: h = open(f, encoding='utf-8', newline='').read()
        except (OSError, UnicodeDecodeError): continue
        h2 = restyle(h)
        if h2 != h:
            open(f, 'w', encoding='utf-8', newline='').write(h2); n += 1; print(os.path.relpath(f, root))
    print(f'{n} page(s) restyled', file=sys.stderr)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--pdf']:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
        for f in sys.argv[2:]:
            o, n = reprint(f, fc)
            print(f, o, n, 'OK' if o == n else 'PAGE COUNT CHANGED', flush=True)
    else:
        main(sys.argv[1:])
