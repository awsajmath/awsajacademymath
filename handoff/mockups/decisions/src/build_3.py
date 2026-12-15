"""Decision 3 mockups: two step checks are short (Fractions K: 2 questions, Operations and Algebra PK: 4 questions).

Run from the repo root:  python3 handoff/mockups/decisions/src/build_3.py

For each short check it writes three page sources into handoff/mockups/decisions/src/ (3-<check>-opt1.html = the real
rung-pre.html, opt2 = folded into the next grade's check, opt3 = hand-written questions added), renders their pages with
WeasyPrint (the way lessons/_kit/render_rung_test.py prints them), then lays the three options side by side in one PNG:
  handoff/mockups/decisions/3-short-step-check-fractions-k.png
  handoff/mockups/decisions/3-short-step-check-oa-pk.png
and copies both to /mnt/project-files/mockups/decisions/ when that folder can be made.
Nothing in lessons/ is written. Mockups only."""
import os, re, shutil, subprocess, sys, tempfile, html as H
from weasyprint import HTML

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
TESTS = os.path.join(ROOT, 'lessons', 'tests')
TMP = os.path.join(tempfile.gettempdir(), 'decision-3-pages')   # page PNGs, rebuilt on every run
RENDER = os.path.join(ROOT, 'handoff', 'mockups', 'assess-wiring', 'src', 'render.py')
SHARE = '/mnt/project-files/mockups/decisions'

# Every printed assessment uses the 7 mm blue circled question number (Tim's pick); the pages on disk still carry 9 mm.
CSS7 = ('<style>/* mockup: 7 mm circled question numbers */'
        '.qh > .num, .cband > .num { width: 7mm; height: 7mm; line-height: 7mm; font-size: 12pt; margin-right: 2mm; }'
        '.bar .gchip { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #111; border-radius: 3mm; padding: 0.3mm 2.5mm;'
        ' margin-right: 2.5mm; vertical-align: middle; }'
        '.pgroup .page:last-child { page-break-after: always; break-after: page; }'
        '.pgroup:last-child .page:last-child { page-break-after: auto; break-after: auto; }</style>')
# the page variables of body.gk / body.gpk, so a K or PK4 page keeps its look inside a Grade 1 / Grade 2 paper
VARS = {'gk': '--bw:24mm;--bh:17mm;--fl:21mm;--wl:20mm;--sqg:10.5mm;--db:68mm;--fs:1.4;--pic:44mm;--wpic:24mm',
        'gpk': '--bw:24mm;--bh:19mm;--fl:23mm;--wl:22mm;--sqg:11mm;--db:75mm;--fs:1.5;--pic:48mm;--wpic:26mm'}
CHIP = {'K': '#F6C96A', 'PK': '#E8A36B'}


def load(slug):
    """-> (head with the fonts made absolute and the 7 mm rule added, body tag, [page html], level)"""
    s = open(os.path.join(TESTS, slug, 'rung-pre.html'), encoding='utf-8').read()
    i = s.index('<body')
    head = s[:i].replace("../../player/fonts/", 'file://' + os.path.join(ROOT, 'lessons', 'player', 'fonts') + '/')
    head = head.replace('</head>', CSS7 + '</head>')
    body = s[i:]
    btag = body[:body.index('>') + 1]
    level = re.search(r'id="pages" data-level="(\d)"', body).group(1)
    inner = body[body.index('<div class="page">'):body.index('</div><script>')]
    pages = ['<div class="page">' + p for p in inner.split('<div class="page">')[1:]]
    return head, btag, pages, level


def doc(head, btag, groups):
    """groups: [(level, style, [pages])]"""
    g = ''.join(f'<div class="pgroup" data-level="{lv}"{" style=" + chr(34) + st + chr(34) if st else ""}>{"".join(pp)}</div>'
                for lv, st, pp in groups)
    return head + btag + g + '</body></html>'


def renum(p, dq=0, ds=0, page=None, of=None, score=None):
    if dq: p = re.sub(r'<span class="num">(\d+)</span>', lambda m: f'<span class="num">{int(m.group(1)) + dq}</span>', p)
    if ds: p = re.sub(r'Skill (\d+)<span', lambda m: f'Skill {int(m.group(1)) + ds}<span', p)
    if page: p = re.sub(r'Page \d+ of \d+', f'Page {page} of {of}', p)
    if score: p = re.sub(r'/ \d+</span>', f'/ {score}</span>', p)
    return p


