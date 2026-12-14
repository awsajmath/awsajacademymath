"""K-3 Concrete/visual card text pass (D0 step 3, Tim 13 Dec 2026).

Rewrites the "Concrete (hands-on)" and "Visual" step lists (and the tool buttons under them) on the
Concrete/visual access cards (details.gsupport) of K-G3 lessons, from lessons/_kit/card_text_k3.json.
What it fixes: 4-digit numbers built with loose blocks (now place value counters), more than about 30
loose pieces, folding paper into 5, 7, 9, 10, 11 or 12 parts (now printed fraction strips), floor number
lines (Tim: floor walk once per lesson, then a counter on a desk number line, then the picture; students
move to the picture when they are ready), K visual steps that asked students to draw a picture the slide
already shows (now point to it; drawing is a choice on You Do), toy objects (counters plus the story),
tool buttons that opened a different material from the text, and "lots of" -> "groups of", "hop" -> "jump"
anywhere on a K-3 card.

It edits only the card. It never touches "How to do it", Introduce, Teaching point, ELL or Tier 2-3 text
(students_say.py / tier23.py keys stay the same), and it does not touch probsteps.js.

Each entry matches a card by its OLD concrete and visual lists, so the script is safe to run again
(an applied card no longer matches). Run it after any re-render, with the other post-render scripts
(see handoff/d0-step3-card-text/NOTE.md):

    python3 lessons/_kit/card_text_k3.py apply [slug ...]    write the changes
    python3 lessons/_kit/card_text_k3.py check [slug ...]    report entries still not applied (no write)
"""
import glob, html, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(KIT, '..', '..')
DATA = os.path.join(KIT, 'card_text_k3.json')
DEC = json.JSONDecoder()
CARD = re.compile(r'<details class="gsupport">.*?</details>', re.S)
PART = {'concrete': 'Concrete (hands-on)', 'visual': 'Visual'}
WORDS = [(re.compile(r'\blots of\b'), 'groups of'), (re.compile(r'\bLots of\b'), 'Groups of'),
         (re.compile(r'\bhop(s?)\b'), r'jump\1'), (re.compile(r'\bHop(s?)\b'), r'Jump\1'),
         (re.compile(r'\bhopp(ed|ing)\b'), r'jump\1'), (re.compile(r'\bHopp(ed|ing)\b'), r'Jump\1')]


def field(t, name):
    i = t.find('"%s":' % name)
    if i < 0: return None
    j = i + len(name) + 3
    while t[j] == ' ': j += 1
    v, end = DEC.raw_decode(t[j:])
    return j, j + end, v


def items(body):
    li = re.findall(r'<li>(.*?)</li>', body, re.S)
    return li if li else re.findall(r'<p>(.*?)</p>', body, re.S)


def part_span(card, name):
    """(start, end of the list body, end of the part incl. its tool div, body, tool json or None)"""
    h = '<h5>%s</h5>' % PART[name]
    i = card.find(h)
    if i < 0: return None
    s = i + len(h)
    m = re.match(r'(<ol>.*?</ol>|<p>.*?</p>)', card[s:], re.S)
    if not m: return None
    e = s + m.end()
    tm = re.match(r'<div class="gstool" data-role="%s" data-best="([^"]*)"(?: data-meta="[^"]*")?></div>' % name, card[e:])
    te = e + (tm.end() if tm else 0)
    tool = json.loads(html.unescape(tm.group(1))) if tm else None
    return s, e, te, m.group(1), tool


def body_html(lst):
    return '<ol>' + ''.join('<li>%s</li>' % x for x in lst) + '</ol>'


def tool_div(name, tool):
    if not tool: return ''
    return '<div class="gstool" data-role="%s" data-best="%s"></div>' % (name, html.escape(json.dumps(tool), quote=True))


def words(card):
    """lots of -> groups of, hop -> jump in the card's text (not inside tags/attributes)"""
    out = re.split(r'(<[^>]*>)', card)
    for k, seg in enumerate(out):
        if seg.startswith('<'): continue
        for rx, rep in WORDS: seg = rx.sub(rep, seg)
        out[k] = seg
    return ''.join(out)


