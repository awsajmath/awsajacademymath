"""Short problems sit in the middle of their box on the PDFs (Tim, 11 Dec).

A problem box whose answer frames do not fill it (an exit ticket "Round 4,368." with three answer lines, a You Do
"757 [ ] 747") used to sit at the top with an empty band below. Now the room left under the question line is shared
equally above and below the problem. Boxes that grow on their own (a picture, a grid, a drawing box, working-out
room) are not touched, nor the warm-up and check rows.

WeasyPrint ignores the frames' margin: auto, so the box gets a spacer as its first flex item (::before, moved after
the question line with order) and the trailing .gapfill grows the same amount. Nothing else moves: the box keeps its
size, so page counts and the sheetMap do not change.

render_sheet2.build_html adds CSS to every new sheet and Extra Practice page. For pages already published:
    python3 lessons/_kit/center_short.py [--check] [lessons/<slug>/sheet.html ...]   (default: every sheet.html and
    extra.html) adds the CSS in place, then re-prints with reprint_text.py (no re-render, so the house words stay).
"""
import glob, os, re, sys

BOX = ('.row:not(.warmrow):not(.checkrow) > .cell:has(> .gapfill:last-child)'
       ':not(:has(> .vis, > .drawbox, > .pw, > .gwrap, > .gridpad, > .wline, > .cgrid, > .mgrid, > svg, > .qh + .gapfill))')
CSS = (f'\n/* center_short.py: short problems sit in the middle of their box */\n'
       f'{BOX} > .qh {{ order: -2; }}\n'
       f"{BOX}::before {{ content: ''; order: -1; flex: 1 1 0; min-height: 0; }}\n"
       f'{BOX} > .gapfill:last-child {{ flex: 1 1 0; }}\n')
TAG = '<style id="center-short">' + CSS + '</style>'


def apply(html):
    """html with the CSS in its head (once). Returns (new html, changed)."""
    if 'id="center-short"' in html: return html, False
    i = html.index('</head>')
    return html[:i] + TAG + html[i:], True


def main(argv):
    check = '--check' in argv
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    files = [a for a in argv if not a.startswith('--')] or sorted(
        glob.glob(os.path.join(root, 'lessons', '*', 'sheet.html')) + glob.glob(os.path.join(root, 'lessons', '*', 'extra.html')))
    todo = []
    for f in files:
        h = open(f, encoding='utf-8').read()
        if '</head>' not in h or 'class="cell' not in h: continue
        new, ch = apply(h)
        if ch: todo.append(f)
        if ch and not check: open(f, 'w', encoding='utf-8').write(new)
    print(len(todo), 'pages', 'need the CSS' if check else 'got the CSS')
    if check: return 1 if todo else 0
    return todo


if __name__ == '__main__':
    r = main(sys.argv[1:])
    sys.exit(r if isinstance(r, int) else 0)