def tag(p, kind):
    """mark every question cell of a page, so the comparison can put a margin tag beside it (outside the page)"""
    return re.sub(r'<div data-q=', f'<div data-tag="{kind}" data-q=', p)


def no_score(p):
    """a page that is no longer page 1: take the score strip off and give its room to the question blocks"""
    p2 = re.sub(r'<div data-bi="0" class="blk"><div class="scorestrip">.*?</div></div>', '', p, count=1, flags=re.S)
    hs = [float(x) for x in re.findall(r'<div style="height:([\d.]+)px" data-bi', p2)]
    k = 949.480 / sum(hs)
    return re.sub(r'<div style="height:([\d.]+)px" data-bi', lambda m: f'<div style="height:{float(m.group(1)) * k:.3f}px" data-bi', p2)


def header_from(p_src, p_to):
    """p_src's questions under p_to's page head and foot (title, grade chip, footer line)"""
    head = p_to[:p_to.index('<div class="pbody')]
    foot = p_to[p_to.index('<div class="pfoot">'):]
    body = p_src[p_src.index('<div class="pbody'):p_src.index('<div class="pfoot">')]
    return head + body + foot


def chip_bars(p, name, color):
    return p.replace('<div class="bar sec-skill">', f'<div class="bar sec-skill"><span class="gchip" style="background:{color}">{name}</span>')


def new_page(p_like, bi, skill, cells_html, n_page, of):
    """a new page in the same family: page head and foot of p_like, one skill bar, the given rows"""
    head = renum(p_like[:p_like.index('<div class="pbody')], page=n_page, of=of)
    foot = renum(p_like[p_like.index('<div class="pfoot">'):], page=n_page, of=of)
    return (head + '<div class="pbody fill" style="height:949.480px;top:123.024px">'
            f'<div style="height:949.480px" data-bi="{bi}" class="blk grow"><div class="bar sec-skill">Skill {skill}'
            f'<span class="hint">2 questions.</span></div>{cells_html}</div></div>' + foot)


def cell(n, ccss, prompt, svg, extra='', full=True):
    return (f'<div data-tag="new" data-q="youdo-{n - 1}" class="cell youdo{" full" if full else ""}"><div class="qh">'
            f'<span class="ccss qc">{ccss}</span><span class="num">{n}</span><span class="prompt">{prompt}</span></div>'
            f'<div class="vis">{svg}</div>{extra}</div>')


def svg(vw, vh, w, inner):
    h = w * vh / vw
    return (f'<svg style="max-height:none !important;max-width:none !important;width:{w:.3f}px;height:{h:.3f}px;min-height:0 !important;'
            f'margin-left:auto !important;margin-right:auto !important;" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" '
            f'width="{vw}" height="{vh}">{inner}</svg>')


# ---------- drawings in the pages' own style (thick dark outlines, flat fills, Andika labels)
def label(x, y, t):
    return f'<text x="{x}" y="{y}" font-family="Andika, sans-serif" font-size="28" font-weight="700" text-anchor="middle">{t}</text>'


def poly(pts, fill='#8ec5ee'):
    s = ' '.join(f'{x},{y}' for x, y in pts)
    return f'<polygon points="{s}" fill="{fill}" stroke="#222" stroke-width="4" stroke-linejoin="round"/>'


def plate(cx, cy, n, r=56):
    """a plate with n dates, at most 4, in the lesson's own picture style"""
    pos = {0: [], 3: [(-13, -17), (13, -17), (0, 17)], 4: [(-13, -17), (13, -17), (-13, 17), (13, 17)]}[n]
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#222" stroke-width="3.5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="none" stroke="#999" stroke-width="2"/>'
            + ''.join(date(cx + dx, cy + dy) for dx, dy in pos))


def date(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="10" ry="15" fill="#7b3f12" stroke="#222" stroke-width="2"/>'


def marble(x, y, color, r=22):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.6"/>'
            f'<circle cx="{x - r * .35}" cy="{y - r * .35}" r="{r * .25}" fill="white" opacity="0.7"/>')


