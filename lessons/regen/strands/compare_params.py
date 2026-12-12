"""The lesson's own wording and picture, as params for the PK / K picture comparisons (lessons/regen/strands/compare.js).

coverage_strands.params_for calls wording(type, text, answer, pic, grade) for cmp_*: text is the row text ("prompt | work"),
pic the picture's numbers with the picture itself as pic.svg. Params:
    look   'k' (Kindergarten: the K pictures, letters A and B by each thing) or 'pk'
    word   long | short | tall (the question's word); form abs (long) | cmp (longer) | sup (longest)
    verb   circle | find | which ("Which ribbon is longer?") | who ("Find who is taller.") | whichc ("Which can hold more? Circle.")
    noun   'one' ("Circle the long one."), 'bottle' / 'container' ("Which bottle holds more?")
    kind   cmp_length: worm | ribbon | pencil | bar (plain bars) | train; cmp_height: tower | flower | tree | bottle | kid;
           cmp_capacity: bottle | glass | mixed
    off    1: the lengths do not start at the same line (no dashed start line in the lesson's picture)
    n3     1: 3 things ("the tallest", "holds the most");  trap 1: "Tall or wide?"
A lesson problem of the Harder kind (off, n3, trap) is the type's Harder tier: tier 2, af 'hard' (its Harder button is
hidden); every other one is the Same tier, af 'small' (af is a tier field, so Regen.tierForSize keeps the rung).
"""
import re

ADJ = re.compile(r"\b(long|short|tall)(er|est)?\b(?! line)", re.I)


def _words(text):
    first = text.split("|")[0] if text.split("|")[0].strip() else text
    return first.strip()


def wording(t, text, answer="", pic=(), grade="PK"):
    svg = getattr(pic, "svg", "") or ""
    q = _words(text)
    P = {"look": "k" if grade == "K" else "pk"}
    if t in ("cmp_length", "cmp_height"):
        m = ADJ.search(re.sub(r"Compare the ends\.|do not start at the same line\.", " ", q))
        if m:
            P["word"] = m.group(1).lower()
            P["form"] = {"er": "cmp", "est": "sup", None: "abs"}[m.group(2) and m.group(2).lower()]
        if re.search(r"\bWhich \w+ is\b|\bWhich is\b", q):
            P["verb"] = "which"
        elif re.search(r"\bFind who\b", q):
            P["verb"] = "who"
        elif re.search(r"\bFind\b", q):
            P["verb"] = "find"
        if re.search(r"\bone\.", q):
            P["noun"] = "one"
        if P.get("form") == "sup":
            P.update(n3=1, tier=2)
    if t == "cmp_length":
        k = re.search(r"\b(worm|ribbon|pencil|train)s?\b", q)
        kind = k.group(1) if k else ("worm" if re.search(r"snake|worm", answer) else "ribbon" if "ribbon" in answer else "pencil")
        if kind == "ribbon" and P["look"] == "pk" and svg and "<polygon" not in svg:
            kind = "bar"  # plain flat bars (PK Compare size), not satin ribbons with V-cut ends
        P["kind"] = kind
        if re.search(r"Compare the ends|do not start at the same line", q) and svg and "stroke-dasharray" not in svg:
            P.update(off=1, tier=2)  # the lesson's own picture does not line them up
    elif t == "cmp_height":
        k = re.search(r"\b(tower|flower|tree|bottle)s?\b", q)
        P["kind"] = k.group(1) if k else "kid"
    elif t == "cmp_capacity":
        if re.search(r"Which can hold", q):
            P["verb"] = "whichc"
        elif re.search(r"^\W*Which\b", q):
            P["verb"] = "which"
        m = re.search(r"Which (bottle|container) holds", q)
        if m:
            P["noun"] = m.group(1)
        P["kind"] = "bottle" if m and m.group(1) == "bottle" else "glass" if (m and m.group(1) == "container") or "glass" in answer else "mixed"
        if re.search(r"the most", q):
            P.update(n3=1, tier=2, form="sup")
        if re.search(r"Tall or wide", q):
            P.update(trap=1, tier=2)
    P["af"] = "hard" if P.get("tier") == 2 else "small"  # the rung (compare.js tiers): Regen.tierForSize keeps it
    return P
