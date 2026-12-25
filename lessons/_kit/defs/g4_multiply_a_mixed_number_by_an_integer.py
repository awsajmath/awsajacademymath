"""G4 · Multiply a mixed number by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 3 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub), plus the G4 CCSS Fractions test format (fraction × whole number with a mixed number answer).
Pictures are redrawn (defs/_yb34.py): a part-whole tree for the mixed number (whole part and fraction part) and bars
of equal parts with one color per lot. Break apart, multiply both parts by the integer, then add; a fraction part
bigger than 1 is converted before adding. Every fraction is stacked; answer boxes are box over box.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, ffr, ffrs, choices, mc, tf_rows, frac_lots, mixed_tree, BOX,
                        note, attach, guide, gd, finish_warm, FBAR, MIX, GRID)

PW = lambda w, n, d: {"k": "partwhole", "whole": f"{w} {n}/{d}", "parts": [w, f"{n}/{d}"]}

L = dict(
    id="G4_Multiply_a_mixed_number_by_an_integer", warm_h=30, check_h=46,
    tools=["partwhole", "fractionbar", "mixedfrac", "grid"],
    grade="Grade 4",
    title="Multiply a mixed number by an integer",
    ican="I can multiply a mixed number by a whole number. I multiply both parts, then add.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 3",
    prereq=[
        dict(q=ffr("2/5 × 3 = {F}"), a="6/5", slide="2/5 × 3 = ___"),
        dict(q=big("4 × 3 ="), a="12", slide="4 × 3 = ___", calc=True),
        dict(q=f'Write 6/5 as a mixed number.{ffr("{M}")}', a="1 1/5", slide="Write 6/5 as a mixed number."),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 2 and 3 fifths"), ("partition", "split into parts"), ("integer", "a whole number")],
        svg=mixed_tree(2, 3, 5),
        rule="Break apart the mixed number. Multiply the whole part. Multiply the fraction part. Add them. Fraction part more than 1? Convert it first.",
        stem="I break apart ___ into ___ and ___. Whole × integer, fraction × integer, then add.",
    ),
    ido=[
        dict(prompt="Multiply 2 1/5 × 3. Break apart first.", svg=mixed_tree(2, 1, 5),
             work=ffr("2 1/5 × 3 = {M}"), a="6 3/5 (2 × 3 = 6, 1/5 × 3 = 3/5)",
             notes="SAY: “I break apart 2 1/5 into 2 and 1 fifth. 2 × 3 = 6. 1 fifth × 3 = 3 fifths. 6 and 3 fifths.”"),
        dict(prompt="Multiply 1 4/5 × 4. The fraction part is more than 1.", work=ffrs("4/5 × 4 = {F}", "1 4/5 × 4 = {M}"), a="16/5 (= 3 1/5). 7 1/5.",
             notes="THINK ALOUD: “1 × 4 = 4. 4 fifths × 4 = 16 fifths. That is more than 1: 15 fifths = 3, so 3 and 1 fifth. 4 + 3 1/5 = 7 1/5.”"),
        dict(wide=True, prompt="Use the bars. 1 1/4 × 3. Each color is 1 1/4.", svg=frac_lots(5, 4, 3, h=40, gap=10),
             work=ffr("1 1/4 × 3 = {M}"), a="3 3/4 (15 quarters)",
             notes="Count the colored quarters: 15. 4 quarters = 1 whole: 12 quarters = 3 wholes, 3 quarters left. Check by breaking apart: 3 + 3/4."),
    ],
    wedo=[
        dict(prompt="Multiply 1 2/7 × 3. Break apart first.", work=ffr("1 2/7 × 3 = {M}"), a="3 6/7 (3 + 6/7)",
             notes="Partners: A multiplies the whole part, B the fraction part. Together add: 3 6/7."),
        dict(prompt="Multiply 2 3/4 × 2.", work=ffr("2 3/4 × 2 = {M}"), a="5 2/4 (4 + 6/4 = 4 + 1 2/4)",
             notes="ASK: “Is 6 quarters more than 1?” Yes: 1 and 2 quarters. 4 + 1 2/4 = 5 2/4."),
        dict(prompt="Circle True or False for each one.", work=tf_rows("1 1/3 × 2 = 2 2/3", "2 1/4 × 3 = 6 1/4"), a="True. False (6 3/4).",
             notes="Row 2: “Did they multiply the fraction part?” 1/4 × 3 = 3/4, so 6 3/4."),
        dict(prompt="What is 3 × 1 3/8? Circle it.", work=mc(["3 3/8", "4 1/8", "3 9/24", "4 9/8"]), a="b) 4 1/8 (3 + 9/8 = 3 + 1 1/8)",
             notes="3 × 1 = 3. 3 × 3/8 = 9/8 = 1 1/8. 3 + 1 1/8 = 4 1/8. ASK: “Why is 3 9/8 not finished?”"),
    ],
    youdo=[
        dict(stars=1, prompt="Multiply 1 1/6 × 4. Break apart first.", svg=mixed_tree(1, 1, 6), work=ffr("1 1/6 × 4 = {M}"),
             a="4 4/6 (4 + 4/6)"),
        dict(stars=1, prompt="Multiply.", work=ffr("2 1/9 × 3 = {M}"), a="6 3/9"),
        dict(stars=1, wide=True, prompt="Use the bars. 1 1/2 × 3. Each color is 1 1/2.", svg=frac_lots(3, 2, 3, h=40, gap=10, W=300),
             work=ffr("1 1/2 × 3 = {M}"), a="4 1/2"),
        dict(stars=2, prompt="A ribbon is 2 2/5 m long. Fatima needs 4 ribbons. Find how many meters of ribbon Fatima needs.", work=True,
             a="2 × 4 = 8. 2/5 × 4 = 8/5 = 1 3/5. 8 + 1 3/5 = 9 3/5 m."),
        dict(stars=2, prompt="Multiply 1 3/4 × 3.", work=ffr("1 3/4 × 3 = {M}"), a="5 1/4 (3 + 9/4 = 3 + 2 1/4)"),
        dict(stars=2, prompt="What is 4 × 1 2/3? Circle it.", work=mc(["4 2/3", "4 8/12", "6 2/3", "5 2/3"]), a="c) 6 2/3 (4 + 8/3 = 4 + 2 2/3)"),
        dict(stars=3, prompt="Talal says 2 3/5 × 3 = 6 9/5. Is the answer finished? Circle Yes or No. Explain.", work=yes_no() + ffr("2 3/5 × 3 = {M}") + lines(1),
             a="No. 9/5 is more than 1: 9/5 = 1 4/5. 6 + 1 4/5 = 7 4/5."),
        dict(stars=3, prompt="Find the missing number.", work=ffr("{B} 1/4 × 3 = 9 3/4"), a="3 (3 × 3 = 9, 1/4 × 3 = 3/4)"),
    ],
    exit=[
        dict(wide=True, prompt="Multiply 1 1/7 × 3. Break apart first.", work=ffr("1 1/7 × 3 = {M}"), a="3 3/7"),
        dict(wide=True, prompt="Multiply 3 × 2 2/5. Write a mixed number.", work=ffr("3 × 2 2/5 = {M}"), a="7 1/5 (6 + 6/5 = 6 + 1 1/5)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 3 · Multiply a mixed number by an integer"
L["guide_url"] = "https://drive.google.com/file/d/15ip-2ahlhlnN2fglUy7hmN2XHCx-fnOG/view"
L["guide"] = guide(
    one="Multiply a mixed number by an integer by breaking apart it into a whole and a fraction, multiplying each part, then adding: “I break apart ___ into ___ and ___. Whole × integer, fraction × integer, then add.”",
    dnm="multiply BOTH parts; a fraction part bigger than 1 is converted before adding (6 9/5 is not finished: 7 4/5).",
    model="A part-whole tree for the mixed number and bars of the lots.",
    avoid="Multiplying only the whole part. Always changing to an improper fraction when breaking apart is quicker.",
    strands=[], checks=["2/5 × 3 = 6/5.", "4 × 3 = 12.", "6/5 = 1 1/5."],
    gate="if fraction × integer (the last lesson) is not secure, reteach it first: every method here uses it.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split into parts"), ("integer", "a whole number")],
    words=["“Whole part and fraction part.”", "“Multiply both parts.”", "“Is the fraction part more than 1? Convert it.”"],
    routine="Break apart → whole × integer → fraction × integer → convert if more than 1 → add → say the mixed number.",
    route=["2 1/5 × 3 = 6 + 3/5 = 6 3/5.", "1 4/5 × 4 = 4 + 16/5 = 4 + 3 1/5 = 7 1/5.", "1 1/4 × 3 on bars: 15 quarters = 3 3/4."],
    ido_watch=["<b>2 1/5 × 3 = 6 1/5:</b> “Did you multiply the fraction part?”", "<b>Leaves 4 16/5:</b> “16 fifths is more than 1. Convert.”"],
    talk="A multiplies the whole part. B multiplies the fraction part. Together they add and check. Swap.",
    wedo_watch=["<b>Calls 6 1/4 true:</b> “Multiply both parts.”", "<b>Circles 3 9/24:</b> “The parts are still eighths. The bottom stays 8.”"],
    stuck="Draw the part-whole tree; write the whole part and the fraction part in the circles, then multiply each.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and part-whole mats on the tables. Grid areas: write each step.",
    skip="Protect: break apart, multiply both parts, add. Leave ★★★ 8 (missing number) for fast finishers.",
    exits=["1 1/7 × 3 = 3 3/7: breaks apart and multiplies both parts.", "3 × 2 2/5 = 7 1/5: converts a fraction part bigger than 1."],
    show="Show Talal's 6 9/5. “Is it finished? What do we do?”",
    stems="“I break apart ___ into ___ and ___.” “Whole × integer, fraction × integer, then add.” “___ is more than 1, so I convert it.”",
    support="Part-whole mats, fraction strips, the mixed numbers tool.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: mixed number, break apart and integer.",
                      point="A mixed number is a whole part and a fraction part. Each part is multiplied, because 3 lots of (2 and 1 fifth) is 3 lots of 2 and 3 lots of 1 fifth.",
                      ell="Point to each circle of the part-whole tree. Frame: “I break apart ___ into ___ and ___.”",
                      student="“I break apart 2 3/5 into 2 and 3 fifths.” Choral, partner, alone.",
                      tier2="Build 1 1/4 three times with fraction strips; group the wholes, then the quarters.")
finish_warm(L, [
    wcalc("9 × 6 =", "54", "Multiply", "fluency"),
    wcalc("702 − 348 =", "354", "Subtract", "last week"),
    Wm(fr("From 9:35 to 10:10 is {B} minutes."), "35", "How many minutes from 9:35 to 10:10?", "Time", "last month"),
    Wm(fr("Round 34,567 to the nearest 1,000. {B}"), "35,000", "Round 34,567 to the nearest 1,000.", "Rounding", "last term"),
], "A times table chart for box 1; base 10 for box 2; a clock for box 3; a number line for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we multiply a fraction by an integer.", "3 lots of 2 fifths: 6 fifths.", "Frame: “3 lots of 2 fifths is 6 fifths.”",
          "Fraction strips.", "Writing 6/15. Response: “Still fifths.”", tools=[FBAR(5, 6, 2)]),
        N("In this problem we multiply whole numbers.", "4 × 3 = 12.", "Frame: “4 times 3 is 12.”", "Times table chart.",
          "Writing 7 (added). Response: “The sign is times.”", tools=[{"k": "array", "rows": 4, "cols": 3, "showTotal": True}]),
        N("In this problem we convert 6 fifths.", "5 fifths = 1 whole; 1 fifth left: 1 1/5.", "Frame: “6 fifths is 1 whole and 1 fifth.”",
          "Mixed numbers tool.", "Writing 1 6/5. Response: “Take out 5 fifths for the whole.”",
          stuck="Gate: if fraction × integer is not secure, reteach the last lesson first.", tools=[MIX(6, 5)]),
    ],
    "ido": [
        N("In this problem we break apart and multiply.", "3 lots of 2 1/5 is 3 lots of 2 and 3 lots of 1/5, so we multiply both parts: 2 × 3 = 6 and 1/5 × 3 = 3/5. 6 3/5.", "Frame: “I break apart 2 1/5 into 2 and 1 fifth.”",
          "Part-whole tree with the 2 parts.", "Multiplying only the whole (6 1/5). Response: “Multiply both parts.”",
          steps="1. Break apart: 2 and 1/5. 2. 2 × 3 = 6. 3. 1/5 × 3 = 3/5. 4. Add: 6 3/5.", student="“Whole × integer, fraction × integer, then add.”", tools=[PW(2, 1, 5)]),
        N("In this problem the fraction part becomes more than 1.", "1 × 4 = 4; 4/5 × 4 = 16/5. 5 fifths make 1 whole, so 15 fifths are 3 wholes and 1 fifth is left: 3 1/5. Total 7 1/5.", "Frame: “16 fifths is more than 1, so I convert it.”",
          "Mixed numbers tool for 16 fifths.", "Writing 4 16/5. Response: “Is 16 fifths more than 1? Convert.”",
          steps="1. Break apart: 1 and 4/5. 2. 1 × 4 = 4. 3. 4/5 × 4 = 16/5. 4. 16/5 = 3 1/5. 5. 4 + 3 1/5 = 7 1/5.", tools=[MIX(16, 5), PW(1, 4, 5)]),
        N("In this problem we use bars.", "3 lots of 5 quarters = 15 quarters = 3 3/4.", "Frame: “15 quarters is 3 wholes and 3 quarters.”",
          "Fraction strips in 3 colors.", "Counting wholes only (3). Response: “Count the quarters left.”",
          steps="1. Count the colored quarters: 15. 2. 4 quarters = 1 whole. 3. 3 wholes, 3 quarters left. 4. 3 3/4.", tools=[FBAR(4, 15, 4)]),
    ],
    "wedo": [
        N("In this problem we break apart and multiply.", "1 × 3 = 3; 2/7 × 3 = 6/7; 3 6/7.", "Frame: “Whole × 3, fraction × 3.”", "Part-whole tree.",
          "Writing 3 2/7. Response: “Multiply the fraction part too.”", tools=[PW(1, 2, 7)]),
        N("In this problem the fraction part is more than 1.", "2 × 2 = 4; 3/4 × 2 = 6/4 = 1 2/4; 5 2/4.", "Frame: “6 quarters is 1 and 2 quarters.”",
          "Fraction strips: 6 quarters.", "Writing 4 6/4. Response: “Convert, then add.”", tools=[MIX(6, 4)]),
        N("In this problem we check 2 sentences.", "Row 1 is true. Row 2 is false: the fraction part was not multiplied (6 3/4).", "Teach: True = right. False = not right.",
          "Break apart each on a tree first.", "Calling row 2 true. Response: “What is 1 quarter × 3?”", tools=[PW(2, 1, 4)]),
        N("In this problem we choose 3 × 1 3/8.", "3 + 9/8 = 3 + 1 1/8 = 4 1/8: b).", "Read the 4 choices aloud.", "Mixed numbers tool for 9 eighths.",
          "Circling 3 9/24. Response: “The parts are still eighths. The bottom stays 8.”", tools=[MIX(9, 8)]),
    ],
    "youdo": [
        N("In this problem we break apart and multiply.", "1 × 4 = 4; 1/6 × 4 = 4/6; 4 4/6.", "Frame: “I break apart 1 1/6 into 1 and 1 sixth.”", "Part-whole tree.",
          "Writing 4 1/6. Response: “Multiply both parts.”", steps="1. Break apart. 2. 1 × 4 = 4. 3. 1/6 × 4 = 4/6. 4. Add: 4 4/6.",
          tell="“Multiply both parts.”", tools=[PW(1, 1, 6)]),
        N("In this problem we multiply a mixed number.", "2 × 3 = 6; 1/9 × 3 = 3/9; 6 3/9.", "Frame: “Whole × 3, fraction × 3.”", "Draw the tree in the margin.",
          "Writing 6 1/9. Response: “Multiply the fraction part.”", steps="1. Break apart: 2 and 1/9. 2. 6. 3. 3/9. 4. 6 3/9.",
          tell="“Break apart in your head or draw the tree.”", tools=[PW(2, 1, 9)]),
        N("In this problem we use bars.", "3 lots of 3 halves = 9 halves = 4 1/2.", "Frame: “9 halves is 4 and 1 half.”", "Fraction strips in halves.",
          "Writing 3 1/2. Response: “Count all the halves.”", steps="1. Count the colored halves: 9. 2. 2 halves = 1. 3. 4 wholes, 1 half. 4. 4 1/2.",
          tell="“Count the parts. Make wholes.”", tools=[FBAR(2, 9, 5)]),
        N("In this problem we solve a 2-step word problem.", "2 × 4 = 8; 2/5 × 4 = 8/5 = 1 3/5; 9 3/5 m.", "Frame: “4 lots of 2 2/5 is ___.”",
          "Draw the part-whole tree on the grid.", "Writing 8 8/5. Response: “8 fifths is more than 1.”",
          steps="1. Break apart: 2 and 2/5. 2. 2 × 4 = 8. 3. 2/5 × 4 = 8/5 = 1 3/5. 4. 8 + 1 3/5 = 9 3/5 m.", tell="“Break apart, multiply, convert, add.”",
          tools=[PW(2, 2, 5), MIX(8, 5)]),
        N("In this problem the fraction part is more than 1.", "1 × 3 = 3; 3/4 × 3 = 9/4 = 2 1/4; 5 1/4.", "Frame: “9 quarters is 2 and 1 quarter.”",
          "Mixed numbers tool for 9 quarters.", "Writing 3 9/4. Response: “Convert, then add.”",
          steps="1. 3/4 × 3 = 9/4. 2. 9/4 = 2 1/4. 3. Whole: 1 × 3 = 3. 4. 3 + 2 1/4 = 5 1/4.", tell="“Check: is the fraction part more than 1?”", tools=[MIX(9, 4)]),
        N("In this problem we choose 4 × 1 2/3.", "4 + 8/3 = 4 + 2 2/3 = 6 2/3: c).", "Read the 4 choices aloud.", "Work it on the grid first.",
          "Circling 4 8/12. Response: “The parts are still thirds. The bottom stays 3.”", steps="1. 4 × 1 = 4. 2. 4 × 2/3 = 8/3 = 2 2/3. 3. 6 2/3. 4. Circle c.",
          tell="“Find the answer first. Then look.”", tools=[MIX(8, 3)]),
        N("In this problem we check Talal's answer.", "6 9/5 is not finished: 9/5 = 1 4/5, so 7 4/5.", "Frame: “Talal's answer is not finished because ___.”",
          "Mixed numbers tool for 9 fifths.", "Saying it is finished. Response: “Is 9 fifths more than 1?”",
          steps="1. 9/5 = 1 4/5. 2. 6 + 1 4/5 = 7 4/5. 3. Explain.", tell="“A fraction part must be less than 1.”", reveals="Converts a fraction part bigger than 1.", tools=[MIX(9, 5)]),
        N("In this problem we find a missing whole number.", "? × 3 = 9, so the whole part is 3; 1/4 × 3 = 3/4 checks.", "Frame: “___ × 3 = 9.”",
          "Times table chart.", "Writing 6 (9 − 3). Response: “It is ×, not +.”", steps="1. The whole parts: ? × 3 = 9. 2. 3. 3. Check the fraction part: 3/4.",
          tell="“Use a times table fact.”", tools=[{"k": "multchart", "hit": [3, 3]}, MIX(3, 4, whole=3)]),
    ],
    "exit": [
        N("In this problem we break apart and multiply.", "3 + 3/7 = 3 3/7.", "Read it aloud.", "Allow a part-whole tree.",
          "Writing 3 1/7. Note it; reteach multiplying both parts.", reveals="Breaks apart and multiplies both parts."),
        N("In this problem the fraction part is more than 1.", "6 + 6/5 = 6 + 1 1/5 = 7 1/5.", "Read it aloud.", "Allow the mixed numbers tool.",
          "Writing 6 6/5. Note it; reteach converting before adding.", reveals="Converts a fraction part bigger than 1."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


_D1 = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth"}
_DW = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths"}


def _mx(w, n, d, k):
    """support card for w n/d × k: k lots of fraction strips, wholes together, parts together, convert, add."""
    parts = n * k; extra_w, left = divmod(parts, d); tot_w = w * k + extra_w
    dw = _DW[d]
    ans = f"{tot_w} {left}/{d}" if left else f"{tot_w}"
    c = [f"Build {w} {n}/{d} with fraction strips: {w} whole strip{'s' if w > 1 else ''} and {n} {dw if n > 1 else _D1[d]} piece{'s' if n > 1 else ''}. Make {k} of them.",
         f"Put the wholes together: {w} × {k} = {w * k}. Put the {dw} together: {n} × {k} = {parts} {dw}."]
    if extra_w: c.append(f"{d} {dw} make 1 whole: {parts} {dw} = {extra_w} whole{'s' if extra_w > 1 else ''}" + (f" and {left} {dw if left > 1 else _D1[d]}." if left else "."))
    c.append(f"Count all: {ans}.")
    v = [f"Part-whole tree: {w} {n}/{d} splits into {w} and {n}/{d}.", f"{w} × {k} = {w * k}. {n}/{d} × {k} = {parts}/{d}" + (f" = {extra_w} {left}/{d}." if extra_w and left else (f" = {extra_w}." if extra_w else ".")),
         f"Add: {ans}."]
    return _sup(c, v, f"“{k} lots of {w} {n}/{d} is {k} lots of {w} and {k} lots of {n}/{d}. Multiply both parts.”",
                [PW(w, n, d), MIX(parts, d), FBAR(d, (w * d + n) * k)])


_add_support(L, {
    "prereq": [
        _sup(["Take 3 lots of 2 fifth pieces.", "Count the fifths: 6 fifths."], ["Fraction bar in fifths: shade 2, 2 and 2: 6/5."], "“3 lots of 2 fifths is 6 fifths. Still fifths.”",
             [FBAR(5, 6, 2), {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 5, "labels": "all", "jumps": [[0, "2/5", "2/5"], ["2/5", "4/5", "2/5"], ["4/5", "6/5", "2/5"]]}]),
        _sup(["Make 4 rows of 3 counters.", "Count in 3s: 3, 6, 9, 12."], ["Draw a 4 by 3 array."], "“4 groups of 3 is 12.”", [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}]),
        _sup(["Take 6 fifth pieces.", "Make 1 whole strip with 5 of them.", "1 fifth is left: 1 1/5."], ["Fraction bars in fifths: 1 full bar and 1 fifth."],
             "“5 fifths make 1 whole.”", [MIX(6, 5), FBAR(5, 6)]),
    ],
    "ido": [_mx(2, 1, 5, 3), _mx(1, 4, 5, 4), _mx(1, 1, 4, 3)],
    "wedo": [_mx(1, 2, 7, 3), _mx(2, 3, 4, 2),
             _sup(["Row 1: build 1 1/3 twice: 2 wholes and 2 thirds. True.", "Row 2: build 2 1/4 three times: 6 wholes and 3 quarters, not 6 1/4. False."],
                  ["Two part-whole trees. Multiply both parts each time."], "“Multiply both parts. Did they multiply the fraction part?”", [PW(1, 1, 3), PW(2, 1, 4), MIX(27, 4)]),
             _mx(1, 3, 8, 3)],
    "youdo": [_mx(1, 1, 6, 4), _mx(2, 1, 9, 3), _mx(1, 1, 2, 3), _mx(2, 2, 5, 4), _mx(1, 3, 4, 3), _mx(1, 2, 3, 4),
              _sup(["Build 2 3/5 three times: 6 wholes and 9 fifths.", "9 fifths: make 1 whole from 5 of them. 4 fifths left.", "7 wholes and 4 fifths: 7 4/5."],
                   ["Mixed numbers tool: 9 fifths = 1 4/5.", "6 + 1 4/5 = 7 4/5."], "“A fraction part must be less than 1. 9 fifths is more than 1, so convert it.”",
                   [MIX(9, 5), PW(2, 3, 5)]),
              _sup(["Build 3 lots of ? wholes and 1 quarter.", "The quarters: 3 quarters. Then the wholes must make 9: 3 lots of 3.", "The missing number is 3."],
                   ["Part-whole: 9 3/4 = 9 and 3/4. 9 = ? × 3, so ? = 3."], "“The wholes make 9. What times 3 is 9?”",
                   [{"k": "multchart", "hit": [3, 3]}, MIX(3, 4, whole=3)])],
    "exit": [_mx(1, 1, 7, 3), _mx(2, 2, 5, 3)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 54.", "Write 54."],
       point="9 sixes is 1 six less than 10 sixes: 60 − 6 = 54.", ell="Frame: “9 × 6 = 54.”", tier2="Count in 6s on a multiplication chart.",
       watch="Writing 56 or 45. Response: “Count 9 groups of 6.”", tools=[{"k": "multchart", "hit": [9, 6]}],
       support=_sup(["Make 9 rows of 6 counters.", "5 rows: 30. 4 rows: 24. 54."], ["Draw a 9 by 6 array split after 5 rows."],
                    "“5 sixes and 4 sixes make 9 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we subtract 702 − 348.", steps=["Ones: 2 − 8 cannot. No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "12 − 8 = 4. Tens: 9 − 4 = 5.", "Hundreds: 6 − 3 = 3. Write 354."],
       point="When a place has 0, we exchange from the next place first.", ell="Frame: “702 − 348 = 354.”", tier2="Count up from 348: 52 to 400, then 302 to 702.",
       watch="Writing 446 (bottom from top). Response: “Exchange first.”", tools=[{"k": "column", "op": "-", "a": 702, "b": 348}],
       support=_sup(["Build 702 with base 10.", "Swap 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take 348 away. Read 354."],
                    ["Number line: from 348 jump 52 to 400, then 302 to 702. 52 + 302 = 354."], "“We exchange when there are not enough.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}, {"k": "numberline", "from": 340, "to": 710, "open": True, "jumps": [[348, 400, "52"], [400, 702, "302"]]}])),
    gd(intro="In this box we find the time from 9:35 to 10:10.", steps=["9:35 to 10:00: 25 minutes.", "10:00 to 10:10: 10 minutes.", "25 + 10 = 35."],
       point="Jump to the next hour first, then on: 25 + 10 = 35 minutes.", ell="Frame: “From 9:35 to 10:10 is 35 minutes.”", tier2="Move the minute hand on a clock in 5s.",
       watch="Writing 75 (1,010 − 935). Response: “60 minutes in an hour. Jump to 10:00 first.”", tools=[{"k": "clock", "time": "9:35", "to": "10:10"}],
       support=_sup(["Set a clock to 9:35.", "Move to 10:00: 5 jumps of 5 = 25.", "Move to 10:10: 2 jumps = 10. 35 minutes."], ["Time line: 9:35, jump 25 to 10:00, jump 10 to 10:10."],
                    "“Jump to the next hour first.”", [{"k": "clock", "time": "9:35", "to": "10:10"}])),
    gd(intro="In this box we round 34,567 to the nearest 1,000.", steps=["34,567 is between 34,000 and 35,000.", "The hundreds digit is 5: halfway or more.", "Write 35,000."],
       point="34,567 is past the middle (34,500), so it is closer to 35,000.", ell="Frame: “34,567 is closer to 35,000.”", tier2="Mark it on a 34,000 to 35,000 number line.",
       watch="Writing 34,000 or 30,000. Response: “Nearest 1,000: is it past 34,500?”", tools=[{"k": "numberline", "from": 34000, "to": 35000, "step": 100, "marks": [34567]}],
       support=_sup(["Build 34,567 with counters.", "Is it nearer 34 thousands or 35 thousands? It has 5 hundreds: past half."],
                    ["Number line 34,000 to 35,000 in 100s. Mark 34,500 and 34,567."], "“Past the middle, so round up.”",
                    [{"k": "numberline", "from": 34000, "to": 35000, "step": 100, "marks": [34500, 34567]}])),
]

L["student_intro"] = "In this lesson we will multiply a mixed number by a whole number. We multiply the whole number part and the fraction part, then add."


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "6"}],
        [{"k": "column", "op": "-", "a": 702, "b": 348}, {"k": "base10", "a": 702, "b": 348, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}],
        [{"k": "clock", "time": "9:35", "to": "10:10"}, {"k": "timeline", "start": "9:35", "end": "10:10", "ticks": 5}],
        [{"k": "numberline", "from": 34000, "to": 35000, "step": 100, "marks": [34567]}, {"k": "pvchart", "digits": 34567}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "den": 5, "labels": "all", "jumps": [[0, "2/5", "2/5"], ["2/5", "4/5", "2/5"], ["4/5", "6/5", "2/5"]]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 3, "split": "place"}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        [{"k": "mixedfrac", "num": 6, "den": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "6/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 6}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": "2 1/5", "parts": [2, "1/5"]}, {"k": "numberline", "from": 0, "to": 7, "den": 5, "labels": "ends", "jumps": [[0, "2 1/5", "2 1/5"], ["2 1/5", "4 2/5", "2 1/5"], ["4 2/5", "6 3/5", "2 1/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 33}],
        [{"k": "mixedfrac", "num": 16, "den": 5}, {"k": "numberline", "from": 0, "to": 8, "den": 5, "labels": "ends", "jumps": [[0, "1 4/5", "1 4/5"], ["1 4/5", "3 3/5", "1 4/5"], ["3 3/5", "5 2/5", "1 4/5"], ["5 2/5", "7 1/5", "1 4/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 36}],
        [{"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "jumps": [[0, "1 1/4", "1 1/4"], ["1 1/4", "2 2/4", "1 1/4"], ["2 2/4", "3 3/4", "1 1/4"]]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": "1 2/7", "parts": [1, "2/7"]}, {"k": "numberline", "from": 0, "to": 4, "den": 7, "labels": "ends", "jumps": [[0, "1 2/7", "1 2/7"], ["1 2/7", "2 4/7", "1 2/7"], ["2 4/7", "3 6/7", "1 2/7"]]}, {"k": "fractionbar", "den": 7, "shaded": 27}],
        [{"k": "mixedfrac", "num": 6, "den": 4}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": "ends", "jumps": [[0, "2 3/4", "2 3/4"], ["2 3/4", "5 2/4", "2 3/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 22}],
        [{"k": "partwhole", "whole": "2 1/4", "parts": [2, "1/4"]}, {"k": "numberline", "from": 0, "to": 7, "den": 4, "labels": "ends", "marks": [{"at": "27/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 27, "bars": 7}],
        [{"k": "mixedfrac", "num": 9, "den": 8}, {"k": "numberline", "from": 0, "to": 5, "den": 8, "labels": "ends", "jumps": [[0, "1 3/8", "1 3/8"], ["1 3/8", "2 6/8", "1 3/8"], ["2 6/8", "4 1/8", "1 3/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 33}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": "1 1/6", "parts": [1, "1/6"]}, {"k": "numberline", "from": 0, "to": 5, "den": 6, "labels": "ends", "jumps": [[0, "1 1/6", "1 1/6"], ["1 1/6", "2 2/6", "1 1/6"], ["2 2/6", "3 3/6", "1 1/6"], ["3 3/6", "4 4/6", "1 1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 28}],
        [{"k": "partwhole", "whole": "2 1/9", "parts": [2, "1/9"]}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "3/9"}]}, {"k": "fractionbar", "den": 9, "shaded": 57}],
        [{"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}, {"k": "numberline", "from": 0, "to": 5, "den": 2, "labels": "ends", "jumps": [[0, "1 1/2", "1 1/2"], ["1 1/2", 3, "1 1/2"], [3, "4 1/2", "1 1/2"]]}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}],
        [{"k": "partwhole", "whole": "2 2/5", "parts": [2, "2/5"]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "8/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 48}],
        [{"k": "mixedfrac", "num": 9, "den": 4}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": "ends", "jumps": [[0, "1 3/4", "1 3/4"], ["1 3/4", "3 2/4", "1 3/4"], ["3 2/4", "5 1/4", "1 3/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 21}],
        [{"k": "mixedfrac", "num": 8, "den": 3}, {"k": "numberline", "from": 0, "to": 7, "den": 3, "labels": "ends", "jumps": [[0, "1 2/3", "1 2/3"], ["1 2/3", "3 1/3", "1 2/3"], ["3 1/3", 5, "1 2/3"], [5, "6 2/3", "1 2/3"]]}, {"k": "fractionbar", "den": 3, "shaded": 20}],
        [{"k": "mixedfrac", "num": 9, "den": 5}, {"k": "numberline", "from": 0, "to": 8, "den": 5, "labels": "ends", "jumps": [[0, "2 3/5", "2 3/5"], ["2 3/5", "5 1/5", "2 3/5"], ["5 1/5", "7 4/5", "2 3/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 9, "bars": 2}],
        [{"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "15/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}, {"k": "multchart", "hit": [3, 3]}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": "1 1/7", "parts": [1, "1/7"]}, {"k": "numberline", "from": 0, "to": 4, "den": 7, "labels": "ends", "jumps": [[0, "1 1/7", "1 1/7"], ["1 1/7", "2 2/7", "1 1/7"], ["2 2/7", "3 3/7", "1 1/7"]]}, {"k": "fractionbar", "den": 7, "shaded": 24}],
        [{"k": "partwhole", "whole": "2 2/5", "parts": [2, "2/5"]}, {"k": "numberline", "from": 0, "to": 8, "den": 5, "labels": "ends", "jumps": [[0, "2 2/5", "2 2/5"], ["2 2/5", "4 4/5", "2 2/5"], ["4 4/5", "7 1/5", "2 2/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 36}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ([{"k": "base10", "a": 702, "b": 348, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "702"}], {"k": "numberline", "from": 340, "to": 710, "open": True, "jumps": [[348, 400, "52"], [400, 702, "302"]]}),
        ({"k": "clock", "time": "9:35", "to": "10:10"}, [{"k": "timeline", "start": "9:35", "end": "10:10", "ticks": 5}, {"k": "clock", "time": "9:35", "to": "10:10"}]),
        ({"k": "pvchart", "digits": 34567}, {"k": "numberline", "from": 34000, "to": 35000, "step": 100, "marks": [34500, 34567]}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "mixedfrac", "num": 6, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 6}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 33}], {"k": "partwhole", "whole": "2 1/5", "parts": [2, "1/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 36}], {"k": "partwhole", "whole": "1 4/5", "parts": [1, "4/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}], {"k": "partwhole", "whole": "1 1/4", "parts": [1, "1/4"]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 27}], {"k": "partwhole", "whole": "1 2/7", "parts": [1, "2/7"]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 22}], {"k": "partwhole", "whole": "2 3/4", "parts": [2, "3/4"]}),
        ({"k": "partwhole", "whole": "1 1/3", "parts": [1, "1/3"]}, {"k": "partwhole", "whole": "1 1/3", "parts": [1, "1/3"]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 33}], {"k": "partwhole", "whole": "1 3/8", "parts": [1, "3/8"]}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 4}}, {"k": "fractionbar", "den": 6, "shaded": 28}], {"k": "partwhole", "whole": "1 1/6", "parts": [1, "1/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 3}}, {"k": "fractionbar", "den": 9, "shaded": 57}], {"k": "partwhole", "whole": "2 1/9", "parts": [2, "1/9"]}),
        ([{"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 2}}, {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}], {"k": "partwhole", "whole": "1 1/2", "parts": [1, "1/2"]}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 48}], {"k": "partwhole", "whole": "2 2/5", "parts": [2, "2/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 21}], {"k": "partwhole", "whole": "1 3/4", "parts": [1, "3/4"]}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 20}], {"k": "partwhole", "whole": "1 2/3", "parts": [1, "2/3"]}),
        ({"k": "mixedfrac", "num": 9, "den": 5}, {"k": "partwhole", "whole": "2 3/5", "parts": [2, "3/5"]}),
        ({"k": "multchart", "hit": [3, 3]}, {"k": "mixedfrac", "num": 3, "den": 4, "whole": 3}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 3}}, {"k": "fractionbar", "den": 7, "shaded": 24}], {"k": "partwhole", "whole": "1 1/7", "parts": [1, "1/7"]}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 36}], {"k": "partwhole", "whole": "2 2/5", "parts": [2, "2/5"]}),
    ],
})
# ---- end best tools ----
