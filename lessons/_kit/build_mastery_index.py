#!/usr/bin/env python3
"""home/mastery_index.json: the lessons that have Mastery Practice (lessons/<slug>/mastery.js), made from the lesson folders,
never by hand (Tim, 23 Dec: Mastery Practice is a button in every lesson row, "coming" until a lesson has it).

  python3 lessons/_kit/build_mastery_index.py           writes home/mastery_index.json (only when it changed)
  python3 lessons/_kit/build_mastery_index.py --check   exit 1 while it is out of date

lessons/_kit/publish.py --write runs it and publish.py --check fails while the list is stale.
Readers: index.html (MaMsBtn) and lessons/intervention/pathway.js."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = 'home/mastery_index.json'


def text():
    d = os.path.join(ROOT, 'lessons')
    L = sorted(s for s in os.listdir(d) if os.path.isfile(os.path.join(d, s, 'index.html')) and os.path.isfile(os.path.join(d, s, 'mastery.js')))
    return json.dumps({'about': 'Lessons that have Mastery Practice. Made by lessons/_kit/build_mastery_index.py: do not edit by hand.', 'mastery': L},
                      ensure_ascii=False, separators=(',', ':')) + '\n'


def current():
    try:
        return open(os.path.join(ROOT, OUT), encoding='utf-8').read()
    except OSError:
        return ''


def fresh():
    return current() == text()


def write():
    t = text()
    if current() == t:
        return False
    open(os.path.join(ROOT, OUT), 'w', encoding='utf-8').write(t)
    return True


if __name__ == '__main__':
    if '--check' in sys.argv[1:]:
        ok = fresh()
        print(f"{OUT}: {'up to date' if ok else 'OUT OF DATE: run python3 lessons/_kit/build_mastery_index.py and commit'}")
        sys.exit(0 if ok else 1)
    print(f'wrote {OUT}' if write() else f'{OUT} already up to date')
