"""Printable No writing access cards (teachers see "No writing access"; the code says nopencil) (handoff/team/NOPENCIL.md): one A4 sheet per lesson, lessons/<slug>/cards.html and
cards.pdf, with the cards that lesson's No-pencil ways need (number cards, yes / no, same / different, more / fewer,
word cards, picture cards). Large, dashed cut lines, black-and-white friendly. render_site.py calls build(L, out) for
every lesson with L["nopencil"] (lessons.set_nopencil)."""
import os, html as H

B = os.path.dirname(os.path.abspath(__file__))
FONTS = f"file://{B}/fonts/"
PER_PAGE = 6


def needs(L):
    """the cards a lesson needs, in print order: [(kind, value, label)]."""
    nums, pairs, words, pics, wpics = set(), [], [], {}, {}
    def flat(lst):
        for e in lst or []:
            if not e: continue
            yield e
            for t in e.get('steps') or []:              # several blanks: each step's cards too
                yield dict(t, pics=e.get('pics') or {})
    for sec, lst in (L.get('nopencil') or {}).items():
        for e in flat(lst):
            c = e.get('card')
            if c in ('number', 'fingers'): nums.update(x for x in e.get('choices') or [] if isinstance(x, int))
            elif c in ('yesno', 'samediff', 'morefewer'):
                if c not in pairs: pairs.append(c)
            elif c == 'word':
                for w in e.get('choices') or []:
                    if w not in [x for x, _ in words]: words.append((w, (e.get('pics') or {}).get(w)))
            elif c == 'picture':
                for w in e.get('choices') or []: pics.setdefault(w, (e.get('pics') or {}).get(w))
            for x, y in e.get('pairs') or []:
                for w in (x, y):
                    if (e.get('pics') or {}).get(w): pics.setdefault(w, e['pics'][w])
            for g, items in (e.get('groups') or {}).items():
                for w in items:
                    if (e.get('pics') or {}).get(w): pics.setdefault(w, e['pics'][w])
    nums.update(x for x in L.get('np_numbers') or [] if isinstance(x, int))   # numbers the lesson builds or matches (no card choice), so the set is whole
    out = [('num', n, str(n)) for n in sorted(nums) if n <= 20]
    if any(n > 20 for n in nums):                 # G2: bigger numbers are made with digit cards (2 sets) and arrow cards
        out += [('digit', d, str(d)) for d in list(range(10)) * 2]
        if any(n >= 100 for n in nums): out += [('arrow', v, str(v)) for p in (100, 10, 1) for v in range(p, 10 * p, p)]
    PAIRS = {'yesno': [('yes', 'yes'), ('no', 'no')], 'samediff': [('same', 'same'), ('diff', 'different')],
             'morefewer': [('more', 'more'), ('fewer', 'fewer')]}
    for c in pairs: out += [('pair', k, lab) for k, lab in PAIRS[c]]
    out += [('word', svg, w) for w, svg in words]
    out += [('pic', svg, w) for w, svg in pics.items() if w not in [x for x, _ in words]]   # no second card with the same name
    return out


COLORS = {'red': '#d33', 'blue': '#2f6fd1', 'yellow': '#f2c300', 'green': '#3f9b3a', 'orange': '#f08a24', 'purple': '#7b4bb7', 'pink': '#e85d9a'}


def _dots(n):
    """a ten frame (two rows of 5) with n black dots: b/w friendly; 11 to 20: a full frame and a second one."""
    if 10 < n <= 20:
        return f'<div class="tf2">{_dots(10)}{_dots(n - 10)}</div>'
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


# S15 (Tim, 10 Dec): a word card's word never runs past its card. A card is half the page body (186 mm / 2 = 93 mm);
# .wrow has 4 mm padding a side and the dashed border 0.4 mm, so 84 mm for the word (and its picture: 110 px = 29 mm,
# then a 5 mm gap, when the picture sits beside it).
WORD_ROOM, WPIC_MM = 84, 29.1
_ADV = {}


def _word_em(t):
    """width in em of t in Andika Bold (the card font), from the font's own advance widths."""
    if not _ADV:
        try:
            from fontTools.ttLib import TTFont
            f = TTFont(os.path.join(B, 'fonts', 'andika-latin-700-normal.woff'))
            cm, hm, u = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
            _ADV.update({chr(c): hm[g][0] / u for c, g in cm.items()})
        except Exception:
            _ADV[''] = 0                               # no fontTools: the estimate below
    return sum(_ADV.get(c, .62 if c.isupper() else .56) for c in t)


def _word_fit(label, fs, room):
    """S15: shrink only a word too long for its card (like the extra pages' choices, _lch_fit in render_sheet2): the
    largest size up to fs (pt) that keeps it on one line in room mm, with 3% to spare; 55% of fs at the least."""
    need = _word_em(label) * fs * 25.4 / 72 * 1.03
    return fs if need <= room else round(max(.55 * fs, fs * room / need), 1)


