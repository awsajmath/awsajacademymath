"""One page in the paper player's print (Tim, 4 Dec; warmups-fitloop-2's loop, ported to the current scheduler,
warmups-all-2): measure papers in the paper player (print_pages.js, the real layout in Chromium); for each paper that
prints on more than one page, add what the player found over the room (+ MARGIN mm) to the paper's entry in
fit_overrides.json; re-render and land those lessons; measure them again; repeat. The scheduler's swaps (other review
cards, other draws of the same lesson question, the facts' order, shorter mental facts) then keep going until the paper
has that much more room. Nothing is removed and no drawing is made smaller: it only picks among the cards the scheduler
already may pick.

  python3 -m http.server 8806 (repo root)
  cd lessons/_kit && python3 -m warmup.fitloop <paper list> [--port 8806] [--rounds 3]
<paper list>: one paper per line, "lessons/papers/<slug>/<warmup|homework>-<core|support>.json" (the pagecount lists'
"<slug>/<kind>-<level>" also work). Prints each round's count, the papers still over at the end, and writes them to
<paper list>.left.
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
MARGIN = 3
MAXX = 80


def probe(files, port):
    lst = os.path.join(R.OUT, 'fitloop-list.txt'); os.makedirs(R.OUT, exist_ok=True)
    open(lst, 'w').write('\n'.join(files) + '\n')
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    out = subprocess.run(['node', PROBE, str(port), lst], capture_output=True, text=True, env=env, cwd=C.ROOT, check=True).stdout
    return json.loads(out.strip().splitlines()[-1])


def land(slugs):
    subprocess.run([sys.executable, os.path.join(C.KIT, 'land_papers.py'), '--dir', R.OUT, '--only', ','.join(slugs)],
                   check=True, cwd=C.KIT, stdout=subprocess.DEVNULL)


def key(f):
    slug, name = f.split('/')[-2], f.split('/')[-1][:-5]
    kind, lv = name.split('-')
    return f'{slug}|{kind}|{lv.capitalize()}'


def main(argv):
    opt = dict(zip(argv[1::2], argv[2::2]))
    port, rounds = int(opt.get('--port', 8806)), int(opt.get('--rounds', 3))
    files = []
    for ln in open(argv[0]):
        f = ln.split()[0] if ln.strip() else ''
        if not f: continue
        if not f.startswith('lessons/'): f = f'lessons/papers/{f}.json'
        files.append(f)
    ovr = json.load(open(OVR)) if os.path.isfile(OVR) else {}
    res = probe(files, port)
    over = [f for f in files if res[f][0] > 1]
    print(f'round 0: {len(files)} papers checked, {len(over)} over one page', flush=True)
    for rnd in range(1, rounds + 1):
        if not over: break
        raised = []
        for f in over:
            k = key(f)
            if ovr.get(k, 0) >= MAXX: continue
            ovr[k] = round(min(MAXX, ovr.get(k, 0) + max(res[f][1], 0) + MARGIN), 1); raised.append(f)
        if not raised: break
        json.dump(dict(sorted(ovr.items())), open(OVR, 'w'), indent=0)
        from . import scheduler as S
        S._OVR.clear(); S._OVR.update(ovr)
        slugs = sorted({f.split('/')[-2] for f in raised})
        for s in slugs: R.build(s, R.OUT)
        land(slugs)
        res.update(probe(raised, port))
        over = [f for f in files if res[f][0] > 1]
        print(f'round {rnd}: {len(raised)} papers re-built, {len(over)} over one page', flush=True)
    open(argv[0] + '.left', 'w').write(''.join(f'{f} {res[f][0]} {res[f][1]}\n' for f in over))
    for f in over: print('  still over:', f, res[f])
    return over


if __name__ == '__main__':
    main(sys.argv[1:])
