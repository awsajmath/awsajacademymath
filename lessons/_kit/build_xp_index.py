#!/usr/bin/env python3
"""home/xp_index.json: the lessons that have Extra Practice (lessons/<slug>/extra.html or extra.pdf), made from the
lesson folders, never by hand (S03 A, Tim 23 Dec: 18 lessons said "Extra Practice · coming" because the hand-made list
was not updated when PR 139 added them).

  python3 lessons/_kit/build_xp_index.py           writes home/xp_index.json (only when it changed)
  python3 lessons/_kit/build_xp_index.py --check   exit 1 while home/xp_index.json is out of date

lessons/_kit/publish.py --write runs it and publish.py --check fails while the list is stale.
Readers: index.html (MaXpBtn) and lessons/intervention/pathway.js (the strand pages' lesson rows). Both open the lesson at
its first Extra Practice slide (lessons/<slug>/#extra, lessons/player/nav.js) and, for a lesson missing from this list,
check the lesson folder themselves before they show "coming"."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = 'home/xp_index.json'
ABOUT = ('Lessons that have Extra Practice (lessons/<slug>/extra.html or extra.pdf). Made by lessons/_kit/build_xp_index.py '
         '(publish.py --write runs it): do not edit by hand.')


def lessons_with_xp():
    d = os.path.join(ROOT, 'lessons')
    return sorted(s for s in os.listdir(d)
                  if os.path.isfile(os.path.join(d, s, 'index.html'))
                  and any(os.path.isfile(os.path.join(d, s, f)) for f in ('extra.html', 'extra.pdf')))


def text():
    return json.dumps({'about': ABOUT, 'xp': lessons_with_xp()}, ensure_ascii=False, separators=(',', ':')) + '\n'


def current():
    try:
        return open(os.path.join(ROOT, OUT), encoding='utf-8').read()
    except OSError:
        return ''


def fresh():
    """True when home/xp_index.json lists exactly the lessons that have Extra Practice."""
    return current() == text()


def write():
    """Writes home/xp_index.json when it changed; returns True if it wrote."""
    t = text()
    if current() == t:
        return False
    open(os.path.join(ROOT, OUT), 'w', encoding='utf-8').write(t)
    return True


if __name__ == '__main__':
    if '--check' in sys.argv[1:]:
        ok = fresh()
        print(f"{OUT}: {'up to date' if ok else 'OUT OF DATE: run python3 lessons/_kit/build_xp_index.py (or publish.py --write) and commit'}")
        sys.exit(0 if ok else 1)
    n = len(lessons_with_xp())
    print(f'wrote {OUT} ({n} lessons with Extra Practice)' if write() else f'{OUT} already up to date ({n} lessons)')
