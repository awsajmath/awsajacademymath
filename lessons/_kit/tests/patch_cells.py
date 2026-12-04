"""Hand fixes to one question card of an assessment paper (student and key copies), for audit fixes the generator
does not make. Each fix: (folder, form stem, question number, old text, new text). The old text must occur exactly
once inside that card, on both pages. The PDFs are then re-printed (rebuild_pdf.py) and cut-outs re-made.
Usage: python3 lessons/_kit/tests/patch_cells.py fixes.json   ([[folder, stem, num, old, new], ...])"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_choice_agree as C

T = C.T


def patch(folder, stem, num, old, new, pages=('', '-key')):
    done = []
    for suf in pages:
        p = os.path.join(T, folder, f'{stem}{suf}.html')
        h = open(p, encoding='utf-8').read()
        starts = [m.start() for m in re.finditer(r'<div [^>]*class="cell\b', h)] + [len(h)]
        for a, b in zip(starts, starts[1:]):
            m = re.search(r'<span class="num">\s*(\d+)\s*</span>', h[a:b])
            if m and m.group(1) == str(num):
                cell = h[a:b]
                assert cell.count(old) == 1, (p, num, old, cell.count(old))
                h = h[:a] + cell.replace(old, new) + h[b:]
                open(p, 'w', encoding='utf-8').write(h); done.append(p)
                break
        else:
            raise SystemExit(f'question {num} not found in {p}')
    return done


if __name__ == '__main__':
    out = set()
    for f in json.load(open(sys.argv[1], encoding='utf-8')): out.update(patch(*f))
    print('\n'.join(sorted(out)))
