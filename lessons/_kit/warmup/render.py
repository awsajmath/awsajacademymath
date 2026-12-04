"""Render warm-up and homework papers for the Counting and Place Value pilot (not wired into the site yet).

python3 -m warmup.render [slug ...]      (run from lessons/_kit; default: every CPV lesson)
Writes handoff/warmup-audit/pilot/papers/<slug>/warmup.html, homework.html (Core, Support, both keys, teacher wording,
sources) and warmup-core.json, warmup-support.json, homework-core.json, homework-support.json (awsaj-paper/1 items for the paper player), plus pilot/index.html (the
Warm-up and Homework buttons as a mockup of the lesson row and the lesson page).

DESIGN_RULES: joined digit box per number (thick border, gray dashed dividers, grade size; shrunk only to stay on one
line); numbers run straight through; choices that ARE the question are circled in place (big, centered, side by
side, no letters); an A, B, C list only for answers to work out; the focus picture is centered and the largest thing
on its card; no strand tags on the student paper; no grade printed (rung papers print only the lesson name).
"""
import html
import json
import os
import re
import sys

from . import data as D
from . import scheduler as S

ROOT = os.path.abspath(os.path.join(D.KIT, '..', '..'))
OUT = os.path.join(ROOT, 'handoff', 'warmup-audit', 'pilot')
FONTS = '../../../../../lessons/_kit/fonts'
BLUE, ORANGE, PURPLE, GREEN, RED = '#1F4E8C', '#D9731A', '#6B4FBB', '#2E7D32', '#C62828'
BOXMM = {'PK': 20, 'K': 20, 'G1': 15, 'G2': 15, 'G3': 12, 'G4': 12, 'G5': 12}
PART = {'recent': 'This year: recent lesson', 'earlier': 'Earlier this year', 'before': 'Earlier years, another domain',
        'prereq': "Today's prerequisite", 'today': "Today's lesson"}