def _card(kind, val, label):
    if kind == 'num':
        return f'<div class="card"><div class="big{" b2" if val > 10 else ""}">{val}</div>{_dots(val)}</div>'
    if kind == 'pair':
        return f'<div class="card">{_pair_svg(val)}<div class="lab">{H.escape(label)}</div></div>'
    if kind == 'word':                       # Tim (K-G2): a small picture beside the word, for children who cannot read yet
        pic = f'<div class="wpic">{val}</div>' if val else ''
        n = len(label)
        fs = 54 if n <= 6 else 40 if n <= 9 else 32 if n <= 13 else 24
        col = ' col' if n > 9 else ''                      # long words: the picture above the word
        fs = _word_fit(label, fs, WORD_ROOM - (WPIC_MM + 5 if val and not col else 0))
        return f'<div class="card"><div class="wrow{col}">{pic}<div class="word" style="font-size:{fs}pt">{H.escape(label)}</div></div></div>'
    if kind == 'digit':
        return f'<div class="card dg"><div class="big">{val}</div></div>'
    if kind == 'arrow':                       # place value arrow card: width by place, the arrow on the right
        w = {3: 150, 2: 100, 1: 50}[len(label)]
        return (f'<div class="ar"><svg viewBox="0 0 {w + 16} 64" width="{(w + 16) * 1.25:.0f}" height="80"><path d="M2 2 H{w} L{w + 14} 32 L{w} 62 H2 Z" '
                f'fill="white" stroke="#111" stroke-width="2.5"/><text x="{w - 6}" y="46" font-size="40" font-weight="700" text-anchor="end" '
                f'font-family="Andika,sans-serif">{val}</text></svg></div>')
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
.grid{{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:80mm;gap:0}}
.card{{border:1.2pt dashed #555;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4mm;position:relative}}
.card::before{{content:"\\2702";position:absolute;left:2mm;top:-3.2mm;font-size:10pt;background:white;padding:0 1mm}}
.big{{font-size:120pt;font-weight:700;line-height:.95}}
.word{{font-size:54pt;font-weight:700;white-space:nowrap}}
.lab{{font-size:30pt;font-weight:700}}
.pic svg{{width:150px;height:150px}}
.wrow{{display:flex;align-items:center;gap:5mm;padding:0 4mm}} .wrow.col{{flex-direction:column;gap:3mm}}
.wpic svg{{width:110px;height:110px}}
.tf2{{display:flex;flex-direction:column;gap:2mm;align-items:center}} .tf2 svg{{width:150px;height:auto}}
.big.b2{{font-size:84pt}}
.ft{{font-size:9pt;margin-top:2mm;color:#333}}
.grid.dgs{{grid-template-columns:1fr 1fr 1fr 1fr;grid-auto-rows:46mm}}
.dg .big{{font-size:90pt}}
.ars{{display:flex;flex-wrap:wrap;gap:3mm 4mm;align-content:flex-start}}
.ar{{border:1pt dashed #777;padding:1mm}}
.mlist h2{{font-size:20pt;margin:6mm 0 2mm}} .mlist .ml{{font-size:22pt;line-height:1.6}}
"""


def _write(cards, title, sub, foot, out, name):
    pages = [cards[i:i + PER_PAGE] for i in range(0, len(cards), PER_PAGE)]
    body = ''
    for k, pg in enumerate(pages):
        body += (f'<div class="pg"><div class="hd"><b>&#9995; {H.escape(title)}</b>'
                 f'<span>{H.escape(sub)} &middot; page {k + 1} of {len(pages)}</span></div>'
                 f'<div class="grid">{"".join(_card(*c) for c in pg)}</div><div class="ft">{foot}</div></div>')
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{H.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'
    open(os.path.join(out, name + '.html'), 'w', encoding='utf-8').write(doc.replace(FONTS, '../player/fonts/'))
    from weasyprint import HTML
    HTML(string=doc, base_url=out).write_pdf(os.path.join(out, name + '.pdf'))
    return len(cards)


def _master():
    import nopencil_pics as P
    fr = ['1 half', '1 third', '2 thirds', '1 quarter', '2 quarters', '3 quarters']
    clocks = [f"{h} o'clock" for h in range(1, 13)] + [f'half past {h}' for h in range(1, 13)]
    return ([('num', n, str(n)) for n in range(21)]
            + [('pair', 'yes', 'yes'), ('pair', 'no', 'no'), ('pair', 'same', 'same'), ('pair', 'diff', 'different'),
               ('pair', 'more', 'more'), ('pair', 'fewer', 'less'), ('pair', 'fewer', 'fewer')]
            + [('word', P.pic(w), w) for w in ('true', 'false')] + [('word', None, w) for w in ('<', '=', '>')]
            + [('pic', P.pic(w), w) for w in fr] + [('word', P.pic(w), w) for w in clocks]
            + [('digit', d, str(d)) for d in list(range(10)) * 2]
            + [('arrow', v, str(v)) for p in (100, 10, 1) for v in range(p, 10 * p, p)])


MASTER = _master()
MASTER_KEYS = {(k if k not in ('word', 'pic') else 'wp', str(lab).lower()) for k, _, lab in MASTER}


def in_master(c):
    """a needed card the laminated master set already has (Tim, 29 Nov: master set + lesson extras)."""
    k, v, lab = c
    return (k if k not in ('word', 'pic') else 'wp', str(lab).lower()) in MASTER_KEYS


def build_master(out):
    """the laminated No-pencil master set (Tim, 29 Nov: core + extras). lessons/cards/master.pdf (core, every child, PK-G2):
    number cards 0 to 20 (digit + ten frames), yes / no, same / different, more / less / fewer, true / false, <, =, >;
    master_time_fractions.pdf (G1-G2): fraction cards and o'clock / half past clocks; master_digits.pdf: digit and arrow
    cards. The lesson sheet (cards.pdf) lists the master cards it uses and prints only the rest."""
    os.makedirs(out, exist_ok=True)
    tf = lambda c: c[0] == 'pic' or (c[0] == 'word' and ("o'clock" in c[2] or 'half past' in c[2]))
    core = [c for c in MASTER if c[0] not in ('digit', 'arrow') and not tf(c)]
    n = _write(core, 'No writing access master set: core', 'Pre-K to Grade 2, every child',
               'Print on card, laminate, cut. One set per child or pair for any Pre-K to Grade 2 lesson: hold up or point to a card. '
               'Grade 1-2 also: master_time_fractions.pdf (clocks, fractions) and master_digits.pdf (digit and arrow cards). '
               'How to use it: nopencil_guide.pdf.', out, 'master')
    _write([c for c in MASTER if tf(c)], 'No writing access master set: time and fractions', 'Grade 1 and Grade 2',
           'Print on card, laminate, cut. One set per child or pair in Grade 1 and Grade 2 classes.', out, 'master_time_fractions')
    _write_small([c for c in MASTER if c[0] in ('digit', 'arrow')], out, 'master_digits')
    return n


def _write_small(cards, out, name):
    dg = [c for c in cards if c[0] == 'digit']; ar = [c for c in cards if c[0] == 'arrow']
    pages = [('grid dgs', dg[i:i + 20]) for i in range(0, len(dg), 20)] + ([('ars', ar)] if ar else [])
    body = ''.join(f'<div class="pg"><div class="hd"><b>&#9995; No writing access master set: digit and arrow cards</b><span>page {k + 1} of {len(pages)}</span></div>'
                   f'<div class="{cls}">{"".join(_card(*c) for c in pg)}</div><div class="ft">Digit cards side by side make a number; arrow cards '
                   f'lay on each other (hundreds, tens, ones) with the arrows lined up.</div></div>' for k, (cls, pg) in enumerate(pages))
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>No writing access digit and arrow cards</title><style>{CSS}</style></head><body>{body}</body></html>'
    open(os.path.join(out, name + '.html'), 'w', encoding='utf-8').write(doc.replace(FONTS, '../player/fonts/'))
    from weasyprint import HTML
    HTML(string=doc, base_url=out).write_pdf(os.path.join(out, name + '.pdf'))


def build(L, out):
    """write out/cards.html and out/cards.pdf; returns the number of cards (0 = nothing written).
    Tim (4 Dec): the lesson's file holds EVERY card the lesson needs, ready to cut (number, digit and arrow cards,
    yes / no and the other pairs, word and picture cards), with no reference to the master set. The master set page
    (lessons/cards/master.html, build_master) stays as it is, for classes that keep a laminated set."""
    cards = needs(L)
    if not cards: return 0
    big = [c for c in cards if c[0] not in ('digit', 'arrow')]
    pages = [('grid', big[i:i + PER_PAGE]) for i in range(0, len(big), PER_PAGE)]
    dg = [c for c in cards if c[0] == 'digit']
    pages += [('grid dgs', dg[i:i + 20]) for i in range(0, len(dg), 20)]
    ar = [c for c in cards if c[0] == 'arrow']
    if ar: pages.append(('ars', ar))
    body = ''
    for k, (cls, pg) in enumerate(pages):
        tip = ('Digit cards: put them side by side to make a number.' if 'dgs' in cls else
               'Arrow cards: lay the ones on the tens on the hundreds, arrows lined up, to make a number.' if cls == 'ars' else
               'Cut on the dashed lines. The child holds up or points to a card to answer. Keep each set in an envelope.')
        body += (f'<div class="pg"><div class="hd"><b>&#9995; No writing access cards &middot; {H.escape(L["title"])}</b>'
                 f'<span>{H.escape(L.get("grade", ""))} &middot; page {k + 1} of {len(pages)}</span></div>'
                 f'<div class="{cls}">{"".join(_card(*c) for c in pg)}</div>'
                 f'<div class="ft">{tip}</div></div>')
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>No writing access cards &middot; {H.escape(L["title"])}</title><style>{CSS}</style></head><body>{body}</body></html>'
    open(os.path.join(out, 'cards.html'), 'w', encoding='utf-8').write(doc.replace(FONTS, '../player/fonts/'))
    from weasyprint import HTML
    HTML(string=doc, base_url=out).write_pdf(os.path.join(out, 'cards.pdf'))
    return len(cards)
