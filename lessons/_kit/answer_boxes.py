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
    python3 answer_boxes.py --digits files...  turns every remaining single box that holds a NUMBER answer (data-an)
                                         into the joined digit box at the grade size (DESIGN_RULES 1), keys with the
                                         digits in red, and fixes the visible "Pre-test", "Unit test", ... wording
                                         (assessment); no re-render, nothing else changes. Re-print with --pdf after.
    python3 answer_boxes.py --nodec files...  a whole-number answer box with decimal circles (decimals elsewhere in the
                                         problem) drawn again without them (Tim, 5 Dec evening). Re-print with --pdf.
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
# Keys (Tim, 4 Dec): the red "Answer: ..." note never sits over the answer box. It was pinned to the card's bottom
# right corner, over the work and the boxes; now it shares the CCSS chip's line under the question (that line is
# already there, so the card's layout does not move), to the left of the chip.
KEY_CSS = (" /* key note on the ccss line */ .ccssl.kline { display: flex; justify-content: flex-end; align-items: center;"
           " gap: 2mm; line-height: 1.15; } .ccssl.kline .knote { position: static !important; flex: 0 1 auto; max-width: none;"
           " margin: 0 auto 0 0; font-size: 8.5pt; padding: 0.1mm 1.4mm; line-height: 1.15; }")
KEY_MARK = '/* key note on the ccss line */'
# v2 (Tim, 4 Dec): big bold commas; decimal circles; given decimals' points bold; a bigger chart point
POINT_CSS = (" /* joined box v2: big commas, decimal circles */"
    " .box.dstrip .dsep { font-size: 0 !important; line-height: 0 !important; position: relative; overflow: hidden; }"
    " .box.dstrip .dsep::after { content: attr(data-c); position: absolute; left: 50%; transform: translateX(-50%);"
    " bottom: calc(var(--dsq) * .02); font: 900 calc(var(--dsq) * 1.05)/1 Andika, sans-serif; color: #111; }"
    " .box.dstrip .dpt { display: inline-block; position: relative; width: 0; height: calc(var(--dsq) - 5px); vertical-align: top; z-index: 2; }"
    " .box.dstrip .dpt::after { content: ''; position: absolute; width: calc(var(--dsq) * .42); height: calc(var(--dsq) * .42);"
    " left: calc(var(--dsq) * -.21); bottom: calc(var(--dsq) * .05); border-radius: 50%; border: max(1.5px, calc(var(--dsq) * .03)) solid #333;"
    " background: #fff; box-sizing: border-box; }"
    " .box.dstrip .dpt.on::after { background: #c62828; border-color: #c62828; }"
    " .box.dstrip .dpt + .dc { border-left: 2px dashed #888; }"
    " .pfoot { gap: 4mm; } .pfoot > span:first-child { flex: 1 1 auto; min-width: 0; } .pfoot .pn { flex: none; white-space: nowrap; }"
    " b.gdp { font-weight: inherit; position: relative; -webkit-text-fill-color: transparent; }"
    " b.gdp::after { content: ''; position: absolute; left: 50%; bottom: 0.3em; width: 0.24em; height: 0.24em; margin-left: -0.12em;"
    " border-radius: 50%; background: currentColor; }")
POINT_MARK = '/* joined box v2'
MARK = '/* joined answer box (Option 2'
ANCHOR = '.cell:not(.calcA) .sfrac > .fd { padding-bottom: 0.2em; }'      # the end of render_sheet2.FRAC_SHEET_CSS


def key_note(html):
    """a key with its Answer notes in the card's flow (KEY_CSS); unchanged when it has none or already has it."""
    if 'class="knote' not in html or KEY_MARK in html: return html
    html = re.sub(r'(<div class="knote(?: kn5)?">(?:(?!</div>).)*</div>)(<div class="ccssl">)',
                  lambda m: '<div class="ccssl kline">' + m.group(1), html, flags=re.S)
    return html.replace('</head>', f'<style>{KEY_CSS}</style></head>', 1)


def slide_css(html):
    """a slide deck (player page): its joined-box and given-point styles brought up to date (render_html)."""
    if 'class="jbox"' not in html and 'class="gdp"' not in html: return html
    import render_html as RH
    html = re.sub(r'<style>\.jbox\{.*?</style>', lambda m: f'<style>{RH.JBOX_CSS}</style>', html, flags=re.S)
    gd = re.search(r'"<style>(b\.gdp\{.*?)</style>"', open(RH.__file__, encoding='utf-8').read())
    if gd: html = re.sub(r'<style>b\.gdp\{.*?</style>', lambda m: f'<style>{gd.group(1)}</style>', html, flags=re.S)
    return html


