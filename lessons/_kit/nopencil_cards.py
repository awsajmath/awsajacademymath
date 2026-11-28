"""Printable No-pencil answer cards (handoff/team/NOPENCIL.md): one A4 sheet per lesson, lessons/<slug>/cards.html and
cards.pdf, with the cards that lesson's No-pencil ways need (number cards, yes / no, same / different, more / fewer,
word cards, picture cards). Large, dashed cut lines, black-and-white friendly. render_site.py calls build(L, out) for
every lesson with L["nopencil"] (lessons.set_nopencil)."""
import os, html as H

B = os.path.dirname(os.path.abspath(__file__))
FONTS = f"file://{B}/fonts/"
PER_PAGE = 6


def needs(L):
    """the cards a lesson needs, in print order: [(kind, value, label)]."""
    nums, pairs, words, pics = set(), [], [], {}
    for sec, lst in (L.get('nopencil') or {}).items():
        for e in lst or []:
            if not e: continue
            c = e.get('card')
            if c in ('number', 'fingers'): nums.update(x for x in e.get('choices') or [] if isinstance(x, int))
            elif c in ('yesno', 'samediff', 'morefewer'):
                if c not in pairs: pairs.append(c)
            elif c == 'word':
                for w in e.get('choices') or []:
                    if w not in [x for x, _ in words]: words.append((w, (e.get('pics') or {}).get(str(w))))
            elif c in ('money', 'clock', 'fraction'):       # G1-2: a coin / note, a clock face, a shaded bar, with its label
                for w in e.get('choices') or []: pics.setdefault(str(w), (e.get('pics') or {}).get(str(w)))
            elif c == 'picture':
                for w in e.get('choices') or []: pics.setdefault(w, (e.get('pics') or {}).get(w))
            for x, y in e.get('pairs') or []:
                for w in (x, y):
                    if (e.get('pics') or {}).get(w): pics.setdefault(w, e['pics'][w])
            for g, items in (e.get('groups') or {}).items():
                for w in items:
                    if (e.get('pics') or {}).get(w): pics.setdefault(w, e['pics'][w])
    out = [('num', n, str(n)) for n in sorted(nums)]
    PAIRS = {'yesno': [('yes', 'yes'), ('no', 'no')], 'samediff': [('same', 'same'), ('diff', 'different')],
             'morefewer': [('more', 'more'), ('fewer', 'fewer')]}
    for c in pairs: out += [('pair', k, lab) for k, lab in PAIRS[c]]
    out += [('word', svg, w) for w, svg in words]
    out += [('pic', svg, w) for w, svg in pics.items()]
    return out


COLORS = {'red': '#d33', 'blue': '#2f6fd1', 'yellow': '#f2c300', 'green': '#3f9b3a', 'orange': '#f08a24', 'purple': '#7b4bb7', 'pink': '#e85d9a'}


