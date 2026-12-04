"""Every choice item in every lessons/tests/*/items.json: the Google Form, the key paper and the student paper agree.
  Form   single choice: exactly one of its choices matches `accept` (case, spaces and a final period ignored);
         multi (a checkbox question): every `accept` value is a choice, at least 2, no duplicate choices.
  paper  the item's card on the student paper prints the same choices (when the card prints choices).
  key    the key paper rings (class kc) exactly the right choices, and nothing else, on that card.
A paper built in the player (the form's `paper` is an awsaj-paper/1 .json, e.g. weekly quizzes): the same checks on the
JSON. paper = the item's choices there (its `work` choice spans, else `choices`); key = the choice(s) the player rings
(lessons/paper/paper.js: the index in `answer`, else the choice whose words equal `answer`, or each of "A and B").
Prints every failure and the counts; exit code 1 when anything fails.
Usage: python3 lessons/_kit/tests/check_choice_agree.py [folder ...]
       python3 lessons/_kit/tests/check_choice_agree.py --papers [papers folder ...]   warm-up and homework papers"""
import glob, html as H, json, os, re, sys

T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests')


def plain(s):
    s = re.sub(r'<svg\b.*?</svg>', ' ', str(s or ''), flags=re.S)
    s = re.sub(r'<span class="fn">(.*?)</span>\s*<span class="fd">(.*?)</span>', r'\1/\2', s)
    s = re.sub(r'</?[A-Za-z][^>]*>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


def norm(s):
    s = plain(s).lower().replace('−', '-').replace('’', "'")
    s = re.sub(r'^[a-h]\)\s*', '', s)
    s = re.sub(r'\s*/\s*', '/', s)
    return re.sub(r'[\s.]+$', '', s).strip()


def walk(x):
    if isinstance(x, dict):
        if 'id' in x and 'kind' in x: yield x
        else:
            for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)


def spans(h, cls_re):
    """(classes, inner html) of every <span class="ch ..."> (nested spans kept whole)."""
    out = []
    for m in re.finditer(r'<span class="(ch(?: [a-z0-9]+)*)">', h):
        i, depth = m.end(), 1
        for t in re.finditer(r'<span\b[^>]*>|</span>', h[i:]):
            depth += 1 if t.group(0) != '</span>' else -1
            if depth == 0: out.append((m.group(1).split(), h[i:i + t.start()])); break
    return out


def cells(h):
    """printed question number -> the HTML of its card."""
    out = {}
    starts = [m.start() for m in re.finditer(r'<div [^>]*class="cell\b', h)]
    starts.append(len(h))
    for a, b in zip(starts, starts[1:]):
        c = h[a:b]
        m = re.search(r'<span class="num">\s*(\d+)\s*</span>', c)
        if m: out.setdefault(m.group(1), c)
    return out


def json_pages(path):
    """an awsaj-paper/1 file: item id -> (printed choices, the choices the key rings)."""
    d = json.load(open(path, encoding='utf-8'))
    out = {}
    for it in [x for s in (d.get('sections') or [{'items': d.get('items') or []}]) for x in s.get('items') or []]:
        w = str(it.get('work') or '')
        ch = [x for _, x in spans(w, None)] if 'class="ch' in w else list(it.get('choices') or [])
        a = it.get('answer')
        both = [x.strip().lower() for x in re.split(r'\s+and\s+', str(a))] if 'class="ch' in w else []
        ringed = [ch[a]] if isinstance(a, int) and 0 <= a < len(ch) else [c for c in ch if plain(c).lower() == str(a).lower()
                                                                          or (len(both) > 1 and plain(c).lower() in both)]
        out[it['id']] = ([norm(c) for c in ch], sorted({norm(c) for c in ringed}))
    return out


