"""Grade 3 money lessons: the title says riyals and dirhams, like Grades 1 and 2 (final audit, 23 Dec).

The lessons teach riyals and dirhams, but 5 titles still said pounds, pence or dollars. Changes the title everywhere it is
shown (slides, sheets, recaps, calendars, quiz keys, papers); the lesson's own file names (Drive links) and slugs stay.
    python3 lessons/_kit/money_titles_g3.py [--check]        then reprint the sheets, papers and keys it lists
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AMP = r'(?:&|&amp;|\\u0026)'
SUBS = [(re.compile(rf'((?:Calculate|Estimate|Solve problems) with money) \(US: dollars {AMP} cents\)'), r'\1 (riyals and dirhams)'),
        (re.compile(rf'(?<!\d )Pounds, tens, ones and pence(?: \(US: dollars {AMP} cents\))?'), 'Riyals, tens, ones and dirhams'),
        (re.compile(r'(?<!Step \d )(?<!\d )Convert between pounds and pence'), 'Convert between riyals and dirhams')]
SKIP = re.compile(r'(^|/)(\.git|bundles|node_modules|handoff|old)(/|$)')


def main(write=True):
    out = []
    for r, ds, fs in os.walk(ROOT):
        ds[:] = [d for d in ds if not SKIP.search(d)]
        for f in fs:
            if not f.endswith(('.html', '.json', '.js', '.py')) or f == os.path.basename(__file__): continue
            p = os.path.join(r, f); t = n = open(p, encoding='utf-8', errors='surrogateescape', newline='').read()
            for a, b in SUBS: n = a.sub(b, n)
            if n != t:
                out.append(os.path.relpath(p, ROOT)); print(out[-1])
                if write: open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='').write(n)
    return out


if __name__ == '__main__':
    o = main('--check' not in sys.argv); print(len(o), 'files', file=sys.stderr); sys.exit(1 if o and '--check' in sys.argv else 0)