def cards(nums, x0, y0):
    return ''.join(f'<g transform="translate({x0 + 94 * i},{y0})"><rect x="4" y="4" width="64" height="76" rx="12" fill="#fde2ef" stroke="#222" '
                   f'stroke-width="2.6"/><text x="36" y="60" font-family="Andika, sans-serif" font-size="50" font-weight="700" '
                   f'text-anchor="middle">{n}</text></g>' for i, n in enumerate(nums))


def ten_boxes(x0, y0):
    return f'<g transform="translate({x0},{y0})">' + ''.join(
        f'<rect x="{4 + 56 * c}" y="{4 + 56 * r}" width="56" height="56" fill="#fefefe" stroke="#222" stroke-width="2.6"/>'
        for r in range(2) for c in range(5)) + '</g>'


def choices(*xs):
    return '<p class="choices">' + ''.join(f'<span class="ch">{x}</span>' for x in xs) + '</p>'


# ---------- Option 3, Fractions K: 4 new questions (2 new key skills). Answers: 3 A, 4 four, 5 A and C, 6 three and three.
def fk_new():
    q3 = svg(520, 200, 640,
             poly([(20, 80), (130, 190), (20, 190)]) + poly([(52, 66), (162, 66), (162, 176)]) +
             '<line x1="206" y1="20" x2="206" y2="196" stroke="#9aa3ad" stroke-width="2" stroke-dasharray="7 7"/>' +
             label(305, 30, 'A') + poly([(250, 46), (360, 46), (360, 156), (250, 156)]) +
             label(445, 30, 'B') + '<circle cx="445" cy="101" r="55" fill="#8ec5ee" stroke="#222" stroke-width="4"/>')
    q4 = svg(200, 200, 250,
             poly([(20, 20), (180, 20), (180, 180), (20, 180)]) +
             '<line x1="100" y1="20" x2="100" y2="180" stroke="#222" stroke-width="4"/><line x1="20" y1="100" x2="180" y2="100" stroke="#222" stroke-width="4"/>')
    q5 = svg(452, 164, 640, label(64, 30, 'A') + plate(64, 104, 3) + label(226, 30, 'B') + plate(226, 104, 4) + label(388, 30, 'C') + plate(388, 104, 3))
    q6 = svg(452, 220, 600, ''.join(date(126 + 40 * i, 24) for i in range(6)) + plate(120, 142, 0, 70) + plate(332, 142, 0, 70))
    r = lambda c: f'<div class="row">{c}</div>'
    p2 = r(cell(3, 'K.G.B.6', 'Put the 2 triangles together. Circle the shape they make.', q3)) + \
         r(cell(4, 'K.G.B.6', 'Count the small squares in the big square. Circle the number.', q4, choices(2, 3, 4)))
    p3 = r(cell(5, 'K.CC.C.6', 'Count the dates on each plate. Circle the 2 plates that are equal.', q5)) + \
         r(cell(6, 'K.OA.A.3', 'Share the 6 dates. Draw the same number on each plate.', q6))
    return p2, p3


# ---------- Option 3, Operations and Algebra PK: 2 new questions (1 new key skill). Answers: 5 three, 6 five boxes.
def oa_new():
    q5 = svg(320, 280, 310.929,
             marble(70, 84, '#e8524a', 26) + marble(128, 84, '#5b8def', 26) + marble(256, 84, '#3fae5a', 26) +
             '<line x1="216" y1="84" x2="176" y2="84" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
             '<polygon points="166,84 184,73 184,95" fill="#222"/>' + cards([2, 3, 4], 30, 196))
    q6 = svg(290, 268, 310.929,
             ''.join(marble(34 + 50 * i, 76, '#e8524a') for i in range(3)) + ''.join(marble(206 + 50 * i, 76, '#5b8def') for i in range(2)) +
             ten_boxes(1, 148))
    return ('<div class="row">' + cell(5, 'K.OA.A.1', 'There are 2 marbles. 1 more comes. Count them all. Circle the number.', q5, full=False) +
            cell(6, 'K.OA.A.1', '3 red marbles and 2 blue marbles. Color a box for each marble.', q6, full=False) + '</div>')


