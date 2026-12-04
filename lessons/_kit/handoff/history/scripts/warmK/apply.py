"""Rewrite Kindergarten warm-ups. Run from lessons/_kit/defs."""
import re, sys

SB = "{SBOX}"

def ch(nums):
    return "{choices([" + ", ".join(str(n) for n in nums) + "])}"

def slide_list(nums):
    s = [str(n) for n in nums]
    return s[0] + " or " + s[1] if len(s) == 2 else ", ".join(s[:-1]) + " or " + s[-1]

# ---- item makers: return (q_src, a, slide) ----
def words(word, nums, ans):
    return (f"Circle the number <b>{word}</b>.{ch(nums)}", str(ans), f"Which number is {word}: {slide_list(nums)}?")

def comp(kind, nums, ans):
    return (f"Circle the <b>{kind}</b> number.{ch(nums)}", str(ans), f"Which is {kind}: {slide_list(nums)}?")

def ml(kind, n, ans):
    return (f'<b>1 {kind}</b> than {n} is<p class="big">{SB}</p>', str(ans), f"1 {kind} than {n} is ___")

def nxt(seq, ans):
    s = ", ".join(map(str, seq))
    return (f'What comes next?<p class="big">{s}, {SB}</p>', str(ans), f"{s}, ___")

def back(seq, ans):
    s = ", ".join(map(str, seq))
    return (f'Count back.<p class="big">{s}, {SB}</p>', str(ans), f"{s}, ___")

def gap(seq, ans):  # seq with None for the gap
    s = ", ".join(SB if x is None else str(x) for x in seq)
    t = ", ".join("___" if x is None else str(x) for x in seq)
    return (f'Fill the gap.<p class="big">{s}</p>', str(ans), t)

def before(seq, ans):
    s = ", ".join(SB if x is None else str(x) for x in seq)
    t = ", ".join("___" if x is None else str(x) for x in seq)
    return (f'What comes before?<p class="big">{s}</p>', str(ans), t)

def shp1(name):
    return (f'Circle the <b>{name}</b>.<div class="vis">{{svg.shapes_row()}}</div>', f"the {name}", f"Circle the {name}.")

def shp2(prompt, kinds, ans, slide):
    k = ", ".join(f'"{x}"' for x in kinds)
    return (f'{prompt}<div class="vis">{{wshapes({k})}}</div>', ans, slide)

def ln(prompt, lens, ans, slide):
    return (f'{prompt}<div class="vis">{{wlines({", ".join(map(str, lens))})}}</div>', ans, slide)

def tw(prompt, hs, ans, slide):
    return (f'{prompt}<div class="vis">{{wtowers({", ".join(map(str, hs))})}}</div>', ans, slide)

def cnt(pic, ans, slide):
    return (f'How many?<div class="vis">{{{pic}}}</div>', str(ans), slide)

def src_row(lo, hi):
    def one(t):
        q, a, s = t
        return f"dict(q=f'{q}', a=\"{a}\", slide=\"{s}\")"
    return f"        dict(low={one(lo)},\n             high={one(hi)}),\n"

# ---- shape and length rows reused ----
LONGER = "Circle the <b>longer</b> line."
SHORTER = "Circle the <b>shorter</b> line."
LONGEST = "Circle the <b>longest</b> line."
SHORTEST = "Circle the <b>shortest</b> line."
SAMEL = "Circle the <b>2</b> lines that are the same length."
TALLER = "Circle the <b>taller</b> tower."
SHORTERT = "Circle the <b>shorter</b> tower."
TALLEST = "Circle the <b>tallest</b> tower."
SHORTESTT = "Circle the <b>shortest</b> tower."
SAMET = "Circle the <b>2</b> towers that are the same height."

def sl(p):  # slide text from a prompt with <b>
    return re.sub(r"</?b>", "", p)

