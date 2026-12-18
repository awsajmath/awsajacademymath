"""Put the site Feedback pill (lessons/player/sitefb.js) on teacher pages that have none (Tim, 18 Dec: every new page
has feedback). Idempotent: a page that already loads sitefb.js is left alone. Run it again after re-rendering tests:
    python3 lessons/_kit/add_sitefb.py
Pages: every assessment answer key (lessons/tests/**/*-key.html), the Weekly Quizzes and Domain Exams review pages,
and the paper player (Homework). Student print sheets stay without it (Tim's choice, 14 Dec). The pill hides when printed."""
import glob, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SFB = os.path.join(ROOT, 'lessons', 'player', 'sitefb.js')

def pages():
    out = glob.glob(os.path.join(ROOT, 'lessons', 'tests', '**', '*-key.html'), recursive=True)
    out += [os.path.join(ROOT, 'lessons', 'tests', f) for f in ('weekly-quizzes.html', 'domain-exams.html')]
    out.append(os.path.join(ROOT, 'lessons', 'paper', 'index.html'))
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