CSS = """
@font-face{font-family:Andika;src:url(FONTS/andika-latin-400-normal.woff)}
@font-face{font-family:Andika;font-weight:700;src:url(FONTS/andika-latin-700-normal.woff)}
@font-face{font-family:Lexend;font-weight:700;src:url(FONTS/lexend-latin-700-normal.woff)}
*{box-sizing:border-box}
body{margin:0;background:#8a8a8a;font-family:Andika,sans-serif;color:#111}
.page{width:210mm;height:297mm;margin:8mm auto;background:#fff;padding:10mm 11mm 12mm;position:relative;overflow:hidden;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:15px;align-items:flex-end}
.top span.l{flex:1;border-bottom:1.5px solid #222;margin:0 6mm 0 2mm;height:16px}
.top span.d{width:38mm;border-bottom:1.5px solid #222;margin-left:2mm;height:16px}
h1{font-family:Lexend,sans-serif;font-size:21px;text-align:center;margin:4mm 0 1mm}
.sub{text-align:center;font-size:12.5px;color:#555;margin-bottom:2mm}
.lvl{position:absolute;right:11mm;top:22mm;font-family:Lexend;font-size:12px;border:1.5px solid BLUE;color:BLUE;border-radius:10px;padding:1px 9px}
.tag{position:absolute;left:11mm;top:22mm;font-family:Lexend;font-size:12px;color:#fff;border-radius:10px;padding:1px 9px}
.rule{border-top:2px solid #222;margin:0 0 3mm}
.band{color:#fff;font-family:Lexend;font-weight:700;font-size:16px;padding:1.6mm 4mm;margin:1mm 0 2mm;display:flex;justify-content:space-between;align-items:center}
.score{font-family:Andika;font-weight:400;font-size:14px;display:flex;align-items:center;gap:2mm}
.score b{display:inline-flex;width:10mm;height:8mm;background:#fff;border:2px solid #222;border-radius:3px;color:RED;align-items:center;justify-content:center;font-size:16px}
.row{display:flex;gap:2.5mm}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.card{border:1.6px solid BLUE;padding:2mm 2.5mm 2.5mm 10.5mm;position:relative;display:flex;flex-direction:column;min-width:0}
.row .card{flex:1;align-items:center;padding:7.5mm 1mm 2mm}
.n{position:absolute;left:2mm;top:2mm;display:inline-flex;width:7mm;height:7mm;border-radius:50%;background:BLUE;color:#fff;font-weight:700;font-size:13.5px;align-items:center;justify-content:center}
.row .n{width:5.6mm;height:5.6mm;font-size:11.5px;left:1.3mm;top:1.3mm}
.q{font-size:21px;line-height:1.25;min-height:7mm}
.fact{white-space:nowrap;margin:0 0 1.5mm;text-align:center}
.vis{display:flex;justify-content:center;align-items:center;margin:2mm 0;flex:1}
.vis svg{max-width:100%;height:auto}
.ans{display:flex;justify-content:center;align-items:flex-end;white-space:nowrap;margin-top:auto;padding-top:1.5mm}
.jb{display:inline-flex;border:2.5px solid #222;border-radius:3px;background:#fff}
.dc{position:relative;display:inline-flex;align-items:center;justify-content:center;font-weight:700;color:RED}
.dc .cm{position:absolute;left:-1.5mm;bottom:-4.2mm;font-size:28px;line-height:1;color:#111;font-weight:700;z-index:2}
.ch{margin-top:auto;display:flex;flex-direction:column;gap:1.2mm;padding-top:1.5mm}
.opt{display:flex;align-items:center;gap:3.5mm;font-size:23px}
.lt{display:inline-flex;width:8mm;height:8mm;border-radius:50%;border:1.6px solid BLUE;color:BLUE;font-family:Lexend;font-weight:700;font-size:13px;align-items:center;justify-content:center;flex:none}
.lt.ok{border:2.6px solid RED;color:RED;background:#fde8e8}
.circ{display:flex;justify-content:space-evenly;align-items:center;gap:3mm;margin:auto 0;flex-wrap:nowrap}
.circ.stack{flex-direction:column;align-items:flex-start;gap:3mm;margin-left:4mm}
.circ>div{padding:1.5mm 2mm;border:3px solid transparent;border-radius:50%;display:flex;align-items:center;justify-content:center;min-width:0}
.circ>div.ok{border-color:RED}
.circ.stack>div{border-radius:14px}
.g3 .circ>div{padding:1mm .6mm}
.g3 .circ span{font-size:26px !important}
.sign{font-size:30px;text-align:center;margin:auto 0;white-space:nowrap}
.sign span{display:inline-flex;width:11mm;height:11mm;border:1.6px solid #222;border-radius:50%;vertical-align:middle;align-items:center;justify-content:center;color:RED}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05}
.frac i{font-style:normal;border-bottom:2px solid #111;padding:0 1mm}
.frac u{text-decoration:none;padding:0 1mm}
.ld{display:inline-flex;flex-direction:column;align-items:flex-end}
.ld .dv{display:flex;align-items:stretch}
.ld .dv b{font-weight:400;padding-right:1.2mm}
.ld .dv span{border-top:2px solid #111;border-left:2px solid #111;border-top-left-radius:9px;padding:0 1.2mm 0 1.8mm}
.sec{display:flex;align-items:center;gap:2.5mm;font-family:Lexend;font-weight:700;font-size:14.5px;margin:2.5mm 0 1.6mm;color:#333}
.sec .t{color:#fff;border-radius:2mm;padding:1mm 3mm}
.look{border:1.6px dashed BLUE;border-radius:3mm;padding:1.5mm 4mm;display:flex;align-items:center;gap:5mm;font-size:20px}
.look .lb{font-family:Lexend;font-weight:700;color:BLUE;font-size:15px}
.fam{margin-top:auto;border-top:1.5px dashed #999;padding-top:1.5mm;display:flex;gap:5mm;align-items:center;font-size:13px;color:#444}
.fold{flex:1;transform:rotate(180deg);font-size:11px;color:#666;text-align:right;white-space:nowrap;overflow:hidden}
.foot{position:absolute;left:11mm;right:11mm;bottom:3.5mm;font-size:10px;color:#888;display:flex;justify-content:space-between}
.tw{font-size:13px;line-height:1.4}
.tw h2{font-family:Lexend;font-size:15px;margin:3mm 0 1.2mm;color:BLUE}
.tw p{margin:0 0 1.1mm}
.tw .lab{font-family:Lexend;font-weight:700;font-size:11px;letter-spacing:.03em;color:#333;margin-right:1.5mm}
.tw table{border-collapse:collapse;width:100%;font-size:10.5px}
.tw td,.tw th{border:1px solid #bbb;padding:1mm 1.6mm;vertical-align:top;text-align:left}
.tw th{background:#eef2f8;font-family:Lexend;font-size:11px}
.opts{display:flex;flex-wrap:wrap;gap:1.5mm;margin:1mm 0 2mm}
.opts span{border:1.3px solid BLUE;color:BLUE;border-radius:8px;padding:.4mm 2.4mm;font-size:11px}
""".replace('BLUE', BLUE).replace('RED', RED).replace('FONTS', FONTS)