def fix_card(card, entries, slide=None):
    """apply the matching entry (the one written for this slide first); return (new card, entry or None)"""
    cands = []
    for en in entries:
        ok = True
        for name in ('concrete', 'visual'):
            sp = part_span(card, name)
            got = items(sp[3]) if sp else []
            if got != en['old'].get(name, got): ok = False; break
        if ok: cands.append(en)
    hit = next((en for en in cands if en.get('slide') == slide), cands[0] if cands else None)
    if hit:
        for name in ('visual', 'concrete'):          # visual first: it comes after concrete, spans stay valid
            sp = part_span(card, name)
            if not sp: continue
            s, e, te, body, tool = sp
            nb = body_html(hit['new'][name]) if name in hit['new'] else body
            if (name + '_tool') in hit['new']:
                card = card[:s] + nb + tool_div(name, hit['new'][name + '_tool']) + card[te:]
            else:                                    # tool kept: keep its div as it was (a planned tool keeps its data-meta)
                card = card[:s] + nb + card[e:]
    return dedupe(words(card)), cands


DUP = re.compile(r'(<div class="gstool" data-role="(\w+)" data-best="[^"]*"></div>)'
                 r'<div class="gstool" data-role="\2" data-best="[^"]*" data-meta="[^"]*"></div>')


def dedupe(card):
    """repair (13 Dec): an earlier run missed tool divs that carry data-meta (planned tools), so the new built tool
    was added in front of the old planned one; keep the new one only"""
    return DUP.sub(r'\1', card)


def apply(slug, data, write=True):
    p = os.path.join(ROOT, 'lessons', slug, 'index.html')
    t = open(p, encoding='utf-8').read()
    entries = data.get(slug, [])
    pending, n = set(), [0]

    def sub(s, slide):
        def one(m):
            c, cands = fix_card(m.group(0), entries, slide)
            if c != m.group(0):
                n[0] += 1
                pending.update(id(x) for x in cands[:1])
            return c
        return CARD.sub(one, s)

    f = field(t, 'guideSlides')
    gs = f[2] if f else []
    if f:
        j, e, v = f
        nv = [sub(x, i) if isinstance(x, str) else x for i, x in enumerate(v)]
        if nv != v: t = t[:j] + json.dumps(nv, ensure_ascii=False) + t[e:]
    f = field(t, 'guideProblems')
    if f:
        j, e, v = f
        nv = {}
        for k, x in v.items():
            h = x.get('html') if isinstance(x, dict) else x
            if not isinstance(h, str): nv[k] = x; continue
            note = h.split('<details', 1)[0]
            slide = next((i for i, g in enumerate(gs) if isinstance(g, str) and note and note in g), None)
            nh = sub(h, slide)
            nv[k] = dict(x, html=nh) if isinstance(x, dict) else nh
        if nv != v: t = t[:j] + json.dumps(nv, ensure_ascii=False) + t[e:]
    left = [en for en in entries if id(en) in pending]
    if write and n[0]: open(p, 'w', encoding='utf-8').write(t)
    return n[0], left


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    data = json.load(open(DATA, encoding='utf-8'))
    slugs = sys.argv[2:] or sorted(os.path.basename(os.path.dirname(x)) for x in glob.glob(os.path.join(ROOT, 'lessons', '*', 'index.html'))
                                   if re.match(r'(k|g1|g2|g3)-', os.path.basename(os.path.dirname(x))))
    tot = cards = 0; miss = []
    for s in slugs:
        n, left = apply(s, data, write=(cmd == 'apply'))
        cards += n; tot += 1
        miss += [(s, en.get('note', '')) for en in left]   # entries whose old text is still on the page
    print('%s: %d lessons, %d card copies %s' % (cmd, tot, cards, 'changed' if cmd == 'apply' else 'would change'))
    if cmd == 'check' and miss:
        print('%d entries not applied yet' % len(miss))


if __name__ == '__main__':
    main()
