"""Choices printed in 2 or 3 columns: fixed column widths on the older pages too, so a letter never prints on top of the choice beside it.

    python3 lessons/_kit/choice_columns.py [--check]
The PDF printer leaves the gap between a letter and its choice out of the column width. Reprint the pages it lists
(reprint_text.py), then publish.py --write.
"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'lessons', '_kit'))
from render_sheet2 import _em, _text  # noqa: E402  the same widths as the sheet builder (S15)
PAT = re.compile(r'(class="lch bot cols([23])" style="grid-template-rows:repeat\(\d+, auto\))(?!;grid-template-columns)([^"]*">)(.*?)(</div>)', re.S)


def fix(m):
    items = re.findall(r'<span class="v">(.*?)</span>(?=<span class="lc">|$|</span>)', m[4], re.S)
    w = (max(_em(_text(x)) for x in items) + 2.1 * .575 + .55) * 1.05
    return f'{m[1]};grid-template-columns:repeat({m[2]}, {w:.2f}em){m[3]}{m[4]}{m[5]}'


def main():
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', '*.html'))):
        if os.path.basename(f) not in ('sheet.html', 'extra.html'):
            continue
        with open(f, encoding='utf-8', newline='') as fh:
            t = fh.read()
        u = PAT.sub(fix, t)
        if u != t:
            n += 1
            print(os.path.relpath(f, ROOT))
            if '--check' not in sys.argv:
                with open(f, 'w', encoding='utf-8', newline='') as fh:
                    fh.write(u)
    print(n, 'pages')


if __name__ == '__main__':
    main()
