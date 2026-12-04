"""Paper pilot (Tim, 4 Dec): one lesson per grade, rendered with the new paper look into lessons/_pp/<slug>/ for Tim
to review before any rollout. The published lessons (lessons/<slug>/) are NOT touched.

    python3 lessons/_kit/paper_pilot.py [-j N] [slug ...]

What the pilot shows (handoff/DESIGN_RULES.md):
  - every number answer in ONE joined box with dashed dividers, one digit space per digit, at the grade size
    (PK4 and K 2.0 cm, G1 and G2 1.5 cm, G3 to G5 1.2 cm), on the sheet, Extra Practice and the slides (section 1);
  - lettered choices A, B, C (option 5) with work room above them; Check problems numbered on from the warm-up (2);
  - hops in the x and / by 10, 100, 1,000 charts (variant 1b, G5 pilot) (4).
Each folder gets index.html (slides in the player), sheet.html / .pdf and extra.html / .pdf when there is Extra Practice.
"""
import os, sys, io, contextlib, multiprocessing as mp

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
PP = os.path.abspath(os.path.join(B, '..', '_pp'))
PILOT = ['pk-compare-size', 'k-fact-families-the-eight-facts', 'g1-compare-numbers', 'g2-find-1-10-or-100-more-or-less',
         'g3-round-to-the-nearest-1000', 'g4-round-to-check-answers', 'g5-multiply-by-10-100-and-1000']


def one(sl):
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import render_site as RS
        from lessons import LESSONS
    RS.SITE = PP                                         # write into lessons/_pp/<slug>/, never the live folder
    L = next(L for L in LESSONS if RS.slug(L) == sl)
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        RS.render(L)
    ip = os.path.join(PP, sl, 'index.html')
    t = open(ip, encoding='utf-8').read().replace('"../player/', '"../../player/')   # one folder deeper than a lesson
    open(ip, 'w', encoding='utf-8').write(t)
    return sl, log.getvalue().strip()


if __name__ == '__main__':
    a = sys.argv[1:]; j = 1
    if '-j' in a: k = a.index('-j'); j = int(a[k + 1]); del a[k:k + 2]
    want = a or PILOT
    os.makedirs(PP, exist_ok=True)
    it = mp.Pool(j).imap_unordered(one, want) if j > 1 else map(one, want)
    for sl, log in it: print(sl, '|', log.replace('\n', ' | '), flush=True)
