"""One page, every paper (Tim, 4 Dec): the height budget of a warm-up or homework page in mm, so the generator can keep
every picture at its item['min_h_mm'] and swap the lowest-priority card when a page would not fit.

The page is 297 mm; the render uses the same numbers for its row heights (render.home_page, warm_page), so a page that
fits here is laid out with each card row exactly as tall as its neediest card (spare room shared out).
"""
import math
import re

PAGE = 297 - 10 - 12 - 2          # the page less its padding, and 2 mm to spare
HEAD = 30.5                         # name and date, title, subtitle, rule
SEC = 10                         # a section label (homework)
BAND = 13.5                         # the Quick facts band (warm-up)
FAM = 9.5                        # the family strip (homework)
BOXMM = {'PK': 20, 'K': 20, 'G1': 15, 'G2': 15, 'G3': 12, 'G4': 12, 'G5': 12}
DEFAULT_PIC = 22                  # a picture with no min_h_mm


def chars_per_line(card_mm, px=21):
    return max(8, int(card_mm / (px * .2646 * .5)))       # Andika averages about half an em per character


def lines(text, card_mm, px=21):
    words, n, cur = (text or '').split(), 1, 0
    cpl = chars_per_line(card_mm - 12, px)
    for w in words:
        if cur and cur + 1 + len(w) > cpl: n += 1; cur = len(w)
        else: cur += (1 if cur else 0) + len(w)
    return n


def card_need(it, card_mm, grade, home=False):
    """The height (mm) a card needs: number and padding, prompt lines, its picture at min_h_mm, its answer."""
    a = it['answer']; t = a['type']
    need = 6.5 + lines(it.get('prompt', ''), card_mm, 19 if home else 21) * (6.5 if home else 7.2)
    pic = it.get('min_h_mm') or (DEFAULT_PIC if it.get('picture') else 0)
    if t == 'circle' and any(str(o).lstrip().startswith('<svg') for o in a['options']):
        pic = max(pic, it.get('min_h_mm') or 24)
    if t == 'work':
        w = a.get('work', '')
        pic = max(pic, 22 if '<svg' in w else 0)
        need += 4 + 12 * len(re.findall(r'<p\b', w)) + (9 if 'class="ch"' in w else 0)
    elif t in ('digits', 'sign'):
        need += (home_box(grade) if home else min(BOXMM[grade], 15)) + 3
    elif t == 'fraction':
        need += 2 * (9 if card_mm < 70 else 11) + 6
    elif t == 'choice':
        need += 9 if card_mm < 70 else 9 * len(a['options'])
    elif t == 'circle' and not pic:
        need += 16
    return need + pic + (4 if pic else 0) + 2


def fact_need(f, card_mm, grade, support, box=None):
    txt = f['expr'] if isinstance(f['expr'], str) else 'x' * 8
    n_lines = 1 if f.get('form') in ('count',) else min(4, lines(txt, card_mm, 19))
    pic = (12.5 if f.get('form') != 'count' else 24) if f.get('pic') and support else 0
    tall = 14 if f.get('form') in ('div-bar', 'div-bracket') else 0
    return 8 + n_lines * 8.2 + pic + tall + (box or min(BOXMM[grade], 15)) + 4


def home_box(grade):
    return 20 if grade in ('PK', 'K') else 12              # homework facts: the 1.2 cm minimum from G1


def facts_height(facts, grade, support, cols, box=None):
    card_mm = (188 - (cols - 1) * 2.5) / cols
    rows = [facts[i:i + cols] for i in range(0, len(facts), cols)]
    return sum(max(fact_need(f, card_mm, grade, support, box) for f in r) + 2 for r in rows)


def home_cols(grade, nf):
    return nf if grade in ('PK', 'K') else (4 if nf == 8 else 3)


def home_rows(H):
    """(available mm for the two card rows, [this-year need, before need]) for a homework paper."""
    g, sup = H['grade'], H['level'] == 'Support'
    fh = facts_height(H['facts'], g, sup, home_cols(g, len(H['facts'])), home_box(g))
    avail = PAGE - HEAD - 3 * SEC - FAM - fh
    ty_w = 58; bf_w = 58 if len(H['before']) == 3 else 88
    need = [max(card_need(c, ty_w, g, True) for c in H['this_year']), max(card_need(c, bf_w, g, True) for c in H['before'])]
    return avail, need


def warm_rows(W):
    g, sup = W['grade'], W['level'] == 'Support'
    n = len(W['facts'])
    fh = facts_height(W['facts'], g, sup, n)
    avail = PAGE - HEAD - BAND - fh - 3 - 2.5 - 2
    cards = W['cards']
    need = [max(card_need(c, 88, g) for c in cards[i:i + 2]) for i in range(0, len(cards), 2)]
    return avail, need


def share(avail, need):
    """Row heights: each row gets its need, and the spare room is shared out equally."""
    spare = avail - sum(need)
    return [n + spare / len(need) for n in need]


def fits(avail, need):
    return sum(need) <= avail + 1