def points(html):
    """a page with the v2 look (POINT_CSS): its decimal digit strips get a circle on every divider (the key's right
    one red), its given decimals a bold point (text only, not inside pictures, and an SVG text gets a bold tspan),
    its place value chart points 3x bigger. Unchanged when it has no digit strip and no decimal."""
    import render_sheet2 as R2
    i = html.find('<body'); head, body = html[:i], html[i:]
    m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', html)
    grade = GRADE_OF.get(m.group(1)) if m else None
    def strip(m, dec=False):
        an = m.group(1)
        if 'class="dpt' in m.group(0) or '.' not in an: return m.group(0)   # Tim, 5 Dec evening: point answers only
        dsq = float(re.search(r'--dsq:([0-9.]+)mm', m.group(0)).group(1))
        return R2.digit_strip(an, grade, key='class="kd"' in m.group(0), k=dsq / R2.strip_sq(grade), dec=dec)
    SR = r'<span class="box dstrip" data-an="([^"]*)"[^>]*>(?:<span class="d(?:c|sep|pt)[^"]*"[^>]*>(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*</span>'
    # (Tim, 5 Dec evening: a whole-number answer in a problem with decimals gets no circles)
    body = re.sub(r'<span class="box dstrip" data-an="([^"]*)"[^>]*>(?:<span class="d(?:c|sep|pt)[^"]*"[^>]*>(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*</span>', strip, body)
    body = re.sub(r'<span class="dsep">([^<]*)</span>', lambda m: f'<span class="dsep" data-c="{m.group(1)}">{m.group(1)}</span>', body)
    body = given_points(body)
    if 'gdp' in body or 'class="dstrip' in body or 'box dstrip' in body or 'class="pfoot"' in body:
        head = re.sub(r'<style> /\* joined box v2.*?</style>', '', head, flags=re.S)       # (an older v2 is replaced)
        head = head.replace('</head>', f'<style>{POINT_CSS}</style></head>', 1)
    return head + body


def given_points(body):
    """given decimals: a bold point (in text, between two digits; never in style, script or attribute values); an
    SVG text gets a bold tspan; the place value chart's decimal point dot is drawn about 3x bigger."""
    if 'class="gdp"' in body: return body
    def text(t):
        return re.sub(r'(?<=\d)\.(?=\d)', '<b class="gdp">.</b>', t)
    def svgtext(t):
        return re.sub(r'(?<=\d)\.(?=\d)', '<tspan font-weight="900" font-size="1.6em">.</tspan>', t)
    parts = re.split(r'(<style\b.*?</style>|<script\b.*?</script>|<svg\b.*?</svg>|<[^>]+>)', body, flags=re.S)
    out = []
    for x in parts:
        if not x: continue
        if x.startswith('<svg'):
            x = re.sub(r'(<text\b[^>]*>)([^<]*)(</text>)', lambda t: t.group(1) + svgtext(t.group(2)) + t.group(3), x)
            # the place value chart's decimal point (a dot on the Ones | Tenths line): about 3x bigger
            x = re.sub(r'(<line [^>]*stroke="#222" stroke-width="3.5"/>)((?:<circle cx="[0-9.]+" cy="[0-9.]+" r=")7(" fill="#222"/>))+',
                       lambda t: t.group(0).replace('r="7" fill="#222"', 'r="12" fill="#222"'), x)
            out.append(x)
        elif x.startswith('<'): out.append(x)
        else: out.append(text(x))
    return ''.join(out)


def restyle(html):
    """html with JOINED_CSS added (unchanged when it has no digit strip or already has the style)."""
    if 'class="box dstrip"' not in html or MARK in html: return html
    if html.count(ANCHOR) == 1: return html.replace(ANCHOR, ANCHOR + JOINED_CSS, 1)
    return html.replace('</head>', f'<style>{JOINED_CSS}</style></head>', 1)