def build_sources():
    S = {}
    # ----- Fractions K
    kh, kb, kp, kl = load('rung-fractions-decimals-percentages-k')
    gh, gb, gp, gl = load('rung-fractions-decimals-percentages-g1')
    S['3-fractions-k-opt1'] = doc(kh, kb, [(kl, '', kp)])
    first = chip_bars(tag(renum(header_from(kp[0], gp[0]), page=1, of=6, score=14), 'K step'), 'Kindergarten step', CHIP['K'])
    rest = [chip_bars(renum(no_score(p) if i == 0 else p, dq=2, ds=1, page=i + 2, of=6), 'Grade 1 step', '#E86A5C') for i, p in enumerate(gp)]
    S['3-fractions-k-opt2'] = doc(gh, gb, [(kl, VARS['gk'], [first]), (gl, '', rest)])
    p2, p3 = fk_new()
    S['3-fractions-k-opt3'] = doc(kh, kb, [(kl, '', [renum(kp[0], page=1, of=3, score=6), new_page(kp[0], 2, 2, p2, 2, 3), new_page(kp[0], 3, 3, p3, 3, 3)])])
    # ----- Operations and Algebra PK (the ladder goes PK4 then Grade 2: there is no K or Grade 1 step)
    ph, pb, pp, pl = load('rung-operations-algebra-pk')
    gh, gb, gp, gl = load('rung-operations-algebra-g2')
    S['3-oa-pk-opt1'] = doc(ph, pb, [(pl, '', pp)])
    moved = [chip_bars(tag(renum(header_from(p, gp[0]), page=i + 1, of=5, score=10), 'PK4 step'), 'PK4 step', CHIP['PK']) for i, p in enumerate(pp)]
    rest = [chip_bars(renum(no_score(p) if i == 0 else p, dq=4, ds=2, page=i + 3, of=5), 'Grade 2 step', '#9AB88B') for i, p in enumerate(gp)]
    S['3-oa-pk-opt2'] = doc(gh, gb, [(pl, VARS['gpk'], moved), (gl, '', rest)])
    S['3-oa-pk-opt3'] = doc(ph, pb, [(pl, '', [renum(pp[0], page=1, of=3, score=6), renum(pp[1], page=2, of=3), new_page(pp[0], 3, 3, oa_new(), 3, 3)])])
    for k, v in S.items():
        bad = [w for w in ('—', 'lots of', ' hop', 'Test', 'test', 'ntervention', 'eteach') if w in re.sub(r'<style.*?</style>', '', v[v.index('<body'):], flags=re.S)]
        assert not bad, (k, bad)
        open(os.path.join(SRC, k + '.html'), 'w', encoding='utf-8').write(v)
    return list(S)


def render_pages(name):
    """-> [(png path, [(kind, y0 fraction, y1 fraction, 'question numbers')])] one per page"""
    d = HTML(os.path.join(SRC, name + '.html')).render()
    pdf = os.path.join(TMP, name + '.pdf'); d.write_pdf(pdf)
    subprocess.run(['pdftoppm', '-r', '150', '-png', pdf, os.path.join(TMP, name)], check=True)
    out = []
    for i, pg in enumerate(d.pages):
        tags = {}
        def walk(b):
            el = getattr(b, 'element', None)
            if el is not None and el.get('data-tag') and 'cell' in (el.get('class') or ''):
                n = re.search(r'youdo-(\d+)', el.get('data-q')).group(1)
                k = (el.get('data-tag'), round(b.position_y / pg.height, 3), round((b.position_y + b.margin_height()) / pg.height, 3))
                tags.setdefault(k, set()).add(int(n) + 1)
                return
            for c in getattr(b, 'children', None) or []: walk(c)
        walk(pg._page_box)
        png = [f for f in sorted(os.listdir(TMP)) if re.fullmatch(re.escape(name) + r'-0*%d\.png' % (i + 1), f)][0]
        out.append((os.path.join(TMP, png), [(k[0], k[1], k[2], ', '.join(map(str, sorted(v)))) for k, v in sorted(tags.items(), key=lambda x: x[0][1])]))
    return out


# ---------- the comparison sheet
PW, GUT = 418, 54                       # big page width and the tag gutter on its left, CSS px
PH = PW * 297 / 210
SW = 212; SH = SW * 297 / 210           # small page (the pages an option does not change)