OPTS = ['Additional supports', 'ELL access', 'Tier 2-3 access', 'Concrete / visual access', 'No writing access', 'Show steps', 'Show answer']


# ---------------------------------------------------------------- pieces
def esc(t): return html.escape(str(t), quote=False)


def boxes(value, size, key):
    """One joined box per number (DESIGN_RULES 1, Option 2)."""
    cells, comma = [], False
    for ch in value:
        if ch in ',.':
            comma = ch; continue
        div = '' if not cells else 'border-left:2px dashed #888;'
        cm = f'<span class="cm">{comma}</span>' if comma else ''
        cells.append(f'<span class="dc" style="width:{size:.1f}mm;height:{size:.1f}mm;font-size:{size * 1.9:.0f}px;{div}">{cm}{ch if key else ""}</span>')
        comma = False
    return f'<span class="jb">{"".join(cells)}</span>'


def ndig(v): return len(re.sub(r'[,.]', '', v))


def fit_svg(s, maxw_px, maxh_px, minw_px=0):
    """Scale an SVG so it is as big as the card allows (focus picture rule)."""
    m = re.search(r'width="([0-9.]+)" height="([0-9.]+)"', s)
    if not m: return s
    w, h = float(m.group(1)), float(m.group(2))
    f = min(maxw_px / w, maxh_px / h)
    if minw_px and w * f < minw_px: f = minw_px / w
    return s.replace(m.group(0), f'width="{w * f:.0f}" height="{h * f:.0f}"', 1)


def fact_html(f, size):
    e = f['expr']; form = f.get('form', '')
    if form == 'count':
        return 'How many?'
    if form.startswith('div'):
        a, b = e
        if form == 'div-bar':
            return f'<span class="frac"><i>{a}</i><u>{b}</u></span> ='
        if form == 'div-bracket':
            return None    # drawn with the answer boxes on top
        return f'{a} ÷ {b} ='
    if form == 'seq':
        return esc(e)
    return esc(e) + ' ='


def fact_card(i, f, size, key, card_mm, pich=46):
    ans = f['answer']
    nd = ndig(ans)
    bx = min(size, (card_mm - 3) / max(nd, 1))
    txt = fact_html(f, bx)
    pic = ''
    if f.get('pic') or f.get('form') == 'count':
        from . import items as I
        p = f.get('pic') or ('dots', int(ans))
        k = p[0]
        if k == 'dots': s = I.dot_card(p[1])
        elif k == 'frame2': s = I.ten_frame_two(p[1], p[2], 16)
        elif k == 'framex': s = I.ten_frame_cross(p[1], p[2], 16)
        elif k == 'frames': s = I.frames_row(p[1], 12)
        elif k == 'frames2': s = I.svg.side_by_side(I.ten_frame_two(p[1], 0, 11), I.ten_frame_two(0, p[2], 11), gap=4)
        elif k == 'b10': s = I.svg.base10_hto(0, p[1], p[2], s=5)
        elif k == 'array': s = I.svg.dot_array(p[1], p[2], 6, 15)
        else: s = ''
        if s: pic = f'<div class="vis" style="margin:0 0 1mm">{fit_svg(s, card_mm * 3.2, pich * (1.5 if f.get("form") == "count" else 1))}</div>'
    vis_len = len(re.sub(r'<[^>]+>', '', txt or ''))
    fs = min(24, int(card_mm * 3.6 / max(4, vis_len * .52))) if txt else 24
    if f.get('form') == 'div-bracket':
        a, b = f['expr']
        body = (f'<div class="fact" style="font-size:{fs}px"><span class="ld">{boxes(ans, bx, key)}'
                f'<span class="dv"><b>{b}</b><span>{a}</span></span></span></div>')
        return f'<div class="card"><span class="n">{i}</span>{body}</div>'
    body = f'<div class="fact" style="font-size:{fs}px">{txt}</div>' if txt else ''
    return f'<div class="card"><span class="n">{i}</span>{body}{pic}<div class="ans">{boxes(ans, bx, key)}</div></div>'