def main(only):
    n = single = multi = 0; fails = []
    for p in sorted(glob.glob(os.path.join(T, '*', 'items.json'))):
        fo = os.path.basename(os.path.dirname(p))
        if only and fo not in only: continue
        d = json.load(open(p, encoding='utf-8'))
        for vk, v in (d.get('versions') or {}).items():
            for fk, f in v['forms'].items():
                stem = os.path.join(os.path.dirname(p), f'{vk}-{fk}')
                pages = {}
                js = os.path.join(T, str(f.get('paper') or '')) if str(f.get('paper') or '').endswith('.json') else None
                built = json_pages(js) if js and os.path.exists(js) else None
                if js and built is None: fails.append(f'{fo} {vk}/{fk}: paper file {f["paper"]} not found')
                for kind, suf in (('paper', '.html'), ('key', '-key.html')):
                    pages[kind] = cells(open(stem + suf, encoding='utf-8').read()) if os.path.exists(stem + suf) else None
                for it in f['items']:
                    if it.get('kind') != 'choice' or it.get('form') == 'paper': continue
                    n += 1
                    iid = it['id']; ch = it.get('choices') or []; acc = it.get('accept') or []
                    cn = [norm(c) for c in ch]; an = {norm(a) for a in acc}
                    right = sorted({c for c in cn if c in an})
                    if len(set(cn)) != len(cn): fails.append(f'{fo} {iid}: duplicate choices {ch}')
                    if it.get('multi'):
                        multi += 1
                        if len(acc) < 2 or not all(norm(a) in cn for a in acc):
                            fails.append(f'{fo} {iid}: multi item, accept {acc} not all among choices {ch}')
                    else:
                        single += 1
                        if len(right) != 1:
                            fails.append(f'{fo} {iid}: {len(right)} right options on the Form (choices {ch}, accept {acc})')
                    num = str(it.get('n'))
                    if js:                                   # built in the player: check the JSON it builds from
                        if built is None: continue
                        if iid not in built: fails.append(f'{fo} {iid}: not in {f["paper"]}'); continue
                        printed, ringed = built[iid]
                        if printed and sorted(printed) != sorted(cn): fails.append(f'{fo} {iid}: the paper JSON has {printed}, items.json has {cn}')
                        if printed and ringed != right: fails.append(f'{fo} {iid}: the key rings {ringed}, Form right option(s) {right}')
                        continue
                    for kind in ('paper', 'key'):
                        cs = pages[kind]
                        if cs is None: fails.append(f'{fo} {iid}: no {kind} page {stem}'); continue
                        c = cs.get(num)
                        if c is None: fails.append(f'{fo} {iid}: question {num} not found on the {kind} page'); continue
                        sp = spans(c, None)
                        if not sp: continue          # choices only in a picture (letters under drawings) or as words in the prompt
                        printed = [norm(x) for _, x in sp]
                        if kind == 'paper' and sorted(printed) != sorted(cn):
                            fails.append(f'{fo} {iid}: paper prints {printed}, items.json has {cn}')
                        if kind == 'key':
                            ringed = sorted({norm(x) for cl, x in sp if 'kc' in cl})
                            if ringed != right:
                                fails.append(f'{fo} {iid}: key rings {ringed}, Form right option(s) {right}')
    print(f'choice items {n} (single {single}, multi {multi}); failures {len(fails)}')
    for x in fails: print('  FAIL', x)
    return 1 if fails else 0


def papers(dirs):
    """Warm-up and homework papers (lessons/papers/<slug>/*.json, or a warmup.render out folder): every choice item
    prints distinct choices and the key rings exactly one, the right one (the same reading as lessons/paper/paper.js)."""
    n = 0; fails = []
    for d in dirs:
        for p in sorted(glob.glob(os.path.join(d, '*', '*.json'))):
            if not re.search(r'(warmup|homework)-(core|support)\.json$', p): continue
            raw = json.load(open(p, encoding='utf-8'))
            items = {it['id']: it for s in raw.get('sections') or [] for it in s.get('items') or []}
            for iid, (printed, ringed) in json_pages(p).items():
                it = items[iid]
                if it.get('kind') not in ('choice', 'circle') and not printed: continue
                if not printed: continue
                n += 1
                ch = it.get('choices') or []
                keys = [c if str(c).lstrip().startswith('<svg') else norm(c) for c in ch] if ch else printed
                odd = isinstance(it.get('answer'), int) and 0 <= it['answer'] < len(keys) and keys.count(keys[it['answer']]) == 1 \
                    and len(set(keys)) == 2 and len(keys) >= 3                     # "circle the one that is different"
                if len(set(keys)) != len(keys) and not odd: fails.append(f'{p}: {iid}: two choices are the same')
                if len(ringed) != 1 and not (ch and all(str(c).lstrip().startswith('<svg') for c in ch)):
                    fails.append(f'{p}: {iid}: the key rings {ringed or "nothing"}')
                a = it.get('answer')
                if isinstance(a, int) and not 0 <= a < len(ch): fails.append(f'{p}: {iid}: answer index {a} of {len(ch)}')
                if it.get('kind') == 'choice' and ch and it.get('paper_answer') != 'ABCDEFGH'[ch.index(a)] if a in ch else False:
                    fails.append(f'{p}: {iid}: paper_answer {it.get("paper_answer")} is not the letter of {a!r}')
    print(f'paper choice items {n}; failures {len(fails)}')
    for x in fails[:100]: print('  FAIL', x)
    return 1 if fails else 0


if __name__ == '__main__':
    if '--papers' in sys.argv:
        ds = [a for a in sys.argv[1:] if a != '--papers'] or [os.path.join(T, '..', 'papers')]
        sys.exit(papers(ds))
    sys.exit(main(set(sys.argv[1:])))
