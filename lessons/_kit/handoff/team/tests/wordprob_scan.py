#!/usr/bin/env python3
"""Word-problem rewrite scan (branch rewrite-wordprob, Tim 6 Dec): counts, per grade and per form, the key-word rules
("total means add", "fewer: subtract"), "lots of", "hop", and the new routine (Read it two times ... Why? Point).
Forms: lesson slides + notes + Guide notes (index.html; Steps read the Guide's "How to do it" from here), the sheet
(sheet.html), papers (lessons/papers/<slug>/*.json: warm-up, practice, homework, exit), and guide3 (SAY / ASK / LOOK FOR).
    python3 lessons/_kit/handoff/team/tests/wordprob_scan.py [ROOT] [--grade g2] [--list]
Avoid-list lines ("Key-word tricks such as ...") and LOOK FOR mistakes that quote the misconception are not counted."""
import glob, html, json, os, re, sys

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else \
    os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
GR = sys.argv[sys.argv.index('--grade') + 1] if '--grade' in sys.argv else None
LIST = '--list' in sys.argv
W = r"(?:total|in total|altogether|in all|left|fewer|more|less|lost|sells?|sold|uses?|used|eaten|eats?|spends?|spent|bakes?|gets more|further|longer|shorter|difference|how (?:much|many) (?:more|longer|shorter))"
KW = re.compile(r"\b" + W + r"\s*(?:means|:)\s*(?:\w+\s*){0,3}?(?:add|subtract|take away|plus|minus)\b", re.I)
SKIP = re.compile(r"avoid|key-word trick|not this|because of|thinks|misses that|instead of", re.I)
HOP = re.compile(r"(?<![\w.\"'-])hop(?:s|ped|ping)?\b(?![\"'=(])", re.I)
LOTS = re.compile(r"\blots of\b", re.I)
RCDWS = re.compile(r"Read it two times")
WHY = re.compile(r"Why\? Point")


def text(s):
    s = re.sub(r"<(script|style)\b[^>]*>(?=[^<]*\bwindow\b)", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)).replace('\\n', ' ').replace('\\u201c', '“').replace('\\u201d', '”')
    return re.sub(r"\s+", " ", s)


def sentences(t):
    return re.split(r"(?<=[.!?”])\s+|\s*·\s*|\\n", t)


def scan(t):
    c = {"keyword": 0, "lots of": 0, "hop": 0, "routine": len(RCDWS.findall(t)), "why": len(WHY.findall(t))}
    hits = []
    for s in sentences(t):
        if SKIP.search(s):
            continue
        for k, rx in (("keyword", KW), ("lots of", LOTS), ("hop", HOP)):
            n = len(rx.findall(s))
            if n:
                c[k] += n; hits.append((k, s.strip()[:140]))
    return c, hits


def forms(slug):
    d = os.path.join(ROOT, "lessons", slug)
    out = {}
    for name, f in (("slides+guide", "index.html"), ("sheet", "sheet.html")):
        p = os.path.join(d, f)
        if os.path.exists(p): out[name] = text(open(p, encoding="utf-8").read())
    pj = sorted(glob.glob(os.path.join(ROOT, "lessons", "papers", slug, "*.json")))
    if pj: out["papers"] = " ".join(text(open(p, encoding="utf-8").read()) for p in pj)
    g3 = os.path.join(ROOT, "lessons", "guide3", slug + ".json")
    if os.path.exists(g3):
        sl = json.load(open(g3, encoding="utf-8")).get("slides", [])
        out["guide3"] = " ".join(f"{x.get('say', '')} {x.get('ask', '')} {(x.get('look_for') or {}).get('right', '')}" for x in sl)
    return out


def main():
    slugs = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, "lessons", "*", "index.html")))
    slugs = [s for s in slugs if re.match(r"(pk|k|g\d)-", s) and (not GR or s.startswith(GR + "-"))]
    tot = {}
    for s in slugs:
        g = s.split("-")[0]
        for form, t in forms(s).items():
            c, hits = scan(t)
            row = tot.setdefault((g, form), {"lessons": 0})
            row["lessons"] += 1
            for k, v in c.items(): row[k] = row.get(k, 0) + v
            if LIST:
                for k, h in hits: print(f"{s}\t{form}\t{k}\t{h}")
    print("grade\tform\tlessons\tkeyword\tlots of\thop\troutine\twhy")
    for (g, form), r in sorted(tot.items()):
        print(f"{g}\t{form}\t{r['lessons']}\t{r['keyword']}\t{r['lots of']}\t{r['hop']}\t{r['routine']}\t{r['why']}")


if __name__ == "__main__":
    main()