PLAN = {
 "k_1_more_1_less.py": (["Words", "Compare", "Shape", "Length"], "number words, compare, shape, length", [
    (words("seven", [1, 7, 4], 7), words("fifteen", [50, 15, 5], 15)),
    (comp("bigger", [4, 9], 9), comp("smaller", [18, 15], 15)),
    (shp1("triangle"), shp2("Circle the <b>2</b> triangles.", ["tri", "square", "tri_thin"], "the 1st and 3rd shapes", "Circle the 2 triangles.")),
    (ln(LONGER, [200, 110], "the top line", sl(LONGER)), ln(SHORTEST, [150, 200, 90], "the bottom line", sl(SHORTEST))),
 ]),
 "k_count_in_10s.py": (["More/less", "Compare", "Shape", "Length"], "1 more and 1 less, compare, shape, length", [
    (ml("more", 8, 9), ml("less", 16, 15)),
    (comp("bigger", [12, 21], 21), comp("smallest", [30, 13, 31], 13)),
    (shp1("circle"), shp2("Circle the <b>rectangle</b>.", ["square", "circle", "rect"], "the long rectangle (3rd shape)", "Circle the rectangle.")),
    (tw(TALLER, [2, 5], "the 2nd tower", sl(TALLER)), tw(SHORTESTT, [4, 5, 2], "the 3rd tower", sl(SHORTESTT))),
 ]),
 "k_count_from_50_to_100.py": (["More/less", "Compare", "Shape", "Length"], "1 more and 1 less, compare, shape, length", [
    (ml("more", 24, 25), ml("less", 40, 39)),
    (comp("bigger", [13, 8], 13), comp("biggest", [19, 9, 16], 19)),
    (shp1("square"), shp2("Circle the <b>triangle</b>.", ["square", "tri_down", "circle"], "the upside-down triangle (2nd shape)", "Circle the triangle.")),
    (ln(SHORTER, [120, 210], "the top line", sl(SHORTER)), ln(LONGEST, [140, 90, 200], "the bottom line", sl(LONGEST))),
 ]),
 "k_tens_to_100.py": (["More/less", "Compare", "Shape", "Length"], "1 more and 1 less, compare, shape, length", [
    (ml("more", 45, 46), ml("less", 60, 59)),
    (comp("smaller", [14, 41], 14), comp("biggest", [24, 42, 22], 42)),
    (shp1("square"), shp2("Circle the <b>2</b> circles.", ["circle", "square", "circle_s"], "the 1st and 3rd shapes", "Circle the 2 circles.")),
    (tw(SHORTERT, [5, 3], "the 2nd tower", sl(SHORTERT)), tw(SAMET, [3, 5, 3], "the 1st and 3rd towers", sl(SAMET))),
 ]),
 "k_the_number_line_to_100.py": (["Count", "Compare", "Shape", "Length"], "count, compare, shape, length", [
    (cnt("svg.dots(7, per_row=4, r=12, gap=32)", 7, "How many dots?"), cnt("tfn(13, cell=24)", 13, "How many counters?")),
    (comp("bigger", [10, 16], 16), comp("smallest", [29, 19, 21], 19)),
    (shp1("circle"), shp2("Circle the <b>square</b>.", ["rect", "square", "tri"], "the square (2nd shape)", "Circle the square.")),
    (ln(LONGER, [110, 200], "the bottom line", sl(LONGER)), ln(SAMEL, [170, 100, 170], "the top and bottom lines", sl(SAMEL))),
 ]),
 "k_introduce_parts_and_wholes.py": (["Order", "Compare", "Shape", "Length"], "order, compare, shape, length", [
    (nxt([2, 3, 4], 5), before([None, 8, 9, 10], 7)),
    (comp("smaller", [6, 2], 2), comp("smaller", [12, 17], 12)),
    (shp1("circle"), shp2("Circle the <b>triangle</b>.", ["tri_down", "circle", "square"], "the upside-down triangle (1st shape)", "Circle the triangle.")),
    (tw(TALLER, [4, 2], "the 1st tower", sl(TALLER)), tw(TALLEST, [3, 5, 4], "the 2nd tower", sl(TALLEST))),
 ]),
 "k_part_whole_model.py": (["Order", "Words", "Shape", "Length"], "order, number words, shape, length", [
    (nxt([5, 6, 7], 8), back([10, 9, 8], 7)),
    (words("five", [3, 5, 8], 5), words("twelve", [20, 12, 2], 12)),
    (shp1("triangle"), shp2("Circle the <b>2</b> squares.", ["square_s", "rect", "square"], "the 1st and 3rd shapes", "Circle the 2 squares.")),
    (ln(SHORTER, [200, 100], "the bottom line", sl(SHORTER)), ln(LONGEST, [200, 120, 160], "the top line", sl(LONGEST))),
 ]),
 "k_write_number_sentences.py": (["Order", "Compare", "Shape", "Length"], "order, compare, shape, length", [
    (nxt([5, 6, 7], 8), before([None, 4, 5], 3)),
    (comp("bigger", [4, 9], 9), comp("smaller", [15, 11], 11)),
    (shp1("square"), shp2("Circle the <b>rectangle</b>.", ["rect", "tri", "square"], "the long rectangle (1st shape)", "Circle the rectangle.")),
    (ln(LONGER, [90, 180], "the bottom line", sl(LONGER)), ln(SHORTEST, [110, 200, 160], "the top line", sl(SHORTEST))),
 ]),
 "k_fact_families_addition_facts.py": (["Order", "Words", "Shape", "Length"], "order, number words, shape, length", [
    (nxt([3, 4, 5], 6), gap([6, None, 8, 9], 7)),
    (words("nine", [6, 9, 2], 9), words("fourteen", [40, 14, 4], 14)),
    (shp1("circle"), shp2("Circle the shape that is <b>not</b> a triangle.", ["tri", "square", "tri_down"], "the square (2nd shape)", "Circle the shape that is not a triangle.")),
    (tw(SHORTERT, [2, 4], "the 1st tower", sl(SHORTERT)), tw(SHORTESTT, [5, 3, 4], "the 2nd tower", sl(SHORTESTT))),
 ]),
 "k_number_bonds_within_10.py": (["Order", "Compare", "Shape", "Length"], "order, compare, shape, length", [
    (nxt([6, 7, 8], 9), back([5, 4, 3], 2)),
    (comp("bigger", [8, 3], 8), comp("bigger", [16, 19], 19)),
    (shp1("triangle"), shp2("Circle the <b>2</b> circles.", ["circle_s", "tri", "circle"], "the 1st and 3rd shapes", "Circle the 2 circles.")),
    (ln(LONGER, [210, 130], "the top line", sl(LONGER)), ln(LONGEST, [120, 210, 170], "the middle line", sl(LONGEST))),
 ]),
 "k_systematic_number_bonds_within_10.py": (["Order", "Words", "Shape", "Length"], "order, number words, shape, length", [
    (nxt([1, 2, 3], 4), back([9, 8, 7], 6)),
    (words("four", [4, 7, 1], 4), words("sixteen", [6, 60, 16], 16)),
    (shp1("square"), shp2("Circle the <b>square</b>.", ["tri_down", "rect", "square"], "the square (3rd shape)", "Circle the square.")),
    (tw(TALLER, [3, 5], "the 2nd tower", sl(TALLER)), tw(SAMET, [4, 4, 2], "the 1st and 2nd towers", sl(SAMET))),
 ]),
 "k_number_bonds_to_10.py": (["Order", "Compare", "Shape", "Length"], "order, compare, shape, length", [
    (nxt([1, 2, 3], 4), back([12, 11, 10], 9)),
    (comp("bigger", [3, 7], 7), comp("smallest", [9, 4, 6], 4)),
    (shp1("circle"), shp2("Circle the <b>2</b> triangles.", ["tri_down", "circle", "tri"], "the 1st and 3rd shapes", "Circle the 2 triangles.")),
    (ln(SHORTER, [100, 190], "the top line", sl(SHORTER)), ln(SAMEL, [150, 150, 210], "the top and middle lines", sl(SAMEL))),
 ]),
 "k_addition_add_together.py": (["Order", "Words", "Shape", "Length"], "order, number words, shape, length", [
    (nxt([4, 5, 6], 7), gap([7, None, 9, 10], 8)),
    (words("three", [8, 3, 5], 3), words("nineteen", [19, 90, 9], 19)),
    (shp1("triangle"), shp2("Circle the shape that is <b>not</b> a square.", ["square", "square_s", "rect"], "the long rectangle (3rd shape)", "Circle the shape that is not a square.")),
    (tw(SHORTERT, [5, 2], "the 2nd tower", sl(SHORTERT)), tw(TALLEST, [4, 3, 5], "the 3rd tower", sl(TALLEST))),
 ]),
 "k_addition_add_more.py": (["Compare", "Words", "Shape", "Length"], "compare, number words, shape, length", [
    (comp("smaller", [9, 4], 4), comp("biggest", [14, 11, 19], 19)),
    (words("six", [9, 6, 2], 6), words("thirteen", [30, 13, 3], 13)),
    (shp1("square"), shp2("Circle the <b>triangle</b>.", ["circle", "tri_thin", "rect"], "the thin triangle (2nd shape)", "Circle the triangle.")),
    (ln(LONGER, [130, 200], "the bottom line", sl(LONGER)), ln(SHORTEST, [170, 200, 80], "the bottom line", sl(SHORTEST))),
 ]),
 "k_addition_problems.py": (["Compare", "Words", "Shape", "Length"], "compare, number words, shape, length", [
    (comp("bigger", [4, 9], 9), comp("smallest", [12, 20, 15], 12)),
    (words("ten", [1, 10, 7], 10), words("eleven", [7, 17, 11], 11)),
    (shp1("circle"), shp2("Circle the <b>2</b> squares.", ["square", "tri", "square_s"], "the 1st and 3rd shapes", "Circle the 2 squares.")),
    (tw(TALLER, [2, 4], "the 2nd tower", sl(TALLER)), tw(SHORTESTT, [3, 5, 2], "the 3rd tower", sl(SHORTESTT))),
 ]),
 "k_fact_families_the_eight_facts.py": (["Order", "Compare", "Shape", "Length"], "order, compare, shape, length", [
    (nxt([5, 6, 7], 8), back([14, 13, 12], 11)),
    (comp("bigger", [6, 10], 10), comp("smaller", [18, 13], 13)),
    (shp1("triangle"), shp2("Circle the <b>rectangle</b>.", ["circle", "rect", "square"], "the long rectangle (2nd shape)", "Circle the rectangle.")),
    (ln(SHORTER, [210, 120], "the bottom line", sl(SHORTER)), ln(LONGEST, [160, 110, 210], "the bottom line", sl(LONGEST))),
 ]),
 "k_find_a_part.py": (["Order", "Words", "Shape", "Length"], "order, number words, shape, length", [
    (nxt([7, 8, 9], 10), gap([13, None, 15, 16], 14)),
    (words("two", [2, 5, 7], 2), words("eighteen", [8, 18, 80], 18)),
    (shp1("square"), shp2("Circle the shape that is <b>not</b> a circle.", ["circle", "circle_s", "tri_down"], "the upside-down triangle (3rd shape)", "Circle the shape that is not a circle.")),
    (ln(LONGER, [200, 140], "the top line", sl(LONGER)), ln(SAMEL, [110, 190, 110], "the top and bottom lines", sl(SAMEL))),
 ]),
}