GRADE_OF = {'pk': 'PK4', 'k': 'Kindergarten', 'g1': 'Grade 1', 'g2': 'Grade 2', 'g3': 'Grade 3', 'g4': 'Grade 4', 'g5': 'Grade 5'}
# visible wording (Tim: "assessment", never "test"); file names, ids and classes are left alone (text between tags only)
WORDING = [(r'\bPre-test\b', 'Pre-assessment'), (r'\bPost-test\b', 'Post-assessment'), (r'\bUnit test\b', 'Unit assessment'),
           (r'\bStrand test\b', 'Strand assessment'), (r'\bRung test\b', 'Rung assessment')]


def wording(html):
    def txt(m):
        t = m.group(1)
        for a, b in WORDING: t = re.sub(a, b, t)
        return '>' + t + '<'
    return re.sub(r'>([^<>]*)<', txt, html)


def digits(html, grade=None, key=False):
    """html with each single box holding a number answer (data-an) drawn as the joined digit box (a key's answer, in a
    span.kan inside the box, goes into the digit spaces in red), and the visible wording fixed."""
    import render_sheet2 as R2
    if grade is None:
        m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', html)
        grade = GRADE_OF.get(m.group(1)) if m else None
    i = html.find('<body')
    head, body = html[:i], html[i:]
    def one(m):
        an, kan = m.group(1) or m.group(2), m.group(3)
        if not R2.is_strip(an): return m.group(0)
        # a box with a number right after it holds <, > or = or a sign; a box inside a number holds one digit of it
        # (render_sheet2.annotate_answers has the same rule; older pages stored a number on such boxes)
        after = re.sub(r'<[^>]+>', '', re.split(r'</p>|<br|<div|</div>', body[m.end():m.end() + 300])[0]).replace('&nbsp;', ' ')
        before = re.sub(r'<[^>]+>', '', re.split(r'<p\b[^>]*>|<br[^>]*>|<div\b[^>]*>|</div>', body[max(0, m.start() - 300):m.start()])[-1]).replace('&nbsp;', ' ')
        if re.match(r'\s*[\u2212-]?\d', after) or re.search(r'[\d,]$', before): return m.group(0)
        k = 1
        # inside a sentence line ("It turns [ ]°."), the page was laid out for the old box: the digit boxes shrink only as
        # much as needed (to 80% at most, DESIGN_RULES 1) to take no more room than the old box
        old = re.search(r'width:max\(([0-9.]+)mm', m.group(0))
        if old and re.search(r'<span class="u wd[^"]*">(?:(?!</span>\s*</span>\s*</p>).)*$', body[max(0, m.start() - 400):m.start()], re.S):
            k = max(R2.DMIN, min(1, (float(old.group(1)) - R2.JOIN_MM) / (R2.an_mm(an, grade) - R2.JOIN_MM)))
        return R2.digit_strip(an, grade, key=bool(kan) or key, k=k)
    body = re.sub(r'<span (?:data-an="([^"]*)" )?class="box(?! dstrip)[^"]*"(?: data-an="([^"]*)")?[^>]*>(?:<span class="kan">([^<]*)</span>)?</span>',
                  lambda m: one(m) if (m.group(1) or m.group(2)) else m.group(0), body)
    def symbol(m):                            # a digit strip where a <, > or = box belongs (older renders): a plain box
        after = re.sub(r'<[^>]+>', '', re.split(r'</p>|<br|<div|</div>', body[m.end():m.end() + 300])[0]).replace('&nbsp;', ' ')
        before = re.sub(r'<[^>]+>', '', re.split(r'<p\b[^>]*>|<br[^>]*>|<div\b[^>]*>|</div>', body[max(0, m.start() - 300):m.start()])[-1]).replace('&nbsp;', ' ')
        if not (re.match(r'\s*[\u2212-]?\d', after) or re.search(r'[\d,]$', before)): return m.group(0)
        hgt = float(re.search(r'--dsq:([0-9.]+)mm', m.group(0)).group(1))
        return f'<span class="box" style="width:{1.6 * hgt:.1f}mm;height:{hgt:.1f}mm"></span>'
    body = re.sub(r'<span class="box dstrip"[^>]*>(?:<span class="d(?:c|sep)"[^>]*>(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*</span>', symbol, body)
    if key:                                   # a key's digit strip printed without its digits: the digits in red
        def red(m):
            an, dsq = m.group(1), float(re.search(r'--dsq:([0-9.]+)mm', m.group(0)).group(1))
            return R2.digit_strip(an, grade, key=True, k=dsq / R2.strip_sq(grade)) if R2.is_strip(an) else m.group(0)
        body = re.sub(r'<span class="box dstrip" data-an="([^"]*)"[^>]*>(?:<span class="dc"></span>|<span class="dsep">[^<]*</span>)+</span>', red, body)
    # Check problems are numbered on from the warm-up (5, 6, 7), as on the slides (Tim, 4 Dec)
    nw = len(set(re.findall(r'data-q="warm-(\d+)"', body)))
    if nw: body = re.sub(r'(data-q="pre-(\d+)"[^>]*>(?:<div class="cband[^"]*">)?<span class="num">)([A-F])(?=</span>)',
                         lambda m: m.group(1) + str(nw + 1 + int(m.group(2))), body)
    return points(wording(key_note(restyle(head + body))))


