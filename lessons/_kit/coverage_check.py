"""CCSS coverage check for the off-grade move (Tim, 27 Nov: "as long as it does not add to our CCSS gaps").

    cd lessons/_kit && python3 coverage_check.py [BASE_REV]      (default BASE_REV: 48b50235, drafts-w09 before the move)

For each grade K-G5: the on-grade CCSS codes (code grade = lesson grade, from the defs' ccss fields) of the lessons that
are NOT enrichment and ARE on that grade's calendar (window.PACING in index.html, any track, the grade's own steps; a
step copied in from another grade does not count). The set now must be a superset of the set at BASE_REV. Exit 1 when a
code is lost. Codes are compared at cluster-standard level (1.MD.A.2; 3.NF.A.3b and 3.NF.A.3.B count as 3.NF.A.3).
"""
import base64, gzip, json, os, re, subprocess, sys, tarfile, tempfile, io

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}
GRADES = ('K', 'G1', 'G2', 'G3', 'G4', 'G5')


def norm(t):
    t = re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
    t = re.sub(r'([a-z])iz(e|es|ed|ing)\b', r'\1is\2', t)
    return re.sub(r'\b(centi|milli|kilo|)meters?\b', lambda m: m.group(1) + 'metre' + ('s' if m.group(0).endswith('s') else ''), t)


def std(c):
    m = re.match(r'((?:K|\d)\.[A-Z]{1,3}\.[A-D]\.\d+)', c.strip())
    return m.group(1) if m else None


def compute(kit, index):
    """{grade: {code: [lesson titles]}} for the kit dir and site file given."""
    sys.path.insert(0, kit)
    os.chdir(kit)
    import lessons
    s = open(index, encoding='utf-8').read()
    m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
    P = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))['PACING']
    cal = {}
    for g, G in P['grades'].items():
        gg = GID.get(g, g)
        for w in G['weeks']:
            for tr in ('standard', 'priority', 'essential'):   # Essential pacing (old key 'intervention' still read)
                for st in (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)) or {}).get('st', []):
                    if st.get('f') in ('exam', 'map', 'test') or (st.get('g') and st.get('g') != gg): continue
                    cal.setdefault(gg, set()).add(norm(st.get('n')))
    out = {g: {} for g in GRADES}
    for L in lessons.LESSONS:
        g = GID.get(L['grade'], L['grade'])
        if g not in out or L.get('enrichment') or norm(L['title']) not in cal.get(g, set()): continue
        for c in (L.get('ccss') or '').split(','):
            c = std(c)
            if c and ('K' if c[0] == 'K' else 'G' + c[0]) == g: out[g].setdefault(c, []).append(L['title'])
    return out


def at_rev(rev):
    """compute() on a checkout of lessons/_kit + index.html at rev (git archive into a temp dir, run in a subprocess)."""
    tmp = tempfile.mkdtemp(prefix='cov_')
    data = subprocess.run(['git', '-C', ROOT, 'archive', rev, 'lessons/_kit', 'index.html'], check=True, capture_output=True).stdout
    tf = tarfile.open(fileobj=io.BytesIO(data))
    try: tf.extractall(tmp, filter="data")
    except TypeError: tf.extractall(tmp)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), '--json', os.path.join(tmp, 'lessons', '_kit'),
                        os.path.join(tmp, 'index.html')], check=True, capture_output=True, text=True)
    return json.loads(r.stdout.strip().splitlines()[-1])


def main():
    if sys.argv[1:2] == ['--json']:
        print(json.dumps(compute(sys.argv[2], sys.argv[3])))
        return 0
    rev = sys.argv[1] if len(sys.argv) > 1 else '48b50235'
    base = at_rev(rev)
    now = compute(HERE, os.path.join(ROOT, 'index.html'))
    lost_all = 0
    print(f'CCSS coverage (on-grade codes taught by non-enrichment calendar lessons), base {rev} -> working tree')
    for g in GRADES:
        b, n = set(base.get(g, {})), set(now.get(g, {}))
        lost = sorted(b - n); gained = sorted(n - b)
        lost_all += len(lost)
        print(f'{g}: base {len(b)} codes, now {len(n)}; lost {len(lost)}' + (f' {lost}' if lost else '')
              + (f'; gained {gained}' if gained else ''))
        for c in lost: print(f'    {c} was taught by: ' + '; '.join(base[g][c]))
    print('TOTAL LOST:', lost_all)
    return 1 if lost_all else 0


if __name__ == '__main__':
    sys.exit(main())
