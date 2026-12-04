"""Drawing audit (Tim, 4 Dec: "audit the drawings"). For one bank (strand): 30 random papers (lesson x warm-up or
homework x Core or Support, seeded so a re-run picks the same ones), rendered and shot to PNG, plus a contact sheet.

python3 -m warmup.audit <bank> [--n 30] [--out handoff/warmups-all/audit] [--seed 1] [--grade G2]
Writes <out>/<bank>/NN-<slug>-<paper>-<level>.png (the student page; key pages are not needed to judge pictures),
<out>/<bank>/contact.png (a 6-wide sheet of thumbnails) and <out>/<bank>/list.md (one row per paper, a Problems column
to fill in by eye: the right object, the count or shape matches the numbers, nothing cut off or overlapping, it fills
its box). The papers are rendered to warmup/_cache/audit/ (not committed).
"""
import os
import random
import subprocess
import sys

from . import catalog as C
from . import render as R

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv):
    bank = argv[0]
    opt = dict(zip(argv[1::2], argv[2::2]))
    n, seed = int(opt.get('--n', 30)), opt.get('--seed', '1')
    out = os.path.abspath(opt.get('--out', os.path.join(C.ROOT, 'handoff', 'warmups-all', 'audit')))
    grade = opt.get('--grade')
    rng = random.Random(f'{bank}|{seed}|{grade}')
    slugs = sorted(C.slugs(grade, bank))
    picks = [(rng.choice(slugs), rng.choice(['warmup', 'homework']), rng.choice(['Core', 'Support'])) for _ in range(n)]
    work = os.path.join(HERE, '_cache', 'audit')
    for s in sorted({p[0] for p in picks}): R.build(s, work)
    od = os.path.join(out, bank); os.makedirs(od, exist_ok=True)
    for f in os.listdir(od):
        if f.endswith('.png'): os.remove(os.path.join(od, f))
    specs, rows = [], []
    for i, (s, paper, lv) in enumerate(picks, 1):
        name = f'{i:02d}-{s}-{paper}-{lv.lower()}'
        specs.append(f'{os.path.join(work, "papers", s, paper + ".html")}:{1 if lv == "Core" else 2}:{name}')
        rows.append(f'| {i} | {C.row(s)["grade"]} | {s} | {paper} | {lv} | |')
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    subprocess.run(['node', os.path.join(HERE, 'shots.js'), od, *specs], check=True, env=env, stdout=subprocess.DEVNULL)
    pngs = sorted(f for f in os.listdir(od) if f.endswith('.png') and f != 'contact.png')
    # file names carry -p1/-p2 from shots.js
    subprocess.run(['montage', *[os.path.join(od, f) for f in pngs], '-tile', '6x', '-geometry', '260x368+6+6', '-label', '%f',
                    '-pointsize', '9', os.path.join(od, 'contact.png')], check=True)
    open(os.path.join(od, 'list.md'), 'w', encoding='utf-8').write(
        f'# Drawing audit: {C.BANK_NAME.get(bank, bank)}\n\n{n} random papers (seed {seed}). Contact sheet: contact.png.\n\n'
        '| # | Grade | Lesson | Paper | Level | Problems (by eye) |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n')
    print(od, len(pngs), 'pages')


if __name__ == '__main__':
    main(sys.argv[1:])
