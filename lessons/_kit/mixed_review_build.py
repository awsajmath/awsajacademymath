#!/usr/bin/env python3
"""Builds mixed review days from start to finish (how to write them: lessons/_kit/MIXED_REVIEW.md).

  python3 lessons/_kit/mixed_review_build.py G2 1 2 3          # the pages, sheets, Steps, Class echo and teacher notes
  python3 lessons/_kit/mixed_review_build.py --marks           # Show answer marks of ALL review days (about 40 s), then publish.py --write

Only the defs of the days asked for are loaded, so a day takes about 10 seconds. It does not touch lessons/index.json:
review_days.py lists the days there."""
import os, subprocess, sys

KIT = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(KIT))


def pages(g, days):
    want = {f'{g.lower()}_mixed_review_{n}.py' for n in days}; real = os.listdir
    sys.path.insert(0, KIT); os.chdir(KIT)
    # lessons.py loads every file in defs/: show it only these days (and the helpers)
    os.listdir = lambda p='.': [f for f in real(p) if f.startswith('_') or f in want] if str(p).endswith('defs') else real(p)
    import lessons as M
    os.listdir = real
    import render_site as RS, fix_box_words as BW, fix_box_sums as BS, add_keys
    LS = [L for L in M.LESSONS if L.get('review')]
    assert len(LS) == len(want), f'{len(LS)} of {len(want)} days loaded: a def file has an error (see "skipped" above)'
    for L in LS:
        RS.render(L); s = RS.slug(L)
        BS.reprint([f for f in BW.main(only=(s,)) if not f.endswith('index.html')]); add_keys.main([s])
    ids = [L['id'] for L in LS]
    subprocess.run([sys.executable, 'mixed_review_parts.py', *ids], check=True)
    G3 = os.path.join(ROOT, 'lessons', 'guide3')
    subprocess.run([sys.executable, os.path.join(G3, 'check_guide3.py'), *[os.path.join(G3, RS.slug(L) + '.json') for L in LS]], check=True)


def marks():
    P = os.path.join(KIT, 'show_pics'); run = lambda *a, **k: subprocess.run(a, cwd=ROOT, **k)
    lst = os.path.join('/tmp', f'show_list_{os.getpid()}.json')
    run('node', os.path.join(P, 'build_show_pics.js'), '--list', lst, stdout=subprocess.DEVNULL, check=True)
    bad = run('node', os.path.join(P, 'review_marks.js'), lst).returncode
    run(sys.executable, os.path.join(KIT, 'steps_ask.py'))
    run('node', os.path.join(P, 'build_show_pics.js'), check=not bad); os.remove(lst)
    run('git', 'add', '-A'); run(sys.executable, os.path.join(KIT, 'publish.py'), '--write', stdout=subprocess.DEVNULL, check=True); run('git', 'add', '-A')
    print('marks: something to look at (above)' if bad else 'marks: all right'); return bad


if __name__ == '__main__':
    if '--marks' in sys.argv: sys.exit(marks())
    pages(sys.argv[1], sys.argv[2:])