def facts_row(facts, grade, key, cols=None, pich=46):
    n = len(facts); cols = cols or n
    card_mm = (188 - (cols - 1) * 2.5) / cols - 2
    size = BOXMM[grade]
    rows, out = [facts[i:i + cols] for i in range(0, n, cols)], ''
    k = 0
    for r in rows:
        cells = ''
        for f in r:
            k += 1; cells += fact_card(k, f, size, key, card_mm, pich)
        out += f'<div class="row" style="margin-bottom:2mm">{cells}</div>'
    return out


def card_html(n, it, size, key, w_mm, h_px=150):
    a = it['answer']; t = a['type']
    maxw = w_mm * 3.6
    q = f'<div class="q">{esc(it["prompt"])}</div>' if t != 'sign' else ''
    pic = ''
    if it.get('picture'):
        if it['skill'] == 'time': ph, pw = h_px * 1.15, maxw * .6
        elif it['skill'] == 'shape': ph, pw = h_px * .75, maxw * .6
        else: ph, pw = h_px * .8, maxw * .92
        pic = f'<div class="vis">{fit_svg(it["picture"], pw, ph)}</div>'
    if t == 'digits':
        nd = ndig(a['value'])
        bx = min(size, (w_mm - 14) / nd)
        body = q + pic + f'<div class="ans">{boxes(a["value"], bx, key)}</div>'
    elif t == 'choice':
        opts = ''.join(f'<div class="opt"><span class="lt{" ok" if key and i == a["right"] else ""}">{"ABC"[i]}</span>{esc(o)}</div>'
                       for i, o in enumerate(a['options']))
        body = q + pic + f'<div class="ch">{opts}</div>'
    elif t == 'circle':
        k = len(a['options'])
        each = (maxw - 26 * k) / k
        cells = ''
        for i, o in enumerate(a['options']):
            o2 = fit_svg(o, each if not a.get('stack') else maxw * .7, h_px * (0.7 if not a.get('stack') else .28)) if o.startswith('<svg') else o
            cells += f'<div class="{"ok" if key and i == a["right"] else ""}">{o2}</div>'
        body = q + f'<div class="circ{" stack" if a.get("stack") else ""}">{cells}</div>'
    elif t == 'sign':
        body = '<div class="q">Write &lt;, &gt; or =.</div>' + f'<div class="sign">{a["left"]:,} <span>{esc(a["value"]) if key else ""}</span> {a["right_n"]:,}</div>'
    else:
        body = q
    return f'<div class="card"><span class="n">{n}</span>{body}</div>'


def page(title, sub, level, body, key, foot, tag=None):
    t = ''
    if key: t = f'<span class="tag" style="background:{RED}">Answer key</span>'
    if tag: t = f'<span class="tag" style="background:{BLUE}">{tag}</span>'
    lv = f'<span class="lvl">{level}</span>' if level else ''
    top = '' if tag else '<div class="top">Name:<span class="l"></span>Date:<span class="d"></span></div>'
    return (f'<div class="page">{top}{t}{lv}<h1>{esc(title)}</h1><div class="sub">{esc(sub)}</div><div class="rule"></div>'
            f'{body}' + (f'<div class="foot"><span>{esc(foot)}</span><span>Awsaj Academy</span></div>' if foot is not None else '') + '</div>')


def doc(title, pages):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{esc(title)}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')


# ---------------------------------------------------------------- papers
def warm_page(W, key):
    g = W['grade']; size = BOXMM[g]
    nf = len(W['facts'])
    score = f'<span class="score">✓ <b>{nf if key else ""}</b> / {nf}</span>'
    body = f'<div class="band" style="background:{ORANGE}">Quick facts{score}</div>' + facts_row(W['facts'], g, key)
    cards = ''.join(card_html(nf + i + 1, c, size, key, 88) for i, c in enumerate(W['cards']))
    body += f'<div class="grid" style="margin-top:1mm">{cards}</div>'
    return page('Warm-up', W['title'], W['level'], body, key, f'{W["level"]}{" · key" if key else ""}')


