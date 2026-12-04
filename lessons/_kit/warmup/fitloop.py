"""One page in the paper player's print (Tim, 4 Dec): render a grade, land it, open every paper's print view in the
paper player (the real layout, lessons/paper/paper.js), and for each paper that needs more than one page raise its
"lean" level (scheduler.lean_of: prefer compact review cards, then compact draws of today's, the recent and the Check
cards, then one-line mental facts); repeat. The levels are saved in fit_overrides.json (committed) so every build gives
the same papers.

  python3 -m http.server 8979 (repo root)    then    python3 -m warmup.fitloop G2 [--port 8979] [--rounds 4]
Prints each round's count of papers over one page, and the papers still over at the end.
"""
import json
import os
import subprocess
import sys

from . import catalog as C
from . import render as R

HERE = os.path.dirname(os.path.abspath(__file__))
OVR = os.path.join(HERE, 'fit_overrides.json')
PROBE = os.path.join(HERE, 'print_pages.js')
MAXLEAN = 3


def probe(files, port):
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    out = subprocess.run(['node', PROBE, str(port), *files], capture_output=True, text=True, env=env, cwd=C.ROOT, check=True).stdout
    return json.loads(out.strip().splitlines()[-1])


def land(slugs):
    subprocess.run([sys.executable, os.path.join(C.KIT, 'land_papers.py'), '--dir', R.OUT, '--only', ','.join(slugs)],
                   check=True, cwd=C.KIT, stdout=subprocess.DEVNULL)


def main(argv):
    grade = argv[0]
    opt = dict(zip(argv[1::2], argv[2::2]))
    port, rounds = int(opt.get('--port', 8979)), int(opt.get('--rounds', 4))
    ovr = json.load(open(OVR)) if os.path.isfile(OVR) else {}
    slugs = C.slugs(grade)
    todo = slugs
    for rnd in range(rounds + 1):
        from importlib import reload
        from . import scheduler as S
        S._LEAN.clear(); S._LEAN.update(ovr)
        for s in todo: R.build(s, R.OUT)
        land(todo)
        files = [f'lessons/papers/{s}/{k}-{lv}.json' for s in todo for k in ('warmup', 'homework') for lv in ('core', 'support')]
        res = probe(files, port)
        over = [f for f, pages in res.items() if pages > 1]
        print(f'round {rnd}: {len(files)} papers checked, {len(over)} over one page')
        if not over or rnd == rounds: break
        raised = 0
        for f in over:
            slug, name = f.split('/')[-2], f.split('/')[-1][:-5]
            kind, lv = name.split('-')
            key = f'{slug}|{kind}|{lv.capitalize()}'
            if ovr.get(key, 0) < MAXLEAN: ovr[key] = ovr.get(key, 0) + 1; raised += 1
        json.dump(dict(sorted(ovr.items())), open(OVR, 'w'), indent=0)
        if not raised: break
        todo = sorted({f.split('/')[-2] for f in over})
    for f in over: print('  still over:', f)
    return over


if __name__ == '__main__':
    main(sys.argv[1:])
