"""Names every place to write, tap or tick in the book, for the page where teachers fill it in on the screen.
data-w: a line, a group of lines (data-lines) or an empty cell to write in; data-kind="number" for the order cards.
data-pick: a group of choices, with data-o on each choice. data-tick: a box to tick.
The value is a name that is one of a kind in the book: page id + label, or page id + row + column. It does not depend on the look.
build.py runs this on each page. A changed label changes the id, so keep a label once teachers have typed under it."""
import re
from bs4 import BeautifulSoup

KEEP = {'a5-3-what-will-we-print-choose-all-you': 'a5-3-what-will-we-print-circle-it',
        'cover-my-partner-if-you-have-one': 'cover-my-partner',
        'today-step-open-ma3loomat-tap': 'today-step-open-a-new-tab-type-this',
        'today-step-in-the-yellow-bar-at-the': 'today-step-bookmark-it-press-ctrl-and',
        'today-step-tap-pair-page-at-the-top': 'today-step-in-a-second-tab-open-the',
        's2-step-start-from-ma3loomat-again': 's2-step-open-home-from-your',
        's2-step-tap-pair-page-tap-your-grade': 's2-step-open-the-pair-page-in-a',
        'a8-we-can-open-the-site-from-yes': 'a8-the-site-is-bookmarked-yes',
        'a8-we-can-open-the-site-from-not-yet-by': 'a8-the-site-is-bookmarked-not-yet-by'}   # new words, old name
def slug(t, n=38):
    t = re.sub(r'[^a-z0-9]+', '-', t.lower().replace('’', '')).strip('-')
    return t if len(t) <= n else t[:n].rsplit('-', 1)[0]
def text(e): return re.sub(r'\s+', ' ', e.get_text(' ')).strip()
def cls(e): return e.get('class') or []