def home_page(H, key):
    g = H['grade']; size = BOXMM[g]
    nf = len(H['facts'])
    hp = 78 if g in ('PK', 'K') else (82 if H['level'] == 'Support' else 88)
    cols = nf if g in ('PK', 'K') else (4 if nf == 8 else 3)
    body = (f'<div class="sec"><span class="t" style="background:{ORANGE}">1</span>Facts</div>' + facts_row(H['facts'], g, key, cols, 34))
    n0 = nf
    ty = H['this_year']; bf = H['before']
    body += f'<div class="sec"><span class="t" style="background:{GREEN}">2</span>This year</div>'
    body += f'<div class="grid g3">' + ''.join(card_html(n0 + i + 1, c, size, key, 58, hp) for i, c in enumerate(ty)) + '</div>'
    body += f'<div class="sec"><span class="t" style="background:{PURPLE}">3</span>Before</div>'
    cls = 'g3' if len(bf) == 3 else ''
    w = 58 if len(bf) == 3 else 88
    body += f'<div class="grid {cls}">' + ''.join(card_html(n0 + len(ty) + i + 1, c, size, key, w, hp) for i, c in enumerate(bf)) + '</div>'
    answers = [f['answer'] for f in H['facts']] + [ans_text(c) for c in ty + bf]
    fold = '  '.join(f'{i + 1}: {a}' for i, a in enumerate(answers))
    body += (f'<div class="fam"><span>👀 ✏️ 👫</span><span style="border:1.5px solid #999;width:10mm;height:10mm;display:inline-flex;'
             f'align-items:center;justify-content:center;font-size:9px">QR</span><span class="fold">{esc(fold)}</span></div>')
    return page('Homework', H['title'], H['level'], body, key, None)


def ans_text(c):
    a = c['answer']
    if a['type'] == 'digits': return a['value']
    if a['type'] == 'choice': return 'ABC'[a['right']]
    if a['type'] == 'circle': return ['1st', '2nd', '3rd', '4th'][a['right']]
    if a['type'] == 'sign': return a['value']
    return ''


def line(lab, txt): return f'<p><span class="lab">{lab}:</span>{txt}</p>'


def teacher(kind, P, slug):
    """P = {'Core': paper, 'Support': paper}. Same labels as the lesson notes: STUDENTS / SAY / DO / WATCH FOR / ELL / TIER 2."""
    C, Sp = P['Core'], P['Support']
    opts = '<div class="opts">' + ''.join(f'<span>{o}</span>' for o in OPTS) + '</div>'
    head = ('<p><b>On the site every problem has the lesson problem buttons</b> (the lesson code is reused; Show steps comes '
            'from the tools-frame branch):</p>' + opts)
    if kind == 'warm':
        nf_c, nf_s = len(C['facts']), len(Sp['facts'])
        b = ('<h2>Launch (1 minute)</h2>' + line('STUDENTS', 'Warm-up time. Pencils ready.')
             + line('SAY', '“Top row: quick facts. Then the big boxes.”')
             + line('DO', 'Give each student Core or Support (your choice per student).')
             + '<h2>Quick facts (2 minutes)</h2>'
             + line('SAY', '“Ready, go!” Stop at 2 minutes: “Pencils down.”')
             + line('DO', 'Read the answers. Students tick each fact, count the ticks and write the score in the ✓ box.')
             + line('SAY', '“Beat your own score.” No ranking, no race. Accuracy first, then speed.')
             + line('ELL / TIER 2', f'Support has {nf_s} facts with pictures that show the numbers. Fix a wrong fact with the strategy: '
                    '“Make 10”, “Double”, “Count on”.')
             + line('WATCH FOR', 'Finger counting on a fact from an earlier week: note it for the class “tricky” list.')
             + f'<h2>Review cards (2 minutes)</h2>')
        rows = ''
        for i, (c, s) in enumerate(zip(C['cards'], Sp['cards'])):
            rows += (f'<tr><td>{nf_c + i + 1} / {nf_s + i + 1}</td><td>{PART[c["part"]]}</td><td>{esc(c["teacher"]["say"])}</td>'
                     f'<td>{esc(c["teacher"]["stuck"])} Reteach: <i>{esc(c["reteach"])}</i>.</td></tr>')
        t = f'<table><tr><th>Box (Core / Support)</th><th>Part</th><th>SAY</th><th>WATCH FOR: if stuck, say or show … (reteach)</th></tr>{rows}</table>'
        last = len(C['cards'])
        e = ('<h2>Go over (1 minute)</h2>' + line('DO', 'Answer slides; Show steps for anyone who missed one. Students tick or fix in the box.')
             + line('DO', f'Box {nf_c + last} (Support {nf_s + last}) is today’s prerequisite. If 3 or more miss it, teach its reteach page before the lesson.')
             + line('DO', 'Record nothing. The warm-up is practice; the Weekly quiz is the assessment.'))
        body = head + b + t + e
    else:
        b = ('<h2>Send it home (end of the lesson, 2 minutes)</h2>'
             + line('SAY', '“Homework. 1 facts. 2 this year. 3 before.” Point to each colored number.')
             + line('DO', 'Choose Core or Support per student.')
             + line('DO', 'Family strip: 👀 look, ✏️ write, 👫 together. Answers upside down at the bottom; fold them under. '
                    'The QR code opens the read-aloud page only when the high-quality voice is ready.')
             + '<h2>When it comes back (next lesson, 3 minutes)</h2>'
             + line('DO', 'Students check part 1 with the answer slide and count their ticks (“beat your own score”).')
             + line('WATCH FOR', 'A missed prerequisite (part 2): reteach it in the next warm-up. A missed part 3: note the domain.')
             + line('DO', 'Record nothing. Homework is optional; nothing core depends on it.'))
        rows = ''
        nfc, nfs = len(C['facts']), len(Sp['facts'])
        cc = C['this_year'] + C['before']; ss = Sp['this_year'] + Sp['before']
        for i in range(max(len(cc), len(ss))):
            c = cc[i] if i < len(cc) else None; s = ss[i] if i < len(ss) else None
            ref = c or s
            nums = f'{nfc + i + 1 if c else "–"} / {nfs + i + 1 if s else "–"}'
            rows += (f'<tr><td>{nums}</td><td>{PART[ref["part"]]}</td><td>{esc(ref["teacher"]["say"])}</td>'
                     f'<td>{esc(ref["teacher"]["stuck"])} Reteach: <i>{esc(ref["reteach"])}</i>.</td></tr>')
        body = head + b + f'<h2>Each problem</h2><table><tr><th>Box (Core / Support)</th><th>Part</th><th>SAY</th><th>WATCH FOR: if stuck … (reteach)</th></tr>{rows}</table>'
    return page('Teacher wording', f'{C["title"]} · {C["grade"]} · week {C["week"]} (Standard)', None, f'<div class="tw">{body}</div>', False,
                'teacher', tag='Teacher')


