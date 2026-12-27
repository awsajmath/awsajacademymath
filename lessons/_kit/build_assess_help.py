#!/usr/bin/env python3
"""Help on the assessments (Tim, 23 Dec: tools, Show me and step by step animations on every assessment problem).

Writes lessons/tests/help/<folder>.json: for each question of the folder's items.json, where its help comes from.
lessons/paper/paper.js reads it when the assessment is opened with &help=1.

  {"<question id>": {"l": "<lesson>", "q": "youdo-3"}}          the help of that lesson problem, read from the lesson itself
  {"<question id>": {"l": ..., "q": ..., "card": html, "write": {...}, "ask": html}}
                                                                a question with its own numbers: its own guide note
                                                                (Best tools, Make it, See it), written steps (as in
                                                                lessons/steps-write/) and the problem as a lesson would show it

The source is lessons/_kit/assess_help/*.json: {"<fingerprint>": entry}. A question is found by its words, answer and
picture, so a changed question loses its entry (it is then listed here): give it a new one.

The new problems of the reteach page (lessons/reteach/) are in lessons/_kit/reteach/picks.json: {"<pick_key>": pick},
written into the question's entry as "new". A pick is "r:youdo-3" (that lesson problem's match in regen_matches.json, new
numbers), "s:0" or "t:0" (that skill or type of the lesson's Mastery Practice) or {"x": [[prompt, answer], [prompt, answer]]}
(2 written problems). A question with no pick gets its own lesson problem's match, so a changed question still works.

  python3 lessons/_kit/build_assess_help.py            write the files, list the questions with no help
  python3 lessons/_kit/build_assess_help.py --check    fail when a file is out of date or a question has no help
"""
import glob, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TESTS = os.path.join(ROOT, 'lessons', 'tests')


def plain(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', str(x or ''))).strip()


def cells(html):
    """The question cards of an assessment page, in order."""
    out = []
    for m in re.finditer(r'<div\b(?=[^>]*\bdata-q=")(?=[^>]*\bclass="(?:[^"]* )?cell\b)', html):
        i, d = m.start(), 0
        for t in re.finditer(r'<div\b|</div>', html[i:]):
            d += 1 if t.group() != '</div>' else -1
            if d == 0:
                out.append(html[i:i + t.end()])
                break
    return out


def clean(cell):
    """A card without its number, standard and sizes: the same question on two papers gives the same text."""
    return re.sub(r' style="[^"]*"| data-wp="\d+"| data-q="[^"]*"|<span class="(ccss qc|num)">[^<]*</span>', '', cell)


def forms(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'forms':
                yield from v.items()
            else:
                yield from forms(v)


def items(o, grade=''):
    if isinstance(o, dict):
        if 'prompt' in o and 'kind' in o:
            yield o, grade
        else:
            for v in o.values():
                yield from items(v, o.get('grade') or grade)
    elif isinstance(o, list):
        for v in o:
            yield from items(v, grade)


def lesson(o):
    s = o['source_lesson']
    return s if isinstance(s, str) else s['url'].strip('/').split('/')[-1]


def fingerprint(o, cell):
    key = json.dumps([plain(o['prompt']), str(o['answer']), str(o.get('answer_line')), lesson(o), clean(cell)], ensure_ascii=False)
    return hashlib.sha1(key.encode()).hexdigest()[:12]


def pick_key(o):
    """The question by its words, answer and lesson, not its card: a new color or picture, or another place on the paper, keeps its new problems."""
    key = json.dumps([plain(o['prompt']), str(o['answer']), str(o.get('answer_line')), lesson(o)], ensure_ascii=False)
    return hashlib.sha1(key.encode()).hexdigest()[:12]


def questions():
    """(folder, form, question, its card, fingerprint, grade) for every question of every assessment."""
    for f in sorted(glob.glob(os.path.join(TESTS, '*', 'items.json'))):
        with open(f, encoding='utf-8') as h:
            d = json.load(h)
        folder = os.path.basename(os.path.dirname(f))
        for name, F in forms(d):
            paper = d.get('paper') if isinstance(d.get('paper'), dict) else {}
            p = os.path.join(TESTS, re.sub(r'\.pdf$', '.html', F.get('html') or F.get('paper') or paper.get(name) or ''))
            if not os.path.exists(p):
                p = p.replace('domain-pre', 'pre').replace('domain-post', 'post')
            with open(p, encoding='utf-8') as h:
                cs = cells(h.read())
            part1 = list(items((d.get('part1') or {}).get('items') or [])) if name == 'pre' else []
            its = part1 + list(items(F))
            if len(cs) != len(its):
                sys.exit(f'{folder} {name}: {len(its)} questions but {len(cs)} cards on its page')
            for (o, g), c in zip(its, cs):
                yield folder, name, o, c, fingerprint(o, c), g or d.get('grade') or ''


def table():
    T = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', '_kit', 'assess_help', '*.json'))):
        if os.path.basename(f).startswith('same'): continue          # check_assess_help.py's list
        with open(f, encoding='utf-8') as h:
            T.update(json.load(h))
    return T


def main():
    check, T, out, missing, used = '--check' in sys.argv, table(), {}, [], set()
    with open(os.path.join(ROOT, 'lessons', '_kit', 'reteach', 'picks.json'), encoding='utf-8') as h:
        new = json.load(h)
    n = nopick = 0
    for folder, form, o, _, fp, _ in questions():
        n += 1
        if fp in T:
            out.setdefault(folder, {})[o['id']] = dict(T[fp], new=new[pick_key(o)]) if pick_key(o) in new else T[fp]
            nopick += pick_key(o) not in new
            if pick_key(o) not in new and not folder.startswith('strand'):
                print('no reteach pick:', pick_key(o), folder, o['id'], plain(o['prompt'])[:70])
            used.add(fp)
        else:
            missing.append((folder, form, o['id'], plain(o['prompt'])))
    stale = []
    os.makedirs(os.path.join(TESTS, 'help'), exist_ok=True)
    have = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(TESTS, 'help', '*.json'))}
    for folder, H in out.items():
        p = os.path.join(TESTS, 'help', folder + '.json')
        text = json.dumps(H, ensure_ascii=False, separators=(',', ':')) + '\n'
        old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
        if old != text:
            stale.append(folder)
            if not check:
                with open(p, 'w', encoding='utf-8') as h:
                    h.write(text)
    for folder in have - set(out):
        stale.append(folder)
        if not check:
            os.remove(os.path.join(TESTS, 'help', folder + '.json'))
    print(f'{n} question places, {n - len(missing)} with help, {len(missing)} without; {len(T) - len(used)} table entries not used; '
          f'{nopick} with no reteach pick (strand tests have none); {len(stale)} files {"out of date" if check else "written"}')
    for m in missing[:20]:
        print('  no help:', *m)
    if check and (stale or missing):
        sys.exit(1)


if __name__ == '__main__':
    main()
