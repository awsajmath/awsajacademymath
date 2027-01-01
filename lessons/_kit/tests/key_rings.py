"""Which words to circle ("True False", "+ / −", "Round up  Drop it") are right, for the answer key on the board.
The key pages (lessons/tests/*/*-key.html) ring them, but those pages are not published (size), so the rings are kept in one small file,
lessons/paper/rings.json, that the player reads in key view: {"folder/form": {"question number": ["True|False", [0]]}}.
A question is left out when its key does not ring a word and it is not in HAND: the player then reads the word from the answer.

  python3 lessons/_kit/tests/key_rings.py          write the file (run after any key change)
  python3 lessons/_kit/tests/key_rings.py --check  exit 1 when the file is out of date
"""
import json, os, re, sys
from bs4 import BeautifulSoup
from concurrent.futures import ProcessPoolExecutor
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
T, OUT = os.path.join(ROOT, 'lessons/tests'), os.path.join(ROOT, 'lessons/paper/rings.json')

# keys that say the answer in words only: words of the key's question -> the words to ring, by place (worked by hand, 26 Dec)
HAND = [
    (r'18 marbles\. \w+ has 9 more .*Step 1 \+ / − Step 2 \+ / −', [0, 2]),
    (r'46 books are on a shelf\. 18 are taken\. Then 25 are put back.*Step 1 \+ / − Step 2 \+ / −', [1, 2]),
    (r'34 beads\. \w+ has 15 more .*Step 1 \+ / − Step 2 \+ / −', [0, 2]),
    (r'Circle the word for each pair of lines.*A: parallel\. B: perpendicular', [0, 3]),
    (r'17 children\. A tent sleeps 3.*Round up: 6 tents', [0]),
    (r'22 eggs\. A box holds 6.*Drop it: 3 full boxes', [1]),
    (r'4 children share 25 pencils.*The remainder is the answer', [2]),
    (r'A boat takes 8\. 60 people ride.*Answer: 8 trips', [0]),
    (r'Who made the greater number\?.*Noor made the greater number', [1]),
    (r'Did the denominator change\?.*No, the denominator stays', [1]),
    (r'Circle equal or not equal\..*Answer: A equal\b.*B not equal', [0, 3]),
    (r'Same or different\?.*= 6 .*= 6 same different', [0]),
    (r'1 ten and 3 ones is greater than less than 14', [1]),
    (r'31 is less than .* 34\. 16 is less than .* 6\. 70 is less than .* 17\.', [0, 4, 7]),
]

def picks(cell):
    return [e for e in cell.find_all('span') if 'pick' in (e.get('class') or []) or re.search(r'border:(1px solid|2\.5px solid #c62828)', e.get('style') or '')]

def read(f):
    h = open(os.path.join(T, f), encoding='utf-8').read()
    if 'class="pick' not in h and 'border:1px solid' not in h: return f, {}
    out = {}
    for i, c in enumerate(BeautifulSoup(h, 'html.parser').select('.cell[data-q]')):
        P = picks(c)
        if not P: continue
        on = [k for k, e in enumerate(P) if 'kc' in (e.get('class') or []) or 'c62828' in (e.get('style') or '').lower()]
        if not on:
            t = re.sub(r'\s+', ' ', c.get_text(' ', strip=True))
            on = next((v for r, v in HAND if re.search(r, t)), [])
        if on: out[str(i + 1)] = ['|'.join(e.get_text().strip() for e in P), on]
    return f, out

def main():
    files = sorted(f'{d}/{f}' for d in os.listdir(T) if os.path.isdir(os.path.join(T, d)) for f in os.listdir(os.path.join(T, d)) if f.endswith('-key.html'))
    with ProcessPoolExecutor() as ex:
        rings = {f[:-9]: o for f, o in ex.map(read, files, chunksize=20) if o}
    new = json.dumps(rings, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"') + '\n'
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    n = sum(map(len, rings.values()))
    if '--check' in sys.argv:
        print(f'key rings: {n} questions,', 'up to date' if new == old else 'OUT OF DATE (run key_rings.py)'); return new != old
    open(OUT, 'w', encoding='utf-8').write(new); print(f'key rings: {n} questions on {len(rings)} papers, {len(new) // 1024} KB')

if __name__ == '__main__': sys.exit(main())
