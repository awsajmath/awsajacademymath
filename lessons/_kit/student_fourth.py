"""Student pages: "quarter" becomes "fourth" (Tim, 11 Dec, D0-2), the same rule as the teacher notes
(teacher_wording.py): "fourth (quarter)" on first use in each page, then "fourth"; quarter stays for time, turns,
money and measures (quarter past, quarter turn, quarter inch, quarters as coins) and in lessons about those.
Pages: the slides of lessons/<slug>/index.html (before window.LESSON) and the papers (sheet, cards, extra, group,
master_*.html). Text between tags only; scripts and styles untouched.
    python3 lessons/_kit/student_fourth.py            report
    python3 lessons/_kit/student_fourth.py --write    change the pages; log in handoff/teacher-wording/student_fourth_11dec.txt
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teacher_wording import QUARTER, Q_KEEP_AFTER, Q_MONEY, case_like

TOPIC = re.compile(r'money|coin|dollar|turn|angle|degree|clock|time|past|hour|minute|compass|direction|position')
FRAC = re.compile(r'(?i)\bquarters?\s+(of\s+\d|×|shaded)')
NEAR = re.compile(r'(?i)\bquarter\W+(past|to)\b')


def fix_text(s, slug, st, log):
    if not QUARTER.search(s): return s
    # a fraction warm-up inside a time, turn or position lesson ("3 quarters of 20", "1 quarter shaded") still changes
    frac = FRAC.search(s)
    money = Q_MONEY.search(s) or (TOPIC.search(slug) and not frac)

    def q(m):
        if money or Q_KEEP_AFTER.match(s[m.end():]) or NEAR.match(s[m.start():m.start() + 20]):
            log.append(('left', slug, s)); return m.group(0)
        w = case_like(m.group(0), 'fourths' if m.group(0).lower().endswith('s') else 'fourth')
        if not st.get('q'): st['q'] = 1; w += ' (quarters)' if w.lower().endswith('s') else ' (quarter)'
        return w
    s2 = QUARTER.sub(q, s)
    if s2 != s: log.append(('changed', slug, s.strip() + '  ->  ' + s2.strip()))
    return s2


def fix_html(h, slug, log):
    st, out = {}, []
    for p in re.split(r'(?s)(<(?:script|style)\b.*?</(?:script|style)>|<[^>]+>)', h):
        out.append(p if p.startswith('<') else fix_text(p, slug, st, log))
    return ''.join(out)


def main(write):
    log, files = [], 0
    for f in sorted(glob.glob('lessons/*/*.html')):
        slug, base = f.split('/')[1], os.path.basename(f)
        if slug.startswith('_') or slug == 'tests' or not re.match(r'(index|sheet|cards|extra|group|master_.*)\.html$', base): continue
        t = open(f, encoding='utf-8').read()
        i = t.find('window.LESSON') if base == 'index.html' else -1
        i = (t.rfind('<script', 0, i) if i > 0 else len(t)) if base == 'index.html' else len(t)
        b = t.find('<body'); b = b if 0 <= b < i else 0             # the <title> stays (the tab and the lesson lists)
        n = t[:b] + fix_html(t[b:i], slug, log) + t[i:]
        if n != t:
            files += 1
            if write: open(f, 'w', encoding='utf-8').write(n)
    ch = [x for x in log if x[0] == 'changed']; lf = [x for x in log if x[0] == 'left']
    print(f'{len(ch)} lines changed, {len(lf)} left (time, turns, money, measures), {files} files')
    if write:
        with open('handoff/teacher-wording/student_fourth_11dec.txt', 'w', encoding='utf-8') as o:
            o.write('CHANGED\n' + ''.join(f'  {s}: {' '.join(t.split())}\n' for _, s, t in ch) + '\nLEFT\n' + ''.join(f'  {s}: {' '.join(t.split())[:140]}\n' for _, s, t in lf))


if __name__ == '__main__':
    main('--write' in sys.argv)