def sources(kind, P):
    out = ''
    for lv in ('Core', 'Support'):
        X = P[lv]
        rows = ''
        k = 0
        for f in X['facts']:
            k += 1
            ex = f['expr'] if isinstance(f['expr'], str) else f'{f["expr"][0]} ÷ {f["expr"][1]} ({f["form"][4:]})'
            rows += f'<tr><td>{k}</td><td>Quick facts, {f["role"]}</td><td>{esc(ex)} = {f["answer"]}. {esc(f["stage_name"])} ({esc(f["src"])})</td></tr>'
        items = X['cards'] if kind == 'warm' else X['this_year'] + X['before']
        for c in items:
            k += 1
            src = c['source_title'] + (f' ({c["source_grade"]})' if c.get('source_step') else '')
            rows += f'<tr><td>{k}</td><td>{PART[c["part"]]}</td><td>{esc(src)}. Answer: {esc(ans_text(c))}. {esc(c["mistakes"])}</td></tr>'
        out += f'<h2>{lv}</h2><table><tr><th>#</th><th>Part</th><th>Source, answer, the mistake behind wrong answers</th></tr>{rows}</table>'
    return page('Sources and mistakes', P['Core']['title'], None, f'<div class="tw">{out}</div>', False, 'teacher', tag='Teacher')


def _fact_item(n, f, slug, kind):
    e, form = f['expr'], f.get('form', '')
    if form.startswith('div'):
        a, b = e; prompt = f'{a} ÷ {b} ='
        display = {'div-sign': 'sign', 'div-bar': 'fraction-bar', 'div-bracket': 'long-division-bracket'}[form]
    elif form == 'count':
        prompt, display = 'How many?', 'picture'
    else:
        prompt, display = (e if form == 'seq' else f'{e} ='), 'sign'
    it = {'id': f'{slug}-{kind}-f{n}', 'n': n, 'prompt': prompt, 'kind': 'number', 'boxes': ndig(f['answer']),
          'display': display, 'read_aloud': f'Say: "{prompt.replace("=", "equals").replace("÷", "divided by").replace("×", "times")}"',
          'teacher': {'say': f'{f["stage_name"]} ({f["role"]}).'},
          'fluency': {'stage': f['stage'], 'name': f['stage_name'], 'source': f['src'], 'role': f['role']},
          'answer': f['answer'], 'paper_answer': f['answer']}
    return it


