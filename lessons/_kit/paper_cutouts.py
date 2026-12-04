"""Paper cut-outs for the Google Forms (Tim, 29 Nov): every Form question shows the actual paper problem.
Runs paper_cutouts.js (Playwright cuts each question out of the student paper page, never the key), then sets
it["image"] to the cut-out in each items.json. The drawn-only pictures (tests/*/img) stay in git but are not deployed.
Usage: python3 lessons/_kit/paper_cutouts.py 8977 [test folder ...]   (a local server must serve the repo on that port)"""
import json, os, subprocess, sys, tempfile

K = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(K, '..', 'tests')


def walk(o, f):
    if isinstance(o, dict):
        if 'id' in o and 'prompt' in o: f(o)
        for v in o.values(): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)


def shrink(cut):
    """2x screenshots kept sharp but light: at most 1100 px wide, 256-colour PNG (the paper has few colours)."""
    from PIL import Image
    for t, ids in cut.items():
        for u in ids.values():
            f = os.path.join(T, u.split('/lessons/tests/', 1)[1])
            im = Image.open(f).convert('RGB')
            if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
            im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)


def main(a):
    port, only = (a[0] if a else '8977'), a[1:]
    m = os.path.join(tempfile.mkdtemp(), 'cut.json')
    r = subprocess.run(['node', os.path.join(K, 'paper_cutouts.js'), port, *only], env={**os.environ, 'CUT_MAP': m})
    cut = json.load(open(m)) if os.path.exists(m) else {}
    shrink(cut)
    n = 0
    for t, ids in cut.items():
        p = os.path.join(T, t, 'items.json'); d = json.load(open(p, encoding='utf-8'))
        def put(it):
            nonlocal n
            if it['id'] not in ids: return
            it['image'] = ids[it['id']]; n += 1
        walk(d, put)
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'paper cut-outs on {n} items in {len(cut)} tests')
    return r.returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
