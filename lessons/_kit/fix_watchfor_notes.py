"""One-off fix (Dec 2026 audit): the Teacher notes box (key N) showed the wrong text after "WATCH FOR:" on many slides.

render_html.guide_parts() used (?=<h4|$), so when "Watch for" was the last <h4> in a problem's Guide D note its section
ran on into the Concrete/visual card (<details class="gsupport">) and the notes took that card's list items instead.
guide_parts() now also stops at <details. The site is not re-rendered from source (later patch scripts edit the pages),
so this script patches lessons/<slug>/index.html in place: only a WATCH FOR line whose text is exactly what the old
regex gave for that slide's guide note is replaced with the right "Watch for" text, shortened as render_html._short().

Mapping: notes[k] goes with guideSlides[k] (same length). If that slide's note gives the wrong text with one or two words changed
by a later patch (ratio 0.9 or more), it is fixed too. If that slide's guide note does not give the wrong text, a
guideProblems entry is used only when every entry that gives the wrong text agrees on one right text. Anything else is
left alone and counted.

    python3 lessons/_kit/fix_watchfor_notes.py          # patch
    python3 lessons/_kit/fix_watchfor_notes.py --dry    # count only
"""
import difflib, glob, json, os, re, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_html as RH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # lessons/
SEC_OLD = r"<h4[^>]*>(.*?)</h4>\s*(.*?)(?=<h4|$)"
SEC_NEW = r"<h4[^>]*>(.*?)</h4>\s*(.*?)(?=<h4|<details|$)"


def watch(g, pat):
    """the "Watch for" text guide_parts() gives with the section regex pat ("" if none), shortened like notes_text()."""
    out = {}
    for m in re.finditer(pat, g or "", re.S):
        body = m.group(2)
        items = re.findall(r"<li>(.*?)</li>", body, re.S)
        txt = " ".join(f"{k + 1}. {RH.plain(x)}" for k, x in enumerate(items)) if items else RH.plain(body)
        out[RH.plain(m.group(1))] = re.sub(r"\s+", " ", txt).strip()
    w = out.get("Watch for", "")
    return RH._short(w) if w else ""


def page(t):
    """a notes line as the page holds it: render_html.slide() HTML-escapes the notes and stacks their fractions."""
    return RH.stack_fracs(RH.H.escape(RH.H.unescape(t), quote=False))


def match(cur, g):
    """the right WATCH FOR text (in the page's form) if cur is what the old regex gave for guide note g, else None.
    Returns cur itself when the old and new regex agree (the line was already right)."""
    o, w = watch(g, SEC_OLD), watch(g, SEC_NEW)
    if not o: return None
    for f in (page, lambda t: t):
        if f(o) == cur: return f(w) if w != o else cur
    return None


def near(cur, g):
    """the slide's own guide note gives nearly the same card list (a later patch changed a word in the notes, e.g.
    "candies" to "sweets", "test" to "assessment"): the right text, else None."""
    o, w = watch(g, SEC_OLD), watch(g, SEC_NEW)
    if not o or o == w or not re.match(r"1\. ", cur): return None
    for f in (page, lambda t: t):
        a, b = (re.sub(r"<[^>]+>|\s", "", x) for x in (f(o), cur))       # tags out: "1 1/2" stacked two ways
        if difflib.SequenceMatcher(None, a, b).ratio() >= 0.9: return f(w)
    return None


def objects(s):
    """window.LESSON and every Object.assign(window.LESSON, {...}) merged."""
    d = {}
    for m in re.finditer(r"window\.LESSON = |Object\.assign\(window\.LESSON, ", s):
        o, _ = json.JSONDecoder().raw_decode(s, m.end())
        d.update(o)
    return d


def enc(t, ascii_):
    return json.dumps(t, ensure_ascii=ascii_)[1:-1]