CELL_RE = re.compile(r'<div data-q="([^"]+)"[^>]*\bclass="[^"]*\bcell\b[^"]*"')
PLAIN_BOX = re.compile(r'<span class="box(?! dstrip)[^"]*"(?![^>]*data-an)[^>]*>(?:<span class="kan">[^<]*</span>)?</span>')


def _cells(body):
    """[(q, start, end)] of the problem cells (each ends where the next starts, or at the page end)."""
    ms = list(CELL_RE.finditer(body))
    return [(m.group(1), m.start(), ms[k + 1].start() if k + 1 < len(ms) else len(body)) for k, m in enumerate(ms)]


def key_answers(key_html):
    """{data-q: [number for each plain box, in order]} for the plain boxes (no data-an) of a key's cells, read from the
    cell's "Answer: ..." note with render_sheet2's answer reading (one box, or one number per box in each line)."""
    import render_sheet2 as R2
    body = key_html[key_html.find('<body'):].split(NOTES_AT)[0]
    out = {}
    for q, a, b in _cells(body):
        c = body[a:b]
        n = len(PLAIN_BOX.findall(c))
        kn = re.search(r'<div class="knote">Answer:\s*(.*?)</div>', c, re.S)
        if not n or not kn or q in out: continue
        lines = re.findall(r'<p class="(?:ans|frame)[^"]*"[^>]*>(.*?)</p>', c, re.S)
        lines = [l for l in lines if PLAIN_BOX.search(l)]
        if sum(len(PLAIN_BOX.findall(l)) for l in lines) != n: continue
        work = ''.join('<p class="frame">' + re.sub(r'</?span\b[^>]*>', '', PLAIN_BOX.sub('\x00', l)).replace('\x00', '<span class="box"></span>') + '</p>' for l in lines)
        prompt = re.search(r'<span class="prompt">(.*?)</span>', c, re.S)
        p = R2.annotate_answers({'work': work, 'a': R2._text(kn.group(1)).strip(), 'prompt': prompt.group(1) if prompt else ''})
        ans = re.findall(r'<span class="box[^"]*"(?: data-an="([^"]*)")?', p['work'])
        if not all(ans):
            # line by line: a line with one box whose words after it name the answer's number ("Answer: [ ] tents" in
            # "... Round up: 6 tents."); a box the answer does not give as one number stays plain ("")
            at = R2._text(kn.group(1)).replace('&nbsp;', ' ')
            ans = []
            for l in re.findall(r'<p class="frame">(.*?)</p>', work):
                k = l.count('<span class="box"></span>')
                after = re.match(r'\s*([A-Za-z]{3,}(?:\s+[A-Za-z]{3,})?)', R2._text(l.split('<span class="box"></span>', 1)[-1])) if k == 1 else None
                m = re.findall(r'(\d[\d,]*(?:\.\d+)?)\s+' + re.escape(after.group(1)) + r'\b', at) if after else []
                ans += [m[0]] if len(set(m)) == 1 and not re.match(r'\s*r\s*\d', at[at.find(m[0]) + len(m[0]):]) else [''] * k
        if len(ans) == n and any(ans): out[q] = ans
    return out


