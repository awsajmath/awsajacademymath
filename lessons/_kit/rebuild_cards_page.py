"""No writing access cards, built from the PUBLISHED lesson page (Audit 3, B18 and D29, 27 Dec). A set printed from the
lesson defs can lack a card when a question on the page changed later. Here the cards come from the questions that are in
lessons/<slug>/index.html today (data-np), so every number and every choice has its card. A card that was already right
keeps its drawing. The copyright line at the foot of the PDF is put back.

    python3 lessons/_kit/rebuild_cards_page.py --check              every set: list the ones that lack a card (exit 1)
    python3 lessons/_kit/rebuild_cards_page.py                      build again only the sets that lack a card
    python3 lessons/_kit/rebuild_cards_page.py <slug> [<slug>]      build these sets again
"""
import glob, html as H, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(KIT))
sys.path.insert(0, KIT)
import nopencil_cards as N  # noqa: E402

NP = re.compile(r'<div class=\\"gnopencil\\" data-np=\\"((?:[^"\\]|\\.)*?)\\">')
FOOT = ('\u00a9 2027 Cultivating the Digital', (259.7447814941406, 829.8897705078125))


def lesson(slug):
    """{'nopencil': {part: [ways]}} read from the page"""
    t = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    out, seen = {}, set()
    for m in NP.finditer(t):
        e = json.loads(H.unescape(json.loads('"' + m.group(1) + '"')))
        k = json.dumps(e, sort_keys=True)
        if k in seen: continue
        seen.add(k); out.setdefault(e['key'].rsplit('-', 1)[0], []).append(e)
    return {'nopencil': out}


def norm(w):
    """one name for a card: 1 quarter, 1 fourth and 1 fourth (quarter) are the same card (never a clock's quarter past)"""
    w = re.sub(r'<[^>]+>', ' ', str(w)); w = re.sub(r'(\d)\s*/\s*(\d)', r'\1 \2', H.unescape(w))
    w = re.sub(r'\s*\((?:quarter|quarters)\)', '', w)
    w = re.sub(r'\b(\d|one|two|three|four)( out of a)? quarter(s?)\b(?! turn)', r'\1\2 fourth\3', w)
    w = re.sub(r'^quarters$', 'fourths', w.strip())
    return re.sub(r'\s+', ' ', w).strip().lower()


def cards_of(page):
    """[(name, html of the card)] of a cards.html"""
    out = []
    for m in re.finditer(r'<div class="(card(?: dg)?|ar)">', page):
        i, d = m.end(), 1
        while d:
            n = re.compile(r'<(/?)div\b').search(page, i); d += -1 if n.group(1) else 1; i = n.end()
        c = page[m.start():page.index('>', i - 1) + 1]
        if 'class="card dg"' in c: name = 'digit ' + norm(c)
        elif c.startswith('<div class="ar"'): name = 'arrow ' + norm(c)
        else: name = norm(''.join(re.findall(r'<div class="(?:big|big b2|word|lab)"[^>]*>.*?</div>', c, re.S)))
        out.append((name, c))
    return out


def name(c):
    return (c[0] + ' ' if c[0] in ('digit', 'arrow') else '') + norm(c[2])


def missing(slug):
    page = open(os.path.join(ROOT, 'lessons', slug, 'cards.html'), encoding='utf-8').read()
    have = {n for n, _ in cards_of(page)}
    return [c[2] for c in N.needs(lesson(slug)) if name(c) not in have]


def foot(pdf):
    import pymupdf
    d = pymupdf.open(pdf)
    for p in d: p.insert_text(FOOT[1], FOOT[0], fontname='helv', fontsize=6, color=(.4, .4, .4))
    d.save(pdf + '.new', garbage=3, deflate=True); d.close(); os.replace(pdf + '.new', pdf)


def build(slug, keep_numbers=()):
    out = os.path.join(ROOT, 'lessons', slug); page = open(os.path.join(out, 'cards.html'), encoding='utf-8').read()
    L = lesson(slug); L['np_numbers'] = list(keep_numbers)
    m = re.search(r'No writing access cards &middot; ([^<]*)</b>', page)
    L['title'] = H.unescape(m.group(1)); L['grade'] = H.unescape(re.search(r'<span>(.*?) &middot; page', page).group(1))
    old = dict(cards_of(page)); real, need = N._card, N.needs
    def once(L2):
        seen, r = set(), []
        for c in need(L2):
            if c[0] != 'digit' and name(c) in seen: continue
            seen.add(name(c)); r.append(c)
        return r
    N._card = lambda *c: old.get(name(c)) or real(c[0], c[1], re.sub(r'\bquarter(s?)$', r'fourth\1', c[2]) if norm(c[2]) != c[2].lower() else c[2])
    N.needs = once
    try: k = N.build(L, out)
    finally: N._card, N.needs = real, need
    foot(os.path.join(out, 'cards.pdf'))
    return k


def main(argv):
    check, slugs = '--check' in argv, [a for a in argv if not a.startswith('--')]
    if not slugs:
        slugs = []
        for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', 'cards.html'))):
            s = os.path.basename(os.path.dirname(f))
            if s == 'cards': continue
            miss = missing(s)
            if miss: slugs.append(s); print(s, 'has no card for:', ', '.join(miss[:8]))
        print(f'cards: {len(slugs)} sets lack a card')
    if check: return 1 if slugs else 0
    from lessons import LESSONS
    from render_site import slug as sl
    nums = {sl(L): L.get('np_numbers') or [] for L in LESSONS}
    for s in slugs: print(s, build(s, nums.get(s, ())), 'cards', '' if not missing(s) else 'STILL MISSING ' + str(missing(s)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