def fix_file(path, dry):
    s = open(path, encoding="utf-8").read()
    L = objects(s)
    notes, gs = L.get("notes") or [], L.get("guideSlides") or []
    gp = [v.get("html", "") for v in (L.get("guideProblems") or {}).values() if isinstance(v, dict)]
    gp += [v.get("html", "") for k, v in L.items() if k in ("learn", "warm") and isinstance(v, dict)]
    c = Counter()
    # (note index, old line, new line) for every WATCH FOR line, in page order
    plan = []
    for k, n in enumerate(notes):
        for line in n.split("\n"):
            if not line.startswith("WATCH FOR: "): continue
            cur = line[len("WATCH FOR: "):]
            new = None
            g = gs[k] if k < len(gs) and len(gs) == len(notes) else ""
            if g: new = match(cur, g)
            if new is None and g: new = near(cur, g)
            if new is None:
                cands = {r for r in (match(cur, h) for h in gp) if r is not None}
                if len(cands) == 1: new = cands.pop()
                elif cands: new = False  # several right texts: cannot map with certainty
            if new is None:
                # not made by the old bug from any guide note on the page: right, unless it looks like a card list
                bad = re.match(r"1\. ", cur) and any(page(watch(h, SEC_OLD))[:40] == cur[:40] and watch(h, SEC_OLD) != watch(h, SEC_NEW) for h in gs + gp if h)
                c["left" if bad else "right"] += 1
                plan.append((line, None))
            elif new is False or not new:
                c["left"] += 1; plan.append((line, None))
            elif new == cur:
                c["right"] += 1; plan.append((line, None))
            else:
                c["fixed"] += 1; plan.append((line, "WATCH FOR: " + new))
    if not c["fixed"]: return c
    # patch the raw JSON text: the k-th raw "WATCH FOR: " is the k-th WATCH FOR line of the notes
    starts = [m.start() for m in re.finditer(r"WATCH FOR: ", s)]
    if len(starts) != len(plan):
        c["left"] += c.pop("fixed"); return c
    out, pos = [], 0
    for st, (old, new) in zip(starts, plan):
        if new is None: continue
        for a in (False, True):
            raw = enc(old, a)
            if s.startswith(raw + "\\n", st) or s.startswith(raw + '"', st):
                break
        else:
            raise SystemExit(f"{path}: cannot find encoded line at {st}")
        out.append(s[pos:st]); out.append(enc(new, a)); pos = st + len(raw)
    out.append(s[pos:])
    t = "".join(out)
    # check: only the WATCH FOR lines changed
    L2 = objects(t)
    want = []
    it = iter(plan)
    for n in notes:
        want.append("\n".join((lambda p: p[1] or p[0])(next(it)) if ln.startswith("WATCH FOR: ") else ln for ln in n.split("\n")))
    assert L2["notes"] == want, path
    assert {k: v for k, v in L2.items() if k != "notes"} == {k: v for k, v in L.items() if k != "notes"}, path
    if not dry: open(path, "w", encoding="utf-8").write(t)
    return c


def main():
    dry = "--dry" in sys.argv
    tot = defaultdict(Counter)
    for p in sorted(glob.glob(os.path.join(ROOT, "*", "index.html"))):
        slug = os.path.basename(os.path.dirname(p))
        if slug.startswith("_") or "WATCH FOR" not in open(p, encoding="utf-8").read(): continue
        tot[slug.split("-")[0]].update(fix_file(p, dry))
    allc = Counter()
    print(f"{'grade':6} {'fixed':>7} {'left':>6} {'right':>7}")
    for g in sorted(tot, key=lambda x: ("pk", "k", "g1", "g2", "g3", "g4", "g5").index(x) if x in ("pk", "k", "g1", "g2", "g3", "g4", "g5") else 99):
        c = tot[g]; allc.update(c)
        print(f"{g:6} {c['fixed']:7} {c['left']:6} {c['right']:7}")
    print(f"{'all':6} {allc['fixed']:7} {allc['left']:6} {allc['right']:7}" + ("  (dry run)" if dry else ""))


if __name__ == "__main__":
    main()
