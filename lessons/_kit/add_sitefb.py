"""Put the site Feedback pill (lessons/player/sitefb.js) on teacher pages that have none (Tim, 18 Dec: every new page
has feedback). Idempotent: a page that already loads sitefb.js is left alone. Run it again after re-rendering tests:
    python3 lessons/_kit/add_sitefb.py
Pages: the Weekly Quizzes and Domain Exams review pages,
the paper player (Homework), and (Tim, 26 Dec: "all new surfaces ... and new pdf pages") the pages in MORE. Student print sheets stay without it (Tim's choice, 14 Dec). The pill hides when printed."""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SFB = os.path.join(ROOT, 'lessons', 'player', 'sitefb.js')

MORE = ('number-fluency.html', 'guides.html', 'lessons/player/wordwall.html', 'lessons/intervention/catchup-paper.html',
        'lessons/materials/print.html', 'lessons/cards/nopencil_guide.html', 'lessons/tests/view.html',
        'lessons/tests/unit-tests.html', 'lessons/tests/rung-tests.html')

def pages():
    out = [os.path.join(ROOT, 'lessons', 'tests', f) for f in ('weekly-quizzes.html', 'domain-exams.html')]
    out.append(os.path.join(ROOT, 'lessons', 'paper', 'index.html'))
    out += [os.path.join(ROOT, *f.split('/')) for f in MORE]
    return [p for p in out if os.path.exists(p)]

def add(path):
    s = open(path, encoding='utf-8').read()
    if 'sitefb.js' in s: return False
    rel = os.path.relpath(SFB, os.path.dirname(path)).replace(os.sep, '/')
    tag = f'<script src="{rel}" defer></script>'
    i = s.rfind('</body>')
    s = s[:i] + tag + s[i:] if i >= 0 else s + tag
    open(path, 'w', encoding='utf-8').write(s)
    return True

if __name__ == '__main__':
    n = sum(add(p) for p in pages())
    print(f'{n} pages given the Feedback pill')