def _item(n, c, slug, kind):
    a = c['answer']; t = a['type']
    it = {'id': f'{slug}-{kind}-{n}', 'n': n, 'prompt': c['prompt'], 'read_aloud': f'Say: "{c["read_aloud"]}"',
          'source_lesson': {'title': c['source_title'], 'url': f'lessons/{c["source_step"]}/' if c.get('source_step') else None, 'problem': PART[c['part']]},
          'teacher': {'say': c['teacher']['say'], 'if_stuck': c['teacher']['stuck'] + f' Reteach: {c["reteach"]}.'},
          'part': c['part']}
    if c.get('picture'): it['svg'] = c['picture']
    if t == 'digits':
        it.update(kind='number', boxes=ndig(a['value']), answer=a['value'], paper_answer=a['value'])
    elif t == 'choice':
        it.update(kind='choice', choices=a['options'], answer=a['options'][a['right']], paper_answer='ABC'[a['right']],
                  mistakes={o: c['mistakes'] for i, o in enumerate(a['options']) if i != a['right']})
    elif t == 'circle':
        it.update(kind='circle', choices=a['options'], answer=a['right'], paper_answer=['1st', '2nd', '3rd', '4th'][a['right']],
                  layout='stack' if a.get('stack') else 'side-by-side', mistakes=c['mistakes'])
    elif t == 'sign':
        it.update(kind='text', answer_line=f'{a["left"]:,} ___ {a["right_n"]:,}', answer=a['value'], paper_answer=a['value'])
    it['mistakes'] = it.get('mistakes') or c['mistakes']
    return it


def paper_json(kind, X, slug):
    """The paper player's generic shape (handoff/assessment-player/PAPER_ITEM_FORMAT.md, awsaj-paper/1)."""
    n = 0
    facts = []
    for f in X['facts']:
        n += 1; facts.append(_fact_item(n, f, slug, kind))
    if kind == 'warm-up':
        groups = [('Quick facts', ORANGE, facts), ('Review', BLUE, X['cards'])]
    else:
        groups = [('Facts', ORANGE, facts), ('This year', GREEN, X['this_year']), ('Before', PURPLE, X['before'])]
    sections = []
    for title, col, items in groups:
        out = []
        for c in items:
            if 'fluency' in c: out.append(c); continue
            n += 1; out.append(_item(n, c, slug, kind))
        sections.append({'title': title, 'color': col, 'items': out})
    base = f'handoff/warmup-audit/pilot/papers/{slug}/{"warmup" if kind == "warm-up" else "homework"}.html'
    teacher = ({'launch': ['Say: "Warm-up time. Pencils ready."', 'Say: "Top row: quick facts. Then the big boxes."'],
                'routine': ['Quick facts: "Ready, go!" 2 minutes. Students tick and write their score: beat your own score.',
                            'Then the review cards: 2 minutes.'],
                'access': 'Point, say or write: every answer counts.',
                'going_over': 'Show answer, one step at a time. The last card is today\'s prerequisite: if 3 or more miss it, reteach it first.',
                'next': ['Note facts students count on fingers for the class tricky list.']}
               if kind == 'warm-up' else
               {'launch': ['Say: "Homework. 1 facts. 2 this year. 3 before."'],
                'routine': ['Send it home at the end of the lesson; check part 1 together next lesson.'],
                'access': 'Point, say or write: every answer counts.',
                'going_over': 'Show answer for parts 2 and 3; reteach a missed prerequisite in the next warm-up.',
                'next': ['Homework is optional: record nothing.']})
    return {'format': 'awsaj-paper/1',
            'paper': {'kind': kind, 'title': 'Warm-up' if kind == 'warm-up' else 'Homework', 'subtitle': f'{X["title"]} · {X["level"]}',
                      'grade': X['grade'], 'level': X['level'], 'html': base, 'minutes': 5 if kind == 'warm-up' else 15,
                      'fluency_week': X['week'], 'teacher': teacher},
            'sections': sections}


def strip_svg(it):
    """Item JSON for the player: pictures stay as SVG strings; nothing else is HTML."""
    return it


