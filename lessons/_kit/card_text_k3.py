"""K-3 Concrete/visual card text (D0 step 3, Tim 13 Dec 2026; moved onto the December site 22 Dec).

Rewrites the "Concrete (hands-on)" and "Visual" step lists, and the tool button under each, on the Concrete/visual
access cards (details.gsupport, shown in the Support tab) of the K to Grade 3 lessons, from card_text_k3.json.
The rules the cards follow are in handoff/d0-step3-card-text/NOTE.md.

Only the card changes. How to do it, Introduce, Teaching point, ELL and Tier 2-3 text stay as they are, so the
students_say.py and tier23.py keys still match.

card_text_k3.json: lesson slug -> [{"at": [[slide, card], ...], "old": hash of the card's old step lists and tools,
"new": {concrete, visual, concrete_tool, visual_tool: only the parts that change}}]. A card is matched by its OLD
content, then by its place, so the script is safe to run again: an applied card no longer matches. Run it after any
re-render, with the other post-render scripts:

    python3 lessons/_kit/card_text_k3.py apply [slug ...]    write the changes
    python3 lessons/_kit/card_text_k3.py check [slug ...]    report cards that would still change (no write)
"""
import glob, hashlib, html, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(KIT, '..', '..')
DATA = os.path.join(KIT, 'card_text_k3.json')
DEC = json.JSONDecoder()
CARD = re.compile(r'<details class="gsupport">.*?</details>', re.S)
PART = {'concrete': 'Concrete (hands-on)', 'visual': 'Visual'}
WORDS = [(re.compile(r'\blots of\b'), 'groups of'), (re.compile(r'\bLots of\b'), 'Groups of'),
         (re.compile(r'\bhop(s?)\b'), r'jump\1'), (re.compile(r'\bHop(s?)\b'), r'Jump\1'),
         (re.compile(r'\bhopp(ed|ing)\b'), r'jump\1'), (re.compile(r'\bHopp(ed|ing)\b'), r'Jump\1'),
         # trading 10 for 1 is an "exchange" on this site; swapping two parts, cards or coins stays "swap"
         (re.compile(r'\bswap(?= (?!in\b)[^.]* for )'), 'exchange'), (re.compile(r'\bSwap(?= (?!in\b)[^.]* for )'), 'Exchange'),
         (re.compile(r'\bCount (your|the) swaps\b'), r'Count \1 exchanges'), (re.compile(r'\ba swap in the rods\b'), 'an exchange in the rods'),
         (re.compile(r'\bYou swap(?= [^.]*exchange)'), 'You exchange')]


def field(t, name):
    """(start, end, value) of a top-level JSON field of window.LESSON"""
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
    """(start, end of the step list, end of the part with its tool button, the list's html, tool set-ups or None)"""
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


def lists(card):
    out = {}
    for name in PART:
        sp = part_span(card, name)
        out[name] = items(sp[3]) if sp else []
        out[name + '_tool'] = sp[4] if sp else None
    return out


def key(card_lists):
    return hashlib.sha1(json.dumps(card_lists, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()[:12]


def body_html(lst):
    return '<ol>' + ''.join('<li>%s</li>' % x for x in lst) + '</ol>'


def tool_div(name, tool):
    if not tool: return ''
    return '<div class="gstool" data-role="%s" data-best="%s"></div>' % (name, html.escape(json.dumps(tool), quote=True))


def words(card):
    """lots of -> groups of, hop -> jump, swap ... for -> exchange ... for in the card's text (not inside tags or attributes)"""
    out = re.split(r'(<[^>]*>)', card)
    for k, seg in enumerate(out):
        if seg.startswith('<'): continue
        for rx, rep in WORDS: seg = rx.sub(rep, seg)
        out[k] = seg
    return ''.join(out)


def fix_card(card, entries, at=None):
    """the card with its entry applied: the entry for this place if there is one, else one with the same old content"""
    k = key(lists(card))
    cands = [en for en in entries if en['old'] == k]
    if cands:
        near = [en for en in cands if at and any(p[0] == at[0] for p in en['at'])]
        hit = next((en for en in cands if at and list(at) in en['at']), (near or cands)[0])
        for name in ('visual', 'concrete'):          # visual first: it comes after concrete, so the spans stay valid
            sp = part_span(card, name)
            if not sp:                               # a card with no Visual part gets one, after its Concrete part
                con = part_span(card, 'concrete')
                if name == 'visual' and con and hit['new'].get('visual'):
                    card = (card[:con[2]] + '<h5>%s</h5>' % PART[name] + body_html(hit['new'][name])
                            + tool_div(name, hit['new'].get(name + '_tool')) + card[con[2]:])
                continue
            s, e, te, body, tool = sp
            nb = body_html(hit['new'][name]) if name in hit['new'] else body
            tail = tool_div(name, hit['new'][name + '_tool']) + card[te:] if name + '_tool' in hit['new'] else card[e:]
            card = card[:s] + nb + tail
    return words(card)


def apply_text(t, entries):
    """(page text with the cards rewritten, number of card copies changed)"""
    n = [0]

    def sub(s, place):
        seen = [-1]
        def one(m):
            seen[0] += 1
            c = fix_card(m.group(0), entries, place(seen[0]))
            n[0] += c != m.group(0)
            return c
        return CARD.sub(one, s)

    f = field(t, 'guideSlides')
    gs = f[2] if f else []
    if f:
        nv = [sub(x, lambda c, i=i: (i, c)) if isinstance(x, str) else x for i, x in enumerate(gs)]
        if nv != gs: t = t[:f[0]] + json.dumps(nv, ensure_ascii=False) + t[f[1]:]
    f = field(t, 'guideProblems')
    if f:
        nv = {}
        for k, x in f[2].items():
            h = x.get('html') if isinstance(x, dict) else x
            if not isinstance(h, str): nv[k] = x; continue
            note = h.split('<details', 1)[0]         # the problem's note finds the slide (and card) it is a copy of
            i = next((i for i, g in enumerate(gs) if isinstance(g, str) and note and note in g), None)
            first = len(CARD.findall(gs[i][:gs[i].find(note)])) if i is not None else 0
            nh = sub(h, lambda c: None if i is None else (i, first + c))
            nv[k] = dict(x, html=nh) if isinstance(x, dict) else nh
        if nv != f[2]: t = t[:f[0]] + json.dumps(nv, ensure_ascii=False) + t[f[1]:]
    return t, n[0]


def slugs():
    pages = glob.glob(os.path.join(ROOT, 'lessons', '*', 'index.html'))
    return sorted(s for s in (os.path.basename(os.path.dirname(p)) for p in pages) if re.match(r'(k|g1|g2|g3)-', s))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    data = json.load(open(DATA, encoding='utf-8'))
    todo = sys.argv[2:] or slugs()
    total = 0
    for s in todo:
        p = os.path.join(ROOT, 'lessons', s, 'index.html')
        t = open(p, encoding='utf-8').read()
        nt, n = apply_text(t, data.get(s, []))
        total += n
        if n and cmd == 'apply': open(p, 'w', encoding='utf-8').write(nt)
    print('%s: %d lessons, %d card copies %s' % (cmd, len(todo), total, 'changed' if cmd == 'apply' else 'would change'))
    if cmd == 'check' and total: sys.exit(1)


if __name__ == '__main__':
    main()