def mark(pid, body, used):
    d = BeautifulSoup(body, 'html.parser')
    def put(e, name, kind):
        if any(e.get(a) for a in ('data-w', 'data-pick', 'data-tick')): return
        base = f'{pid}-{name or kind}'; f = base; k = 2
        while f in used: f = f'{base}-{k}'; k += 1
        f = KEEP.get(f, f); used.add(f); e['data-' + {'pick': 'pick', 'tick': 'tick'}.get(kind, 'w')] = f
        if kind == 'number': e['data-kind'] = kind
        if kind == 'pick':
            for o in e.find_all(['span', 'div'], recursive=False): o['data-o'] = slug(text(o))
    def before(e):                       # the nearest words in front of e, in its own box
        while e is not None and e.name != '[document]':
            for s in e.find_previous_siblings():
                if text(s) and 'm' not in cls(s) and 'sq' not in cls(s): return text(s)
            e = e.parent
        return ''
    # tables: an empty cell to write in, a Yes box to tick, a cell with two choices
    for t in d.find_all('table'):
        head = [text(h) for h in t.find_all('th')]
        for r, tr in enumerate(t.find_all('tr')):
            td = tr.find_all('td', recursive=False)
            if not td: continue
            row = next((text(c) for c in td if text(c) and 'm' not in cls(c.find() or c) and not c.find(class_='opts') and not c.find('br')), '') or f'row-{r}'
            for c, x in enumerate(td):
                col = head[c] if c < len(head) else str(c)
                name = slug(row, 26) + '-' + slug(col, 20)
                if not text(x) and x.find('i'): put(x.find('i'), name, 'tick')
                elif not text(x) and not x.find(): put(x, name, 'tick' if col.lower() == 'yes' else 'text')
                elif x.find('br') and text(x) == 'Grade level Intervention':
                    x.clear(); a = d.new_tag('span'); a.string = 'Grade level'; b = d.new_tag('span'); b.string = 'Intervention'
                    x.extend([a, d.new_tag('br'), b]); put(x, name, 'pick')
                elif text(x).endswith(':') and len(text(x)) < 20: put(x, name, 'text')
                elif x.find(class_='opts'): put(x.find(class_='opts'), name, 'pick')
    bare = lambda e: 'ln' in cls(e) and not e.find('span')
    for e in d.select('.ln'):            # two or more empty lines under one label
        nx = e.find_next_sibling()
        if bare(e) and nx is not None and bare(nx) and not e.parent.get('data-lines'):
            grp = [e]
            while (s := grp[-1].find_next_sibling()) is not None and bare(s): grp.append(s)
            name = slug(before(e)); w = d.new_tag('div'); w['data-lines'] = str(len(grp)); e.insert_before(w)
            for g in grp: w.append(g.extract())
            put(w, name, 'text')
    for e in d.select('.ln'):
        if e.parent.get('data-lines'): continue
        put(e.find('i', recursive=False), slug(text(e.find('span') or e)) or slug(before(e)), 'text')
    # lines that belong to one answer become one field
    for c in ('wl', 'nl'):
        for e in d.select('.' + c):
            if e.parent.get('data-lines'): continue
            grp = [e]
            while (s := grp[-1].find_next_sibling()) is not None and c in cls(s): grp.append(s)
            name = 'notes' if c == 'nl' and 'notes' in cls(e.parent) else slug(before(e))
            w = d.new_tag('div'); w['data-lines'] = str(len(grp)); e.insert_before(w)
            for g in grp: w.append(g.extract())
            put(w, name, 'text')
    for e in d.find_all('div', style=re.compile(r'^border-bottom:1px solid #a9a195;height')): put(e, slug(text(e.parent)), 'text')
    # choices
    for e in d.select('.opts'):
        put(e, slug(text(e.parent.find('h4')), 24) if 'sort' in cls(e.parent) else slug(before(e)), 'pick')
    for e in d.select('.pk'):
        if not e.find_parent(attrs={'data-pick': True}): put(e.parent, slug(before(e.parent)), 'pick')
    for e in d.select('.rate'): put(e, slug(before(e)), 'pick')
    # boxes
    for e in d.select('.ordbox'): put(e, 'order-' + slug(text(e.parent)), 'number')
    for e in d.select('.steps .bxk'): put(e, 'step-' + slug(text(e.parent.find_all('span', recursive=False)[-1]), 28), 'tick')
    for e in d.select('.done > i'): put(e, 'ready', 'tick')
    for e in d.select('.tried > i'): put(e, 'tried', 'tick')
    for g in d.select('.check'):
        lab, k = '', 0
        for x in g.find_all(recursive=False):
            if x.name == 'i': k += 1; put(x, slug(lab, 28) + f'-{k}', 'tick')
            elif text(x): lab, k = text(x), 0
    for e in d.select('.abox'): put(e, 'answer-' + text(e), 'text'); e['data-kind'] = 'answer'
    for e in d.select('.bxk'):           # boxes outside a list of steps
        if not e.get('data-tick'): put(e, 'watch-' + slug(text(e.parent)), 'tick')
    if pid == 'iv':                      # the table of first lessons: tap one cell
        t = next(t for t in d.find_all('table') if 'Starts at' in t.get_text()); used.add('iv-our-first-lesson-cell'); t['data-pick'] = 'iv-our-first-lesson-cell'
        for tr in t.find_all('tr')[1:]:
            c = tr.find_all('td')
            for k, x in enumerate(c[1:], 1): x['data-o'] = slug(text(c[0]) + ' ' + str(k) + ' ' + text(x), 60)
    for e in d.select('.fields > div'): put(e, slug(text(e)), 'text')
    dress(pid, d)
    return str(d)

STOP = {'card2', 'done', 'notes', 'drive', 'foot', 'tip', 'find', 'why', 'two', 'gsec'}
def dress(pid, d):
    """The look: a title and what belongs to it become a card. Cards to write or choose in get class w (a red bar), the others a blue bar."""
    if pid not in ('today', 'answers', 'notes'):
        for h in d.find_all('h2', recursive=False):
            grp = [h]; s = h.find_next_sibling()
            while s is not None and s.name != 'h2' and not STOP & set(cls(s)) and not s.find('h2') and not s.select('.card2,.gsec'): grp.append(s); s = s.find_next_sibling()
            w = d.new_tag('div'); w['class'] = ['card2']; h.insert_before(w)
            for g in grp: w.append(g.extract())
    for c in d.select('.card2'):
        if c.select('[data-w],[data-pick]') or [x for x in c.select('[data-tick]') if not x.find_parent(class_='steps')]: c['class'] = cls(c) + ['w']