TIER2 = {
    "Count": "touch and count the dots and counters",
    "Order": "point along a 0 to 20 number track for order",
    "Compare": "find both numbers on the number track to compare",
    "More/less": "step one place on the number track for 1 more or 1 less",
    "Words": "say the number word together, then find it",
    "Shape": "trace each shape with a finger",
    "Length": "line up real pencils or cube towers to compare",
}

HELPERS = '''

# ---------- warm-up pictures for Kindergarten shape and length review (other K lessons import these) ----------
_ST = 'fill="none" stroke="#222" stroke-width="4"'


def _wshape(kind, x):
    if kind == "circle":
        return f'<circle cx="{x+30}" cy="40" r="28" {_ST}/>', 60
    if kind == "circle_s":
        return f'<circle cx="{x+18}" cy="40" r="17" {_ST}/>', 36
    if kind == "square":
        return f'<rect x="{x}" y="12" width="56" height="56" {_ST}/>', 56
    if kind == "square_s":
        return f'<rect x="{x}" y="23" width="34" height="34" {_ST}/>', 34
    if kind == "rect":
        return f'<rect x="{x}" y="20" width="100" height="40" {_ST}/>', 100
    if kind == "tri":
        return f'<polygon points="{x+32},12 {x+64},68 {x},68" {_ST}/>', 64
    if kind == "tri_down":
        return f'<polygon points="{x},12 {x+64},12 {x+32},68" {_ST}/>', 64
    if kind == "tri_thin":
        return f'<polygon points="{x+6},8 {x+44},72 {x},72" {_ST}/>', 44
    raise ValueError(kind)


def wshapes(*kinds, gap=34):
    """A row of plain 2D shapes, left to right, for 'Circle the ...' warm-ups."""
    body, x = "", 8
    for k in kinds:
        s, w = _wshape(k, x)
        body += s
        x += w + gap
    return svg._svg(x - gap + 8, 80, body)


def wlines(*lens):
    """Lines stacked top to bottom, all starting at the same place, to compare length."""
    body = "".join(f'<line x1="10" y1="{14+i*26}" x2="{10+n}" y2="{14+i*26}" stroke="#222" stroke-width="7" '
                   f'stroke-linecap="round"/>' for i, n in enumerate(lens))
    return svg._svg(max(lens) + 20, 28 + (len(lens) - 1) * 26, body)


def wtowers(*hs, s=15, gap=30):
    """Cube towers on one base line, left to right, to compare height."""
    H, body = max(hs) * s, ""
    for i, h in enumerate(hs):
        x = 8 + i * (s + gap)
        for j in range(h):
            body += (f'<rect x="{x}" y="{4 + H - (j+1)*s}" width="{s}" height="{s}" fill="#9ecbe8" '
                     f'stroke="#222" stroke-width="1.5"/>')
    return svg._svg(16 + len(hs) * s + (len(hs) - 1) * gap, H + 8, body)
'''