def _dots(n):
    """a ten frame (two rows of 5) with n black dots: b/w friendly."""
    if 10 < n <= 120:                         # G1-2: tens and ones (a rod per ten, a small square per one)
        t, o = divmod(n, 10); W = t * 14 + (o > 0) * (4 + ((o + 4) // 5) * 14)
        b = ''.join(f'<rect x="{2 + i * 14}" y="2" width="10" height="100" fill="white" stroke="#222" stroke-width="2"/>'
                    + ''.join(f'<line x1="{2 + i * 14}" x2="{12 + i * 14}" y1="{2 + k * 10}" y2="{2 + k * 10}" stroke="#222" stroke-width="1"/>' for k in range(1, 10))
                    for i in range(t))
        b += ''.join(f'<rect x="{6 + t * 14 + (k // 5) * 14}" y="{2 + (k % 5) * 14}" width="10" height="10" fill="#111"/>' for k in range(o))
        return f'<svg class="tf" viewBox="0 0 {W + 4} 104" width="{min(300, (W + 4) * 1.4):.0f}" height="{104 * 1.4 * min(1, 300 / ((W + 4) * 1.4)):.0f}">{b}</svg>'
    if n > 10 or n < 0: return ''
    s, g = 34, 6
    b = ''
    for i in range(10):
        r, c = divmod(i, 5)
        x, y = 4 + c * (s + g), 4 + r * (s + g)
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < n: b += f'<circle cx="{x+s/2}" cy="{y+s/2}" r="{s*0.36}" fill="#111"/>'
    return f'<svg class="tf" viewBox="0 0 {8+5*s+4*g} {8+2*s+g}" width="{(8+5*s+4*g)*0.9:.0f}" height="{(8+2*s+g)*0.9:.0f}">{b}</svg>'


def _pair_svg(k):
    if k == 'yes': return '<svg viewBox="0 0 100 100" width="140" height="140"><path d="M18 52 L42 76 L84 26" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    if k == 'no': return '<svg viewBox="0 0 100 100" width="140" height="140"><path d="M24 24 L76 76 M76 24 L24 76" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round"/></svg>'
    if k == 'same': return ('<svg viewBox="0 0 200 100" width="220" height="110"><circle cx="50" cy="50" r="36" fill="none" stroke="#111" stroke-width="7"/>'
                            '<circle cx="150" cy="50" r="36" fill="none" stroke="#111" stroke-width="7"/></svg>')
    if k == 'diff': return ('<svg viewBox="0 0 200 100" width="220" height="110"><circle cx="50" cy="50" r="36" fill="none" stroke="#111" stroke-width="7"/>'
                            '<polygon points="150,12 188,86 112,86" fill="none" stroke="#111" stroke-width="7" stroke-linejoin="round"/></svg>')
    n = 6 if k == 'more' else 2
    dots = ''.join(f'<circle cx="{22 + (i % 3) * 38}" cy="{24 + (i // 3) * 40}" r="14" fill="#111"/>' for i in range(n))
    return f'<svg viewBox="0 0 120 100" width="150" height="125">{dots}</svg>'


def _card(kind, val, label):
    if kind == 'num':
        return f'<div class="card"><div class="big">{val}</div>{_dots(val)}</div>'
    if kind == 'pair':
        return f'<div class="card">{_pair_svg(val)}<div class="lab">{H.escape(label)}</div></div>'
    if kind == 'word':                        # a small picture beside the word where one fits (Tim, 28 Nov)
        pic = f'<div class="wpic">{val}</div>' if val else ''
        return f'<div class="card"><div class="wrow">{pic}<div class="word">{H.escape(str(label))}</div></div></div>'
    if label in COLORS:                       # a color: a cube to color in, with its name
        return (f'<div class="card"><svg viewBox="0 0 100 100" width="150" height="150"><rect x="14" y="14" width="72" height="72" rx="8" '
                f'fill="{COLORS[label]}" stroke="#111" stroke-width="5"/></svg><div class="lab">{H.escape(label)}</div></div>')
    pic = val or ''
    return f'<div class="card"><div class="pic">{pic}</div><div class="lab">{H.escape(label)}</div></div>'


CSS = f"""
@font-face{{font-family:Andika;src:url({FONTS}andika-latin-400-normal.woff)}}
@font-face{{font-family:Andika;font-weight:700;src:url({FONTS}andika-latin-700-normal.woff)}}
@page{{size:A4;margin:10mm 12mm}}
body{{font-family:Andika,Lexend,sans-serif;color:#111;margin:0}}
.pg{{page-break-after:always}}
.pg:last-child{{page-break-after:auto}}
.hd{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.5pt solid #111;padding-bottom:2mm;margin-bottom:3mm}}
.hd b{{font-size:15pt}} .hd span{{font-size:10pt}}
.grid{{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:84mm;gap:0}}
.card{{border:1.2pt dashed #555;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4mm;position:relative}}
.card::before{{content:"\\2702";position:absolute;left:2mm;top:-3.2mm;font-size:10pt;background:white;padding:0 1mm}}
.big{{font-size:120pt;font-weight:700;line-height:.95}}
.word{{font-size:54pt;font-weight:700}}
.lab{{font-size:30pt;font-weight:700}}
.pic svg{{width:150px;height:150px}}
.wrow{{display:flex;align-items:center;gap:5mm}} .wpic svg{{width:90px;height:90px}}
.ft{{font-size:9pt;margin-top:2mm;color:#333}}
"""


def build(L, out):
    """write out/cards.html and out/cards.pdf; returns the number of cards (0 = nothing written)."""
    cards = needs(L)
    if not cards: return 0
    pages = [cards[i:i + PER_PAGE] for i in range(0, len(cards), PER_PAGE)]
    body = ''
    for k, pg in enumerate(pages):
        body += (f'<div class="pg"><div class="hd"><b>&#9995; No-pencil answer cards &middot; {H.escape(L["title"])}</b>'
                 f'<span>{H.escape(L.get("grade", ""))} &middot; page {k + 1} of {len(pages)}</span></div>'
                 f'<div class="grid">{"".join(_card(*c) for c in pg)}</div>'
                 f'<div class="ft">Cut on the dashed lines. The child holds up or points to a card to answer. Keep each set in an envelope. '
                 f'Numbers 0 to 20, yes / no and same / different: use the laminated master set (<a href="../cards/master.html">lessons/cards/master.html</a>).</div></div>')
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Answer cards &middot; {H.escape(L["title"])}</title><style>{CSS}</style></head><body>{body}</body></html>'
    open(os.path.join(out, 'cards.html'), 'w', encoding='utf-8').write(doc.replace(FONTS, '../player/fonts/'))
    from weasyprint import HTML
    HTML(string=doc, base_url=out).write_pdf(os.path.join(out, 'cards.pdf'))
    return len(cards)
