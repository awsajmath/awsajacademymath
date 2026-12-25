#!/usr/bin/env python3
"""Makes lessons/challenge/ (the challenge task of every unit) from the tasks in this folder.
  python3 lessons/_kit/challenge/build.py          every grade (about a minute)
  python3 lessons/_kit/challenge/build.py g4 k     only these grades
  python3 lessons/_kit/challenge/build.py --check  every unit with lessons on a calendar has a task with its files, and no other file is there
index.json: {unit id: [folder/name, the question]}, read by home/challenge.js. For each task: <name>.pdf (the student page),
<name>-key.pdf (the teacher page), <name>.webp (the slide) and <name>.json (the slide in the paper player,
lessons/paper/?src=lessons/challenge/g4/fractions-b.json). About 5 MB in all."""
import concurrent.futures as cf, glob, html, json, os, re, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '../../..')); OUT = os.path.join(ROOT, 'lessons/challenge')
GR = {'pk': 'PK', 'k': 'K', 'g1': 'G1', 'g2': 'G2', 'g3': 'G3', 'g4': 'G4', 'g5': 'G5'}


def units():
    """{grade: {unit name: unit id}} for every unit that has lessons on a pacing calendar"""
    s = json.load(open(os.path.join(ROOT, 'home/sequence.json'), encoding='utf-8')); u = {}
    for p in s['paces'].values():
        for i in p['items']:
            if i['k'] == 'l' and i.get('u'):
                u.setdefault(i['g'], {})[s['units'][i['u']]] = i['u']
    return u


def plain(t):
    t = re.sub(r'<span class="fr[^"]*"><i>(.*?)</i><i>(.*?)</i></span>', r'\1/\2', t)
    return html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' ')


def grade(g):
    subprocess.run([sys.executable, os.path.join(HERE, g + '.py')], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
    subprocess.run(['node', os.path.join(HERE, 'render.js'), g], check=True)
    for f in glob.glob(os.path.join(OUT, g, '*.png')):
        Image.open(f).convert('RGB').save(f[:-4] + '.webp', lossless=True, method=4); os.remove(f)


def lists():
    U, index = units(), {}
    for g, G in GR.items():
        T = json.load(open(os.path.join(HERE, 'build', g + '.json'), encoding='utf-8'))
        for t in T:
            name, unit = t['id'][len(g) + 1:], html.unescape(t['unit'])
            index[U[G][unit]] = [g + '/' + name, plain(t['ask'])]
            item = {'format': 'awsaj-paper/1', 'paper': {'kind': 'challenge', 'title': 'Challenge', 'subtitle': unit, 'grade': G,
                    'pdf': f'lessons/challenge/{g}/{name}.pdf', 'key_pdf': f'lessons/challenge/{g}/{name}-key.pdf'},
                    'items': [{'id': 'challenge-' + t['id'], 'n': 1, 'prompt': plain(t['ask'] + ' ' + t['sub']).strip(), 'image': f'lessons/challenge/{g}/{name}.webp', 'kind': 'text', 'ccss': [t['std']],
                              'answer_line': plain(t['say']).strip('“”').replace('____', '___'),
                              'teacher': {'introduce': 'This task has more than 1 right answer. The first one is done for you.', 'say': plain(t['ask'] + ' ' + t['sub']).strip(),
                                          'ell': 'Read it out loud. Point to the first answer. Then use the green Say sentence.', 'tier2': 'Materials: ' + plain(t['need']), 'if_stuck': plain(t['stuck']) + ' Then ask: ' + plain(t['ask2'])},
                              'supports': {'visual': ['Point to the first answer. Ask: "What can we change?"'], 'concrete': ['Materials: ' + plain(t['need'])]}}]}
            json.dump(item, open(os.path.join(OUT, g, name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(dict(sorted(index.items())), open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def check():
    idx = json.load(open(os.path.join(OUT, 'index.json'), encoding='utf-8')); want = {i for g in units().values() for i in g.values()}; bad = []
    bad += ['no challenge task for unit ' + i for i in sorted(want - set(idx))] + ['a task for a unit with no lessons: ' + i for i in sorted(set(idx) - want)]
    files = {f'{p}{e}' for p, _ in idx.values() for e in ('.pdf', '-key.pdf', '.webp', '.json')} | {'index.json'}
    have = {os.path.relpath(os.path.join(d, f), OUT) for d, _, F in os.walk(OUT) for f in F}
    bad += ['missing ' + f for f in sorted(files - have)] + ['not used ' + f for f in sorted(have - files)]
    print('\n'.join(bad) or f'{len(idx)} units, {len(files)} files: ok'); return 1 if bad else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check())
    with cf.ThreadPoolExecutor(3) as x: list(x.map(grade, a or GR))
    if not a or all(os.path.exists(os.path.join(HERE, 'build', g + '.json')) for g in GR): lists()
    sys.exit(check())
