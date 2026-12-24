"""Each slide's drawings get their own clip and pattern names (audit of all lessons, 23 Dec).
A drawing used on two slides had the same id twice; the browser took the one on the hidden slide, so the clip was lost
(the red sand stuck out of the timer in pk-talk-about-time You Do 1). From the second slide on, the id gets "-s<slide>".

    python3 lessons/_kit/unique_ids.py            write every lesson (safe to run again)
    python3 lessons/_kit/unique_ids.py --check    exit 1 when a slide uses an id that an earlier slide owns
"""
import glob, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DEF = re.compile(r'<(?:clipPath|linearGradient|radialGradient|pattern|marker|mask|filter|symbol)\b[^>]*? id="([^"]+)"')


def fix(t):
    seen, n, k = set(), 0, -1

    def one(m):
        nonlocal n, k
        k += 1; s = m[0]; ids = set(DEF.findall(s))
        for i in ids & seen:
            n += 1; new = f'{i}-s{k}'
            s = s.replace(f' id="{i}"', f' id="{new}"').replace(f'url(#{i})', f'url(#{new})').replace(f'href="#{i}"', f'href="#{new}"')
        seen.update(ids)
        return s
    return re.sub(r'<section.*?</section>', one, t, flags=re.S), n


def main():
    left = 0
    for f in sorted(glob.glob('lessons/*/index.html')):
        t = open(f, encoding='utf-8').read()
        u, n = fix(t)
        if not n: continue
        left += 1; print(f.split('/')[1], n)
        if '--check' not in sys.argv: open(f, 'w', encoding='utf-8').write(u)
    print(left, 'lessons')
    if '--check' in sys.argv: sys.exit(1 if left else 0)


if __name__ == '__main__': main()
