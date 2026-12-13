"""The "Where we are" slide (M15, Tim): a path of three cards, Last lesson -> Today (star "We are here") -> Next,
each with the picture of that lesson's Learn slide and Tim's frames made from its "I can ..." line (I -> we):
    "Last lesson we learned to ...", "This lesson we will explore how to ...", "This will help us understand how to ...".
It sits right after the last Warm-up slide (Title, Warm-up, Warm-up answers, Where we are, Check, Learn, ...).

Shared by lessons/_kit/where_we_are.py (adds the slide to published lessons) and render_html.py / render_site.py (a
re-render makes the same slide in the same place). Last and Next come from home/sequence.json, Standard pacing (a lesson's
first place there; neighbours in the same grade), else from home/sequence-intervention.json (the strand's rung order).
A card whose lesson is missing (first or last lesson, or a lesson in neither sequence) is left out.

    import where_we_are_html as WW
    info = WW.slide(slug)                  # dict(html, note, guide_html, g3) for a published lesson
    info = WW.slide(slug, today=dict(title=..., ican=..., pic=..., color=...))   # while rendering (the page is not there yet)
"""
import html as H
import json
import os
import re

SEC = 'Where we are'
KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))            # lessons/
REPO = os.path.abspath(os.path.join(SITE, '..'))
BLUE = '#1F4E8C'

GRADE_ID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}


def slug_of(L):
    """a lesson's folder name, as render_site.slug makes it"""
    if L.get('slug'): return L['slug']
    g = GRADE_ID.get(L['grade'], L['grade']).lower()
    return g + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def for_render(L, lvis_html, color=BLUE):
    """the slide while render_html.build makes a deck: the lesson's own words and Learn picture (its page is not there
    yet); a dict like render_html.slide's, plus 'guide' (the guideSlides entry, for render_site)"""
    s = slug_of(L)
    info = slide(s, today=dict(slug=s, title=L['title'], ican=L['ican'], pic=lvis(lvis_html or ''), color=color))
    return dict(html=info['html'], notes=info['note'], has_answer=False, ww=info['guide_html'])


# ------------------------------------------------------------------ the lesson pages
_PAGE = {}


def page_info(slug):
    """title, ican (html), pic (the Learn slide's picture, html), color (the title's blue) of a published lesson, or None."""
    if slug in _PAGE: return _PAGE[slug]
    p = os.path.join(SITE, slug, 'index.html'); out = None
    if slug and os.path.exists(p):
        t = open(p, encoding='utf-8').read()
        m = re.search(r'^<script>window\.LESSON = (.*?);?</script>$', t, re.M)
        title = ''
        if m:
            try: title = json.loads(m.group(1).rstrip().rstrip(';')).get('title', '')
            except ValueError: title = ''
        if not title:
            tb = re.search(r'class="titlebox[^"]*"[^>]*>(.*?)</div>', t, re.S); title = H.unescape(re.sub(r'<[^>]+>', '', tb.group(1))) if tb else slug
        ic = re.search(r'<div class="ican">(.*?)</div>', t, re.S)
        col = re.search(r'class="titlebox[^"]*" style="background:(#[0-9A-Fa-f]{3,6})', t)
        learn = re.search(r'<section data-sec="Learn">.*?</section>', t, re.S)
        out = dict(slug=slug, title=title, ican=ic.group(1).strip() if ic else '', pic=lvis(learn.group(0)) if learn else '',
                   color=col.group(1) if col else BLUE)
    _PAGE[slug] = out
    return out


