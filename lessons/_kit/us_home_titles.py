"""Lesson names on the home page, the pacing calendar and the paper headings in US math words (Tim, 24 Dec: "Yes, change them all"):
"Partition numbers to 100" -> "Break apart numbers to 100", "Volume of a cuboid" -> "Volume of a rectangular prism".
The new name is the lesson page's own title, so both always say the same.

  python3 lessons/_kit/us_home_titles.py            write index.html and lessons/papers/*/*.json (safe to run again)
  python3 lessons/_kit/us_home_titles.py --check    exit 1 if a name still differs

What stays: every lookup key (CUSTOM_LESSONS, RESOURCES, WORKSHEETS, saved progress) keeps the old name. The lookups turn a new
name into the old one first (US_OLD in the CL_LOOKUP block), so a link, a file list or a saved mark never gets lost."""
import base64, glob, gzip, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import us_math_words as U
from us_titles import cl_norm

DATA = re.compile(r'(<script id="__data"[^>]*>)(.*?)(</script>)', re.S)
FIELDS = {'PACING': ('name', 'n'), 'CURRICULUM': ('title', 'block'), 'CCSSMAP': ('t',), 'ENRICH': ('t',)}
MORE = {'3D shapes (cube, cuboid, sphere, cone, cylinder)': '3D shapes (cube, rectangular prism, sphere, cone, cylinder)'}


def page_title(path):
    t = open(os.path.join(ROOT, path, 'index.html'), encoding='utf-8').read()
    m = re.search(r'window\.LESSON\s*=\s*\{.*?"title": ?"((?:[^"\\]|\\.)*)"', t, re.S)
    return json.loads('"' + m[1] + '"')


def names(s):
    """{old name: the lesson page's name} for the lessons whose old name has a British word"""
    L = json.JSONDecoder().raw_decode(s, s.index('{', s.index('const CUSTOM_LESSONS=')))[0]
    out = dict(MORE)
    for k, v in L.items():
        old = k.split('|', 1)[1]
        new = page_title(v['path'])
        if cl_norm(new) != old and U.ANY.search(old.replace('right angled', 'right-angled')): out[old] = new
        if cl_norm(v['title']) != cl_norm(new) and U.ANY.search(v['title']): out[v['title']] = new
    return out


def main():
    check = '--check' in sys.argv
    p = os.path.join(ROOT, 'index.html')
    s = s0 = open(p, encoding='utf-8', newline='').read()
    N = names(s)
    by_title = {k: v for k, v in N.items() if k != cl_norm(k) or k in MORE}          # shown names
    old_key = {}
    for k, v in N.items():
        if k == cl_norm(k): old_key[cl_norm(v)] = k                                   # new name -> the key it had
    n = [0]
    m = DATA.search(s)
    D = json.loads(gzip.decompress(base64.b64decode(m[2].strip())))

    def ren(o, ks):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str):
                    if k in ks and v in by_title: o[k] = by_title[v]; n[0] += 1
                else: ren(v, ks)
        elif isinstance(o, list):
            for v in o: ren(v, ks)
    for top, ks in FIELDS.items(): ren(D.get(top), ks)
    if n[0]:
        z = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode(), 9, mtime=0)).decode()
        s = s[:m.start(2)] + z + s[m.end(2):]
    i = s.index('{', s.index('const CUSTOM_LESSONS='))
    j = json.JSONDecoder().raw_decode(s, i)[1]
    block = s[i:j]
    for a, b in by_title.items():
        block, c = re.subn(r'("title": )' + re.escape(json.dumps(a, ensure_ascii=False)), lambda x: x[1] + json.dumps(b, ensure_ascii=False), block)
        n[0] += c
    s = s[:i] + block + s[j:]
    if 'const US_OLD=' in s:
        old_key = json.loads(re.search(r'const US_OLD=(\{.*?\});', s)[1]) | old_key
        s = re.sub(r'const US_OLD=\{.*?\};', lambda _: 'const US_OLD=' + json.dumps(old_key, ensure_ascii=False, separators=(',', ':')) + ';', s)
    else:
        js = ('const US_OLD=' + json.dumps(old_key, ensure_ascii=False, separators=(',', ':')) + ';'
              'const US_OLDSQ=Object.fromEntries(Object.entries(US_OLD).map(([a,b])=>[a.replace(/ /g,""),b.replace(/ /g,"")]));')
        for a, b in [('const clNorm=t=>{', js + 'const clNorm=t=>{'), ('.replace(/ +/g," ");return usSp(x);};', '.replace(/ +/g," ");const u=usSp(x);return US_OLD[u]||u;};'),
                     ('const resNorm=s=>usSp(qrOld(s||"").replace(/\\s*\\((?:US|UK)[^)]*\\)\\s*$/,"").toLowerCase()).replace(/[^a-z0-9]/g,"");',
                      'const resNorm=s=>{const x=usSp(qrOld(s||"").replace(/\\s*\\((?:US|UK)[^)]*\\)\\s*$/,"").toLowerCase()).replace(/[^a-z0-9]/g,"");return US_OLDSQ[x]||x;};'),
                     ('const trkSlug=x=>qrOld(x||"").toLowerCase().replace(/[^a-z0-9]+/g,"");', 'const trkSlug=x=>{const y=qrOld(x||"").toLowerCase().replace(/[^a-z0-9]+/g,"");return US_OLDSQ[y]||y;};')]:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
    f = [p] if s != s0 else []
    if f and not check: open(p, 'w', encoding='utf-8', newline='').write(s)
    for q in glob.glob(os.path.join(ROOT, 'lessons', 'papers', '*', '*.json')):
        t = open(q, encoding='utf-8').read()
        u = re.sub(r'("subtitle": ?")([^"·]+?)( · (?:Core|Support)")', lambda x: x[1] + by_title.get(x[2], x[2]) + x[3], t)
        if u != t:
            f.append(q)
            if not check: open(q, 'w', encoding='utf-8').write(u)
    print(n[0], 'names,', len(f), 'files', 'to change' if check else 'written')
    if check and f: sys.exit(1)


if __name__ == '__main__': main()