def big(pages, i, n, note=''):
    png, tags = pages[i]
    t = ''.join(f'<div class="tg tg-{"new" if k == "new" else "mv"}" style="top:{y0 * PH + 6:.1f}px;height:{(y1 - y0) * PH - 12:.1f}px">'
                f'<b>{"NEW" if k == "new" else "FROM"}</b><span>{"" if k == "new" else H.escape(k.replace(" step", "")) + "<br>"}{"Q" + q.replace(", ", "<br>Q")}</span></div>'
                for k, y0, y1, q in tags)
    return (f'<div class="pg"><div class="pgc">Page {i + 1} of {n}{note}</div><div class="pgw">{t}'
            f'<img src="file://{png}" style="width:{PW}px;height:{PH:.1f}px"></div></div>')


def small(pages, i, n):
    return f'<div class="sp"><div class="pgc">Page {i + 1} of {n}</div><img src="file://{pages[i][0]}" style="width:{SW}px;height:{SH:.1f}px"></div>'


def ladder(rungs, merged=None, was=None):
    """rungs: [(grade short, lessons)]; merged: index of the pill that now holds two steps"""
    pills = ''.join(f'<span class="ld{" ld-m" if i == merged else ""}"><b>{H.escape(g)}</b><small>{n} lesson{"s" if n != 1 else ""}</small></span>'
                    + ('<i class="lda"></i>' if i < len(rungs) - 1 else '') for i, (g, n) in enumerate(rungs))
    head = f'<b>{len(rungs)} grade steps</b>' + (f' <span class="was">(was {was})</span>' if was else ' <span class="was">(no change)</span>')
    return f'<div class="lad"><div class="ladh">Pathway ladder: {head}</div><div class="ldr">{pills}</div></div>'