def lvis(sec_html):
    """the inside of the Learn slide's <div class="lvis"> (balanced), or ''."""
    i = sec_html.find('<div class="lvis">')
    if i < 0: return ''
    j = i + len('<div class="lvis">'); depth = 1
    for m in re.finditer(r'<(/?)div\b[^>]*>', sec_html[j:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return sec_html[j:j + m.start()]
    return ''


def pic_for(pic, prefix, slug=None):
    """a Learn picture made safe to sit beside others: its ids get a prefix (no clash with the page's own pictures), a
    picture from another lesson points at that lesson's folder, an svg without a viewBox gets one (so it scales)."""
    if not pic: return ''
    ids = set(re.findall(r'\sid="([^"]+)"', pic))
    for i in sorted(ids, key=len, reverse=True):
        q = re.escape(i)
        pic = re.sub(r'(\sid=")' + q + '"', r'\g<1>' + prefix + i + '"', pic)
        pic = re.sub(r'url\(#' + q + r'\)', 'url(#' + prefix + i + ')', pic)
        pic = re.sub(r'((?:xlink:)?href=")#' + q + '"', r'\g<1>#' + prefix + i + '"', pic)
    if slug:
        pic = re.sub(r'(<img\b[^>]*\ssrc=")(?!https?:|data:|\.\./|/)([^"]+)"', lambda m: f'{m.group(1)}../{slug}/{m.group(2)}"', pic)

    def vb(m):
        tag = m.group(0)
        if 'viewBox' in tag: return tag
        w = re.search(r'\swidth="([\d.]+)"', tag); h = re.search(r'\sheight="([\d.]+)"', tag)
        return tag[:-1] + f' viewBox="0 0 {w.group(1)} {h.group(1)}">' if w and h else tag
    return re.sub(r'^\s*<svg\b[^>]*>', vb, pic, count=1)


# ------------------------------------------------------------------ the sequence
_SEQ = {}


def _seq():
    if _SEQ: return _SEQ
    sl = lambda p: p.split('/')[1] if p and p.startswith('lessons/') else ''
    try:
        d = json.load(open(os.path.join(REPO, 'home', 'sequence.json'), encoding='utf-8'))
        _SEQ['std'] = [(sl(d['L'][i['l']][0]), i.get('g', '')) for i in d['paces']['Standard']['items'] if i.get('k') == 'l']
    except (OSError, ValueError, KeyError): _SEQ['std'] = []
    try:
        v = json.load(open(os.path.join(REPO, 'home', 'sequence-intervention.json'), encoding='utf-8'))
        _SEQ['inv'] = [[sl(v['L'][i['l']][0]) for i in s.get('items', []) if i.get('k') == 'l'] for s in v['strands'].values()]
    except (OSError, ValueError, KeyError): _SEQ['inv'] = []
    return _SEQ


def _exists(s): return bool(s) and os.path.exists(os.path.join(SITE, s, 'index.html'))


def neighbours(slug):
    """(last, next, where): the lessons before and after this one (slugs or None); where = 'standard', 'intervention', 'ccss', 'wrm' or ''."""
    S = _seq()
    std = S['std']
    k = next((i for i, (s, g) in enumerate(std) if s == slug), None)
    if k is not None:
        g = std[k][1]
        prev = next((s for s, gg in reversed(std[:k]) if gg == g and s != slug and _exists(s)), None)
        nxt = next((s for s, gg in std[k + 1:] if gg == g and s != slug and _exists(s)), None)
        return prev, nxt, 'standard'
    for rung in S['inv']:
        if slug in rung:
            k = rung.index(slug)
            prev = next((s for s in reversed(rung[:k]) if s != slug and _exists(s)), None)
            nxt = next((s for s in rung[k + 1:] if s != slug and _exists(s)), None)
            return prev, nxt, 'intervention'
    x = _extra().get(slug)                                   # in neither sequence: CCSS strand path, else WRM block
    if x:
        return (x[0] if _exists(x[0]) else None), (x[1] if _exists(x[1]) else None), x[2]
    return None, None, ''


_EXTRA = {}


def _extra():
    if not _EXTRA:
        try: _EXTRA.update(json.load(open(os.path.join(REPO, 'lessons', '_kit', 'where_we_are_extra.json'), encoding='utf-8'))['lessons'])
        except (OSError, ValueError, KeyError): _EXTRA[''] = None
    return _EXTRA


# ------------------------------------------------------------------ the words
TAG = re.compile(r'(<[^>]+>)')


def _text_map(s, f):
    """apply f to the text between tags only"""
    return ''.join(x if x.startswith('<') else f(x) for x in TAG.split(s))


def _we(t):
    for a, b in ((r"\bI['’]m\b", "we're"), (r"\bI['’]ve\b", "we've"), (r'\bI am\b', 'we are'), (r'\bI was\b', 'we were'),
                 (r'\bI\b', 'we'), (r'\bmyself\b', 'ourselves'), (r'\bmine\b', 'ours'), (r'\bMy\b', 'Our'), (r'\bmy\b', 'our'), (r'\bme\b', 'us')):
        t = re.sub(a, b, t)
    return t


def plain(h):
    """html -> text: a blank box reads ___, a stacked fraction n/d"""
    h = re.sub(r'<span class="sbox"[^>]*>\s*</span>', '___', h)
    h = re.sub(r'<span class="fn">\s*([^<]*?)\s*</span>\s*<span class="fd">\s*([^<]*?)\s*</span>', r'\1/\2', h)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def vlen(h): return len(plain(h))


def _first_sentence(h):
    """the 'I can' line without 'I can', its first sentence, I -> we (html kept: blank boxes, fractions)."""
    h = re.sub(r'^\s*I can\s+', '', h.strip())
    pos = 0
    for x in TAG.split(h):
        if not x.startswith('<'):
            m = re.search(r'[.!?](?=\s+[A-Z0-9])', x)
            if m: h = h[:pos + m.start()]; break
        pos += len(x)
    h = h.strip().rstrip('.').strip()
    return _text_map(h, _we)


# natural breaks, best first: a cut from an earlier group wins over a longer one from a later group
CUTS = ((r':\s', r';\s', r'\s[—–]\s'),
        (r'\sby\s(?=\w+ing\b)', r'(?<!\bby)\susing\s', r'\swhen\s', r'\sso that\s', r'\sand explain\b', r'\sand say\b', r'\sto show\b',
         r'\sto check\b', r'\sto help\b', r',\s(?=(?:then|and then|so|including|from|which|where|and (?:read|write|say|join|name)|or in)\b)'))


def clip(h, limit):
    """a short phrase for a card: whole, or cut at a natural break (':', ' using ', ' when ', ', then' ...) so it is at most
    `limit` letters; never fewer than 3 words left, never inside a quote or after a colon. Cuts only in text (not in a tag)."""
    if vlen(h) <= limit: return h
    colon = None; pos = 0
    for x in TAG.split(h):
        if not x.startswith('<') and colon is None:
            m = re.search(r':\s', x)
            if m: colon = pos + m.start()
        pos += len(x)
    for group in CUTS:
        spots = []; pos = 0
        for x in TAG.split(h):
            if not x.startswith('<'):
                for c in group:
                    for m in re.finditer(c, x): spots.append(pos + m.start())
            pos += len(x)
        good = []
        for k in sorted(set(spots)):
            if colon is not None and k > colon: continue
            pre = re.sub(r'(?:[\s,;:]+(?:and|or|by|to|with|then))+$', '', h[:k].rstrip(' ,;:')).rstrip(' ,;:')
            tx = plain(pre)
            if len(tx.split()) < 3 or pre.count('<span') != pre.count('</span>'): continue
            if tx.count('“') > tx.count('”') or tx.count('"') % 2 or tx.count('(') > tx.count(')'): continue   # not inside a quote
            good.append(pre)
        fit = [g for g in good if vlen(g) <= limit]
        if fit: return max(fit, key=vlen)
        if good and group is CUTS[-1]: return min(good, key=vlen)
        if good and vlen(min(good, key=vlen)) < vlen(h) and group is CUTS[0]: h = min(good, key=vlen)   # a colon cut, then try the rest
    return h


def phrases(ican):
    """(full, card, short): the lesson's 'we' phrase, whole first sentence; for a card; for one spoken line."""
    f = _first_sentence(ican)
    return f, clip(f, 64), clip(f, 46)


def _cap(s): return s[:1].upper() + s[1:]


LIM = {'pk': 10, 'k': 10, 'g1': 14, 'g2': 14, 'g3': 18, 'g4': 18, 'g5': 18}       # guide3 SAY words (check_guide3.py)
ASK_LIM = {'pk': 8, 'k': 8, 'g1': 12, 'g2': 12, 'g3': 15, 'g4': 15, 'g5': 15}


RIGHT_LIM = {'pk': 12, 'k': 12, 'g1': 16, 'g2': 16}


def _fit(cands, n):
    return next((c for c in cands if wcount(c) <= n), cands[-1])


def wcount(t): return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,:/×÷+=$%-]*", t))


def _gr(slug): return slug.split('-', 1)[0]


# ------------------------------------------------------------------ the slide
CSS = ('<style>'
       '.wwa-path{position:absolute;left:60px;right:60px;top:205px;bottom:60px;display:flex;gap:18px;align-items:stretch;justify-content:center}'
       '.wwa-card{position:relative;z-index:1;flex:0 0 360px;background:#fff;border:4px solid #ccc;border-radius:22px;padding:14px 18px 16px;'
       'display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0;overflow:hidden}'
       '.wwa-card.last{background:#f4f4f4;border-color:#9a9a9a;margin-top:30px}'
       '.wwa-card.next{background:#f3f8f1;border-color:#7aa66a;border-style:dashed;margin-top:30px}'
       '.wwa-card.today{flex:0 0 520px;border:6px solid #D9731A;background:#fff8ec;box-shadow:0 8px 0 #f0c48a;overflow:visible}'
       '.wwa-lab{font:700 28px Lexend,sans-serif;color:#555;letter-spacing:.5px}.today .wwa-lab{color:#b35a0c;font-size:32px}'
       '.wwa-pin{position:absolute;top:-62px;left:50%;transform:translateX(-50%);background:#D9731A;color:#fff;font:700 28px Lexend,sans-serif;'
       'padding:6px 20px;border-radius:30px;white-space:nowrap}'
       '.wwa-pin:after{content:"";position:absolute;left:50%;bottom:-14px;margin-left:-12px;border:12px solid transparent;border-top-color:#D9731A;border-bottom:0}'
       '.wwa-pic{flex:none;width:100%;height:170px;display:flex;align-items:center;justify-content:center;margin:8px 0 6px}'
       '.wwa-pic>svg,.wwa-pic>img{width:100%;height:100%;object-fit:contain}.today .wwa-pic{height:210px}'
       '.wwa-ttl{font:700 30px/1.15 Lexend,sans-serif;margin:4px 0 8px;color:#111}.today .wwa-ttl{font-size:38px}'
       '.wwa-ttl.long{font-size:25px}.today .wwa-ttl.long{font-size:31px}.wwa-ttl.xlong{font-size:21px}.today .wwa-ttl.xlong{font-size:26px}'
       '.wwa-txt{font:400 25px/1.32 Andika,sans-serif;color:#222}.today .wwa-txt{font-size:30px}'
       '.wwa-txt.long{font-size:22px}.today .wwa-txt.long{font-size:26px}.wwa-txt.xlong{font-size:19px}.today .wwa-txt.xlong{font-size:23px}'
       '.wwa-txt b{font-weight:700}.wwa-txt .sbox{height:.9em!important}'
       '.wwa-arr{position:relative;align-self:center;flex:none;width:92px;margin:30px -12px 0;text-align:right;font-size:50px;line-height:1;color:#c9b48a;z-index:0}'
       '.wwa-arr:before{content:"";position:absolute;left:4px;right:38px;top:50%;margin-top:-5px;border-top:10px dotted #c9b48a}'
       '</style>')


def _size(n, a, b): return ' xlong' if n > b else ' long' if n > a else ''


def _card(kind, info, lab, frame, body, pin=False):
    T = info['title']; tw = 'today' == kind
    tcls = _size(len(T), 30 if tw else 24, 52 if tw else 44)
    n = len(frame) + 1 + vlen(body)
    xcls = _size(n, 84 if tw else 74, 112 if tw else 100)
    pic = pic_for(info.get('pic', ''), f'wwa{kind[0]}-', None if tw else info['slug'])
    return (f'<div class="wwa-card {kind}">' + ('<div class="wwa-pin">⭐ We are here</div>' if pin else '') +
            f'<div class="wwa-lab">{lab}</div><div class="wwa-pic">{pic}</div>'
            f'<div class="wwa-ttl{tcls}">{H.escape(T)}</div><div class="wwa-txt{xcls}">{frame} <b>{body}</b>.</div></div>')


def slide(slug, today=None):
    """everything the lesson needs for the slide: html (the <section>), note (LESSON.notes entry), guide_html (the
    guideSlides entry), g3 (the guide3 entry without n), last / next (slugs or None), where (which sequence)."""
    T = dict(page_info(slug) or {}) if today is None else dict(today)
    T.setdefault('slug', slug); T.setdefault('pic', ''); T.setdefault('color', BLUE)
    pv, nx, where = neighbours(slug)
    P = page_info(pv) if pv else None
    N = page_info(nx) if nx else None
    tf, tc, ts = phrases(T['ican'])
    cards = []
    if P:
        pf, pc, ps = phrases(P['ican'])
        cards.append(_card('last', P, 'Last lesson', 'Last lesson we learned to', pc))
    cards.append(_card('today', T, 'Today', 'This lesson we will explore how to', clip(tf, 90), pin=True))
    if N:
        nf, nc, ns = phrases(N['ican'])
        cards.append(_card('next', N, 'Next', 'This will help us understand how to', clip(nf, 56)))
    path = '<div class="wwa-arr">➜</div>'.join(cards)
    html = (f'<section data-sec="{SEC}">{CSS}<div class="bar" style="background:{T["color"]}"><span>Where we are</span>'
            f'<small>{H.escape(T["title"])}</small></div><div class="wwa-path">{path}</div></section>')

    # ---- the words for the teacher
    g = _gr(slug)
    tS, tF = plain(ts), plain(tf)
    pS, pF = (plain(ps), plain(pf)) if P else ('', '')
    nF = plain(nf) if N else ''
    # guide3 SAY: one sentence, within the grade's word limit (check_guide3.py), the most that fits
    cands = []
    if P:
        cands += [f'Look at our path: last lesson we learned to {pS}, and today we {tS}.',
                  f'Last lesson we learned to {pS}, and today we {tS}.']
    cands += [f'Look at our path: today we {tS}.', f'Today we {tS}.', 'Look at our path: the star shows today’s lesson.']
    say = next((c for c in cands if wcount(c) <= LIM.get(g, 10)), cands[-1])
    if P:
        ask = 'What did we learn last lesson?'
        right = _fit([f'We learned to {pS}.', _cap(pS) + '.', _cap(plain(clip(pf, 30))) + '.', f'{P["title"]}.'], RIGHT_LIM.get(g, 22))
        mistake = 'Names today’s lesson, not last lesson.'
    else:
        ask = 'What will we learn today?'
        right = _fit([f'We will learn to {tS}.', _cap(tS) + '.', _cap(plain(clip(tf, 30))) + '.', f'{T["title"]}.'], RIGHT_LIM.get(g, 22))
        mistake = 'Talks about the warm-up, not today’s lesson.'
    g3 = {'say': say, 'ask': ask, 'look_for': {'right': right, 'mistake': mistake}}
    # the longer teacher wording (notes and the guide's More help)
    spoken = ['Look at our path.']
    if P: spoken.append(f'Last lesson we learned to {pS}.')
    spoken.append(f'Today we {tS}.')
    if N: spoken.append(f'Next we will learn to {plain(clip(nf, 46))}.')
    spoken.append('Point to the star: we are here.')
    stu = (f'Last lesson we learned to {pF}. ' if P else '') + f'This lesson we will explore how to {tF}.' + \
          (f' This will help us understand how to {nF}.' if N else '')
    do = 'Point to each card as you read it: ' + ', '.join(x for x in ('Last lesson' if P else '', 'Today (the star)', 'Next' if N else '') if x) + \
         '. Students point and repeat.' + (' PK and K: read the cards aloud.' if g in ('pk', 'k') else '')
    e = lambda s: H.escape(s, quote=False)
    note = e(f'STUDENTS: {stu}\nSAY: "{" ".join(spoken)}"\nASK: "{ask}"\nDO: {do}')
    guide_html = (f'<h4>Introduce</h4><p>{e(stu)}</p><h4>Teacher words</h4><p>“{e(" ".join(spoken))}”</p>'
                  f'<h4>How to do it</h4><ol><li>{e(do)}</li><li>Ask: “{e(ask)}”</li></ol>')
    return dict(html=html, note=note, guide_html=guide_html, g3=g3, last=pv, next=nx, where=where, n_cards=len(cards))