for fn, (doms, rot, rows) in PLAN.items():
    t = open(fn).read()
    # warm block
    m = re.search(r"    warm_domains=\[[^\]]*\],\n    warm=\[\n.*?\n    \],\n(?=    prereq=)", t, re.S)
    assert m, fn
    block = "    warm_domains=[" + ", ".join(f'"{d}"' for d in doms) + "],\n    warm=[\n"
    block += "".join(src_row(lo, hi) for lo, hi in rows) + "    ],\n"
    t = t[:m.start()] + block + t[m.end():]
    # rotate line
    t, n = re.subn(r"Rotate: [^.<]*\.", f"Rotate: {rot}.", t)
    assert n == 1, (fn, n)
    # warm_guide
    tips = [TIER2[d] for d in doms]
    tier2 = ("Read every question aloud. Let students point to the answer before writing. "
             f"Help: {tips[0]}; {tips[1]}; {tips[2]}; {tips[3]}.")
    t, n = re.subn(r'(L\["warm_guide"\] = _gd\(point="[^"]*", tier2=")[^"]*("\))', lambda mm: mm.group(1) + tier2 + mm.group(2), t)
    assert n == 1, (fn, "warm_guide", n)
    # imports
    if fn == "k_1_more_1_less.py":
        t = t.replace('\nMORE = "1 more', HELPERS.rstrip("\n") + '\n\n\nMORE = "1 more', 1)
        assert "def wshapes" in t
    else:
        assert "\nimport svg\n" in t, fn
        t = t.replace("\nimport svg\n", "\nimport svg\nfrom defs.k_1_more_1_less import wshapes, wlines, wtowers\n", 1)
    if fn == "k_the_number_line_to_100.py":
        t = t.replace("from defs._k_w09 import trk, fr, frs, TF", "from defs._k_w09 import tfn, trk, fr, frs, TF", 1)
        assert "import tfn" in t
    open(fn, "w").write(t)
    print("ok", fn)
