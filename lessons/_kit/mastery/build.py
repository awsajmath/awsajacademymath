#!/usr/bin/env python3
"""Mastery Practice (Tim, 23 Dec): writes lessons/<slug>/mastery.js from content.py and links it in the lesson's page.
  python3 lessons/_kit/mastery/build.py          write
  python3 lessons/_kit/mastery/build.py --check  list what is out of date
The lesson's player (lessons/player/mastery.js) makes the slides from it, lessons/mastery/?l=<slug> its paper and key."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import LESSONS
import glob, importlib, skill
from draw import T, keep, plain

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
fill = lambda s: re.sub(r'\[\[(?:w\|)?(.*?)\]\]', r'\1', plain(s))


# a comparison (1/3 ___ 8/9) says what goes on the line
SIGN = 'Write <, > or =. ', '<span class="ms-ask">Write &lt;, &gt; or =.</span>'


def prob(p):
    d = dict(prompt=(SIGN[1] if re.fullmatch(r'[\d /.,%]+ ___ [\d /.,%]+', p['prompt']) else '') + T(keep(p['prompt'])).replace(' first: ', ' first:<br>'), q=p['q'], text=(SIGN[0] if re.fullmatch(r'[\d /.,%]+ ___ [\d /.,%]+', p['prompt']) else '') + plain(p['prompt']), ck=[T(x) for x in p['how']], how=[fill(x) for x in p['how']],
                done=p['done'], ans=T(p['ans']), atext=p['ans'], tools=p['tools'], say=list(p['say']), pic=p['pic'], make=p['make'], see=p['see'])
    if p.get('sum'): d['sum'] = p['sum']      # [the bare sum, its answer, a story's last line]: for a tool that cannot read the words
    if p.get('fig'): d['fig'] = p['fig']      # [before, after]: the Steps' own picture
    for k in ('art', 'key', 'big', 'short'):   # the question's picture; the answer's picture; a tall picture; the short answer the Steps and tools end on
        if p.get(k): d[k] = p[k]
    return d


def own_std(slug):      # a lesson whose generator has no standard: the one on the lesson's page
    m = re.search(r'"ccss": *"([^"]*)"', open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read())
    return m[1].replace(', ', ' · ') if m and re.match(r'[K1-8]\.[A-Z]+\.', m[1]) else ''


def data(slug, l):
    d = dict(slug=slug, grade=l['grade'], cls=l['cls'], std=l['std'] or own_std(slug), title=l['title'],
                types=[dict(name=t['name'], chart=t['chart'], finish=[prob(p) for p in t['finish']], own=[prob(p) for p in t['own']]) for t in l['types']],
                exit=[prob(p) for p in l['exit']])
    if l.get('skill'): d['skill'] = [dict({k: t[k] for k in ('name', 'kind', 'cols', 'h')}, own=[prob(p) for p in t['own']]) for t in l['skill']]      # skill.py
    return d


TAG = '<script src="mastery.js"></script>\n<script src="../player/mastery.js"></script>\n'
CSS = '<link rel="stylesheet" href="../player/mastery.css">\n'


def page(h):
    if '../player/mastery.js' not in h:
        h = h.replace('<script src="../player/tools.js"></script>', TAG + '<script src="../player/tools.js"></script>', 1)
    if '../player/mastery.css' not in h:
        h = h.replace('<link rel="stylesheet" href="../player/nav.css">', CSS + '<link rel="stylesheet" href="../player/nav.css">', 1)
    assert '../player/mastery.js' in h and '../player/mastery.css' in h
    return h


def main():
    stale, names = [], []
    # every file here with a lessons() of its own: a new family of problems is a new file, nothing to add here
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '*.py'))):
        n = os.path.basename(f)[:-3]
        if n in ('build', 'check_steps', 'content', 'draw', 'order', 'skill'): continue
        names.append(n)
        for slug, l in importlib.import_module(n).lessons().items():
            assert slug not in LESSONS, f'{slug} is in two files'
            LESSONS[slug] = l
    miss = skill.add(LESSONS, names + ['content'])
    if miss: print(f'no new problems for the skill page of {len(set(s for s, _ in miss))} lessons:', *sorted(set(s for s, _ in miss)))
    for slug, l in LESSONS.items():
        d = os.path.join(ROOT, 'lessons', slug)
        js = '/* made by lessons/_kit/mastery/build.py: edit content.py there, not here */\nwindow.MASTERY = ' + json.dumps(data(slug, l), ensure_ascii=False, separators=(',', ':')) + ';\n'
        for f, make in (('mastery.js', lambda _: js), ('index.html', page)):
            p = os.path.join(d, f)
            old = open(p, encoding='utf-8', newline='').read() if os.path.isfile(p) else ''
            new = make(old)
            if new != old:
                stale.append(f'{slug}/{f}')
                if '--check' not in sys.argv:
                    open(p, 'w', encoding='utf-8', newline='').write(new)
    # the lessons that have Mastery Practice, for the lesson rows (home page, pacing guide, pathways)
    p, new = os.path.join(ROOT, 'lessons', 'mastery', 'list.json'), json.dumps(sorted(LESSONS), indent=0) + '\n'
    if not os.path.isfile(p) or open(p, encoding='utf-8').read() != new:
        stale.append('mastery/list.json')
        if '--check' not in sys.argv: open(p, 'w', encoding='utf-8').write(new)
    print('\n'.join(stale) or 'up to date')
    sys.exit(1 if stale and '--check' in sys.argv else 0)


if __name__ == '__main__':
    main()