def sheet(title, sub, cols):
    """cols: [(heading, pick?, pages html, ladder html, fact count, catch)]"""
    hs = ''.join(f'<td class="c{i} hd{" pick" if c[1] else ""}">{H.escape(c[0])}</td>' for i, c in enumerate(cols))
    ps = ''.join(f'<td class="c{i} pgs{" pick" if c[1] else ""}">{c[2]}</td>' for i, c in enumerate(cols))
    ls = ''.join(f'<td class="c{i} ldc{" pick" if c[1] else ""}">{c[3]}</td>' for i, c in enumerate(cols))
    fs = ''.join(f'<td class="c{i} fc{" pick" if c[1] else ""}"><p class="cnt">{H.escape(c[4])}</p><p class="catch"><b>The catch:</b> {H.escape(c[5])}</p></td>'
                 for i, c in enumerate(cols))
    fonts = os.path.join(ROOT, 'home', 'fonts.css')
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{fonts}"><style>
*{{box-sizing:border-box}} html,body{{margin:0;padding:0}}
body{{font-family:"Archivo","Helvetica Neue",Helvetica,Arial,sans-serif;color:#1A1614;background:#EDE8DE;font-size:16px;line-height:1.35;padding:24px 14px 6px}}
h1{{margin:0 12px;font-size:38px;line-height:1.1}} .sub{{margin:4px 12px 14px;font-size:21px;color:#3B322A}}
table.cmp{{width:100%;table-layout:fixed;border-collapse:separate;border-spacing:12px 0}}
td{{vertical-align:top;padding:0}}
td.hd{{font-size:29px;font-weight:800;color:#fff;background:#5B5148;padding:10px 16px;border-radius:14px 14px 0 0}}
td.hd.pick{{background:#0F7C7A}}
td.pgs,td.ldc,td.fc{{background:#FBF7EF;border-left:2px solid #5B5148;border-right:2px solid #5B5148;padding:12px 12px 4px}}
td.pick.pgs,td.pick.ldc,td.pick.fc{{border-color:#0F7C7A}}
td.fc{{border-bottom:2px solid #5B5148;border-radius:0 0 14px 14px;padding-bottom:14px}} td.pick.fc{{border-bottom-color:#0F7C7A}}
.pgrow{{white-space:nowrap}} .pg{{display:inline-block;vertical-align:top;margin:0 0 12px}}
.pgc{{font-size:14px;font-weight:700;color:#6B6158;letter-spacing:.03em;text-transform:uppercase;margin:0 0 4px {GUT}px}}
.sp .pgc{{margin-left:0;font-size:12.5px}}
.pgw{{position:relative;padding-left:{GUT}px}} .pgw img,.sp img{{display:block;background:#fff;border:1px solid #B9B0A0}}
.tg{{position:absolute;left:2px;width:{GUT - 6}px;border-radius:8px 0 0 8px;text-align:center;font-size:12px;line-height:1.2;padding-top:8px}}
.tg b{{display:block;font-size:13px;letter-spacing:.04em}} .tg span{{display:block;font-weight:700;margin-top:2px}}
.tg-new{{background:#FFD84A;border:2px solid #B98A14;border-right:0;color:#4A3300}}
.tg-mv{{background:#CFE3FA;border:2px solid #1565C0;border-right:0;color:#0D3C73}}
.none{{display:inline-block;vertical-align:top;width:{PW}px;height:{PH * .42:.0f}px;margin:22px 0 0 {GUT - 10}px;border:2px dashed #B9B0A0;border-radius:14px;
  color:#6B6158;font-size:19px;padding:26px 22px;white-space:normal}}
.rest{{margin:2px 0 10px;padding:8px 0 0;border-top:1px dashed #B9B0A0}} .rest>p{{margin:0 0 6px;font-size:16.5px;color:#3B322A}}
.sp{{display:inline-block;vertical-align:top;margin-right:10px}} .sp:last-child{{margin-right:0}}
.lad{{background:#fff;border:1px solid #D6CDBD;border-radius:12px;padding:8px 12px 10px}}
.ladh{{font-size:18px;margin-bottom:6px}} .was{{color:#6B6158;font-weight:500}}
.ldr{{white-space:nowrap}}
.ld{{display:inline-block;vertical-align:middle;min-width:74px;text-align:center;border:2px solid #0F7C7A;border-radius:10px;background:#E6F4F3;padding:4px 8px}}
.ld b{{display:block;font-size:19px}} .ld small{{display:block;font-size:13px;color:#3B322A}}
.ld-m{{background:#CFE3FA;border-color:#1565C0}}
.lda{{display:inline-block;vertical-align:middle;width:14px;height:3px;background:#0F7C7A}}
.cnt{{margin:0;font-size:22px;font-weight:800}} .catch{{margin:6px 0 0;font-size:19px;line-height:1.35;color:#3B322A}}
.key{{margin:10px 12px 0;font-size:16.5px;color:#3B322A}} .key i{{display:inline-block;vertical-align:middle;width:44px;height:20px;border-radius:5px;margin:0 6px 0 14px}}
</style></head><body><h1>{H.escape(title)}</h1><p class="sub">{H.escape(sub)}</p>
<table class="cmp"><tr>{hs}</tr><tr>{ps}</tr><tr>{ls}</tr><tr>{fs}</tr></table>
<p class="key">Margin tags sit outside the page and do not print:<i style="background:#FFD84A;border:2px solid #B98A14"></i>a question written by hand
<i style="background:#CFE3FA;border:2px solid #1565C0"></i>a question moved in from the short check. Every page: real print layout, the Before form, 7 mm circled numbers, CCSS code on each question.</p>
</body></html>'''


def row(*xs): return '<div class="pgrow">' + ''.join(xs) + '</div>'


def main():
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    P = {n: render_pages(n) for n in build_sources()}
    counts = {n: len(v) for n, v in P.items()}
    assert counts == {'3-fractions-k-opt1': 1, '3-fractions-k-opt2': 6, '3-fractions-k-opt3': 3, '3-oa-pk-opt1': 2, '3-oa-pk-opt2': 5, '3-oa-pk-opt3': 3}, counts
    a, b, c = P['3-fractions-k-opt1'], P['3-fractions-k-opt2'], P['3-fractions-k-opt3']
    fk = sheet('Decision 3: the Kindergarten Fractions step check is short',
               'Fractions, Decimals and Percentages, Kindergarten step. Today: 2 questions on 1 key skill, because the step has 1 lesson (Equal parts).', [
        ('Option 1: keep as is (my pick)', True,
         row(big(a, 0, 1), '<div class="none">No page 2.<br>The whole step check is this one page.</div>'),
         ladder([('K', 1), ('G1', 9), ('G2', 2), ('G3', 25), ('G4', 51), ('G5', 40)]),
         '2 questions, 1 key skill, 1 page.',
         'the 80% bar means both questions must be right. One miss is 50%, so the student stays on the step.'),
        ('Option 2: fold into the Grade 1 check', False,
         row(big(b, 0, 6), big(b, 1, 6)) + '<div class="rest"><p>Pages 3 to 6: the Grade 1 questions as today, now numbered 7 to 14 (Skills 4 to 7).</p>'
         + ''.join(small(b, i, 6) for i in range(2, 6)) + '</div>',
         ladder([('K + G1', 10), ('G2', 2), ('G3', 25), ('G4', 51), ('G5', 40)], merged=0, was=6),
         '14 questions, 7 key skills, 6 pages (Grade 1 today: 12, 6 and 5).',
         'the Kindergarten step loses its own stop. A student who only needs Equal parts must also pass halves and quarters of 16 before moving on.'),
        ('Option 3: write new questions', False,
         row(big(c, 0, 3), big(c, 1, 3)) + row(big(c, 2, 3)),
         ladder([('K', 1), ('G1', 9), ('G2', 2), ('G3', 25), ('G4', 51), ('G5', 40)]),
         '6 questions, 3 key skills, 3 pages (the size of the Grade 2 and Grade 3 checks).',
         'the step still has 1 lesson, so Skills 2 and 3 are checked but not taught on it. 4 new questions for each of the 3 forms (12 in all, plus keys), kept by hand outside the builder.'),
    ])
    a, b, c = P['3-oa-pk-opt1'], P['3-oa-pk-opt2'], P['3-oa-pk-opt3']
    oa = sheet('Decision 3: the PK4 Operations and Algebra step check is short',
               'Operations and Algebra, PK4 step. Today: 4 questions on 2 key skills, because the step has 2 lessons. The next step on this ladder is Grade 2 (no K or Grade 1 step).', [
        ('Option 1: keep as is (my pick)', True,
         row(big(a, 0, 2), big(a, 1, 2)),
         ladder([('PK4', 2), ('G2', 2), ('G3', 4), ('G4', 4), ('G5', 13)]),
         '4 questions, 2 key skills, 2 pages.',
         'the 80% bar means all 4 must be right. One miss is 75%, so the student stays on the step.'),
        ('Option 2: fold into the Grade 2 check', False,
         row(big(b, 0, 5), big(b, 1, 5)) + '<div class="rest"><p>Pages 3 to 5: the Grade 2 questions as today, now numbered 5 to 10 (Skills 3 to 5).</p>'
         + ''.join(small(b, i, 5) for i in range(2, 5)) + '</div>',
         ladder([('PK4 + G2', 4), ('G3', 4), ('G4', 4), ('G5', 13)], merged=0, was=5),
         '10 questions, 5 key skills, 5 pages (Grade 2 today: 6, 3 and 3).',
         'PK4 counting shares a paper with Grade 2 word problems (72 minus 35). A PK4 student would have to pass Grade 2 skills to finish, so the PK4 step loses its own stop.'),
        ('Option 3: write new questions', False,
         row(big(c, 0, 3), big(c, 1, 3)) + row(big(c, 2, 3)),
         ladder([('PK4', 2), ('G2', 2), ('G3', 4), ('G4', 4), ('G5', 13)]),
         '6 questions, 3 key skills, 3 pages (the size of the Grade 2 to Grade 4 checks).',
         'the step still has 2 lessons, so Skill 3 (joining) is checked but not taught on it. 2 new questions for each of the 3 forms (6 in all, plus keys), kept by hand outside the builder.'),
    ])
    outs = []
    for name, htm in (('3-short-step-check-fractions-k', fk), ('3-short-step-check-oa-pk', oa)):
        assert '—' not in htm
        src = os.path.join(SRC, name + '.html'); open(src, 'w', encoding='utf-8').write(htm)
        png = os.path.join(OUT, name + '.png')
        subprocess.run([sys.executable, RENDER, src, png, '3000'], check=True)
        outs.append(png)
    try:
        os.makedirs(SHARE, exist_ok=True)
        for p in outs: shutil.copy(p, SHARE)
        print('copied to', SHARE)
    except OSError as e:
        print('not copied:', e)


if __name__ == '__main__':
    main()
