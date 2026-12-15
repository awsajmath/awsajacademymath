"""Key plan scan (6 Dec): does each assessment key keep its student page's plan? A key that does not can run into the
bottom margin (margin_scan.py lays the pages out; this scan only reads the saved HTML, so it runs in seconds).

For every lessons/tests/**/*-key.html with a student page beside it, counts:
  - head:   the key's page body starts lower than the student page's (its title wrapped: " · ANSWER KEY" on the title;
            assessment_space.fix_head now puts an "Answer key" pill on the subtitle line instead);
  - blocks: a growing block (data-bi) with a different height from the student page's (assessment_space.match_student);
  - old title: " · ANSWER KEY" still on the title line (not yet run through assessment_space.py after 6 Dec).

    python3 lessons/_kit/handoff/team/tests/key_plan_scan.py [--list]
Fix a key: python3 lessons/_kit/assessment_space.py --pdf <key.html>... (then margin_scan.py on it).
"""
import glob, os, re, sys

TESTS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'tests'))
PBODY = re.compile(r'<div class="pbody fill" style="height:([0-9.]+)px;top:([0-9.]+)px">')
GROW = re.compile(r'<div style="height:([0-9.]+)px" data-bi="(\d+)" class="blk[^"]*\bgrow\b')


def main(lst):
    n, head, blocks, old = 0, [], [], []
    for k in sorted(glob.glob(os.path.join(TESTS, '**', '*-key.html'), recursive=True)):
        s = k[:-len('-key.html')] + '.html'
        if not os.path.exists(s): continue
        kh, sh = open(k, encoding='utf-8').read(), open(s, encoding='utf-8').read()
        a, b = PBODY.search(sh), PBODY.search(kh)
        if not a or not b: continue
        n += 1
        r = os.path.relpath(k, TESTS)
        if ' · ANSWER KEY' in kh: old.append(r)
        if float(b.group(2)) - float(a.group(2)) > 0.5: head.append(r); continue
        want = {bi: float(hh) for hh, bi in GROW.findall(sh)}
        if any(bi in want and abs(want[bi] - float(hh)) > 0.05 for hh, bi in GROW.findall(kh)): blocks.append(r)
    print(f'{n} keys: {len(head)} with a taller header than the student page, {len(blocks)} with block heights off the '
          f'student plan, {len(old)} with " · ANSWER KEY" still on the title')
    if lst:
        for x in head: print('head  ', x)
        for x in blocks: print('blocks', x)
    return 1 if head or blocks else 0


if __name__ == '__main__':
    sys.exit(main('--list' in sys.argv))