def fill_answers(html, ans):
    """html with data-an set on each cell's plain boxes from ans ({data-q: [numbers]}); every page's copy of a cell."""
    i = html.find('<body'); head, body = html[:i], html[i:]
    out, pos = [], 0
    for q, a, b in _cells(body):
        if q not in ans: continue
        c = body[a:b]
        if len(PLAIN_BOX.findall(c)) != len(ans[q]):
            # some boxes of the cell are digit boxes already: the answers go to the plain ones, by their place among all
            allb = list(re.finditer(r'<span class="box dstrip"[^>]*>(?:<span class="d(?:c|sep)"[^>]*>(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*</span>|' + PLAIN_BOX.pattern, c))
            if len(allb) != len(ans[q]): continue
            pa = [x for m, x in zip(allb, ans[q]) if 'dstrip' not in m.group(0)]
            it = iter(pa)
            out.append(body[pos:a]); pos = b
            out.append(PLAIN_BOX.sub(lambda m: (lambda an: m.group(0).replace('<span class="box', '<span data-an="%s" class="box' % an, 1) if an else m.group(0))(next(it)), c))
            continue
        it = iter(ans[q])
        out.append(body[pos:a]); pos = b
        out.append(PLAIN_BOX.sub(lambda m: (lambda an: m.group(0).replace('<span class="box', '<span data-an="%s" class="box' % an, 1) if an else m.group(0))(next(it)), body[a:b]))
    out.append(body[pos:])
    return head + ''.join(out)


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


def nodec(html):
    """Tim, 5 Dec evening: decimal circles only in a box whose answer has a decimal point. A whole-number answer box that
    got the blank circles (a problem with decimals in it) is drawn again by the source: a sheet's digit strip with
    render_sheet2.digit_strip at its own size, a slide's joined box with render_html.jbox's cells. No re-render."""
    import render_sheet2 as R2
    m = re.search(r'<body class="[^"]*\b(pk|k|g[1-5])\b', html)
    grade = GRADE_OF.get(m.group(1)) if m else None
    SR = (r'<span class="box dstrip" data-an="([^"]*)"[^>]*>((?:<span class="d(?:c|sep|pt)[^"]*"[^>]*>'
          r'(?:<span class="kd">[^<]*</span>|[^<]*)</span>)*)</span>')
    def strip(m):
        an, inner = m.group(1), m.group(2)
        if '.' in an or 'class="dpt' not in inner or not grade: return m.group(0)
        dsq = float(re.search(r'--dsq:([0-9.]+)mm', m.group(0)).group(1))
        return R2.digit_strip(an, grade, key='class="kd"' in inner, k=dsq / R2.strip_sq(grade))
    html = re.sub(SR, strip, html)
    JR = (r'(<span class="jbox" data-an="([^"]*)"[^>]*>)((?:<span class="j[dsp][^"]*"[^>]*>'
          r'(?:<span class="kd[^"]*">[^<]*</span>|[^<]*)</span>)*)</span>')
    def jb(m):
        an, inner = m.group(2), m.group(3)
        if '.' in an or 'class="jp' not in inner: return m.group(0)
        kd = (re.search(r'<span class="(kd[^"]*)">', inner) or [None, 'kd ans'])[1]
        cells = ''.join(f'<span class="js" data-c="{c}"></span>' if not c.isdigit() else
                        f'<span class="jd"><span class="{kd}">{c}</span></span>' for c in an)
        return m.group(1) + cells + '</span>'
    return re.sub(JR, jb, html)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--points']:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        for f in sys.argv[2:]:
            h = open(f, encoding='utf-8', newline='').read()
            h2 = slide_css(h) if f.endswith('index.html') else points(h)
            if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2); print(f)
    elif sys.argv[1:2] == ['--digits']:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        for f in sys.argv[2:]:
            h = open(f, encoding='utf-8', newline='').read()
            kf = re.sub(r'(?<!-key)\.html$', '-key.html', f)          # the paper's key gives the answers its boxes lack
            if os.path.exists(kf): h = fill_answers(h, key_answers(open(kf, encoding='utf-8').read()))
            h2 = digits(h, key=f.endswith('-key.html'))
            if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2); print(f)
    elif sys.argv[1:2] == ['--nodec']:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        for f in sys.argv[2:]:
            h = open(f, encoding='utf-8', newline='').read()
            h2 = nodec(h)
            if h2 != h: open(f, 'w', encoding='utf-8', newline='').write(h2); print(f)
    elif sys.argv[1:2] == ['--pdf']:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
        for f in sys.argv[2:]:
            o, n = reprint(f, fc)
            print(f, o, n, 'OK' if o == n else 'PAGE COUNT CHANGED', flush=True)
    else:
        main(sys.argv[1:])