def build(slug, out=OUT):
    d = os.path.join(out, 'papers', slug); os.makedirs(d, exist_ok=True)
    Wp = {lv: S.warmup(slug, lv) for lv in ('Core', 'Support')}
    Hp = {lv: S.homework(slug, lv) for lv in ('Core', 'Support')}
    t = Wp['Core']['title']
    open(os.path.join(d, 'warmup.html'), 'w', encoding='utf-8').write(doc(f'{t}: Warm-up', [
        warm_page(Wp['Core'], False), warm_page(Wp['Support'], False), warm_page(Wp['Core'], True), warm_page(Wp['Support'], True),
        teacher('warm', Wp, slug), sources('warm', Wp)]))
    open(os.path.join(d, 'homework.html'), 'w', encoding='utf-8').write(doc(f'{t}: Homework', [
        home_page(Hp['Core'], False), home_page(Hp['Support'], False), home_page(Hp['Core'], True), home_page(Hp['Support'], True),
        teacher('home', Hp, slug), sources('home', Hp)]))
    for lv in ('Core', 'Support'):
        for kind, X in (('warm-up', Wp[lv]), ('homework', Hp[lv])):
            fn = f'{"warmup" if kind == "warm-up" else "homework"}-{lv.lower()}.json'
            json.dump(paper_json(kind, X, slug), open(os.path.join(d, fn), 'w', encoding='utf-8'),
                      ensure_ascii=False, separators=(',', ':'))
    return d


def index(out=OUT):
    """Mockup of the buttons: the lesson row (home page unit list) and the lesson page (player top bar)."""
    P = D.prereq()
    rows, cur = '', None
    for slug, unit, kind in D.cpv_lessons():
        if unit != cur:
            cur = unit; u = D.units()[unit]
            rows += f'<tr class="u"><td colspan="3">{esc(u["grade"])} · {esc(u["name"])} ({unit})</td></tr>'
        t = P[slug]['title']
        rows += (f'<tr><td>{esc(t)}{" <small>(rung step)</small>" if kind == "rung" else ""}</td><td class="b">'
                 f'<span class="pill">🖥 Presentation</span><span class="pill">📄 Student sheet</span>'
                 f'<a class="pill wu" href="papers/{slug}/warmup.html">Warm-up</a><a class="pill hw" href="papers/{slug}/homework.html">Homework</a>'
                 f'</td><td class="w">W{D.week_of(slug) or "?"}</td></tr>')
    page_ = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Warm-up pilot</title><style>
body{{font-family:Andika,system-ui,sans-serif;margin:0;background:#f6f4ef;color:#222}}
.wrap{{max-width:1000px;margin:0 auto;padding:16px}}
h1{{font-size:22px}} .note{{background:#fff8e1;border:1px solid #e0c66a;padding:8px 12px;border-radius:8px;font-size:14px}}
table{{width:100%;border-collapse:collapse;background:#fff;font-size:14px}} td{{border-bottom:1px solid #e6e1d6;padding:6px 8px}}
tr.u td{{background:#0F7C7A;color:#fff;font-weight:700}} .w{{color:#777;width:50px}}
.pill{{display:inline-block;border:1.5px solid #2E7D32;color:#1B5E20;border-radius:14px;padding:2px 10px;margin:2px 4px 2px 0;font-size:13px;text-decoration:none}}
.pill.wu{{border-color:{ORANGE};color:#fff;background:{ORANGE};font-weight:700}} .pill.hw{{border-color:{GREEN};color:#fff;background:{GREEN};font-weight:700}}
.player{{background:#1d2733;color:#fff;border-radius:10px;padding:8px 12px;margin:14px 0;display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:13px}}
.player span{{border:1px solid #556;border-radius:6px;padding:3px 8px}} .player .on{{background:{ORANGE};border-color:{ORANGE}}}
.player .hw2{{background:{GREEN};border-color:{GREEN}}}
@media (max-width:600px){{td.b .pill{{font-size:12px}}}}
</style></head><body><div class="wrap">
<h1>Counting and Place Value: Warm-up and Homework pilot (mockup)</h1>
<p class="note">Mockup of the buttons only; the site is not wired yet. Each lesson row gets <b>Warm-up</b> and <b>Homework</b>
(the same paper whatever the pacing; each opens Core, Support, both keys, teacher wording and sources). In the lesson player the Contents
panel starts with Warm-up and ends with Homework, and the Print menu lists both (Core / Support / keys).</p>
<div class="player"><b>Lesson player (mock top bar):</b><span class="on">Warm-up</span><span>Learn</span><span>Practice together</span>
<span>On your own</span><span>Exit ticket</span><span class="hw2">Homework</span><span>🖨 Print: Warm-up · Homework (Core / Support / keys)</span></div>
<table>{rows}</table></div></body></html>"""
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page_)


if __name__ == '__main__':
    slugs = sys.argv[1:] or [s for s, _, _ in D.cpv_lessons()]
    for s in slugs: build(s)
    index()
    print('built', len(slugs), 'lessons into', OUT)
