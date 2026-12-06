"""Grade 2 · Unit fractions of a set of objects.
Sources: WRM Y3 Summer Block 1 (Fractions B) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counters on plates, bar models split into equal parts
with counters or numbers, arrays split into rows, base 10 shared into 2 equal parts, big and uncluttered for SPED / ELL
students. Fractions are always stacked (never a slash). Test formats added: multiple choice, explain why, missing numbers
and multi-step problems with a working grid. Year build yb36 (24 Nov)."""
import svg
from defs.g1_recognise_half_and_two_quarters import stack
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, choices, labeled, cbar, array,
                        plates, numbar, bar_parts, dtable, SF)

U = lambda d: SF(1, d)
WORD = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 8: "eighth", 10: "tenth"}


def of(d, n, box="{B}"):
    """a stacked unit fraction "of n =" line with an answer box."""
    return big(f"{U(d)} of {n} = {box}")


def base10_parts(tens, ones, parts=2):
    """the same tens and ones drawn in each of `parts` boxes (sharing base 10)."""
    pics = [svg.base10(tens, ones) for _ in range(parts)]
    return labeled(pics, gap=40, fs=1)


WARM4 = [
    calc("15 ÷ 5 =", "3", "Division", "fluency"),
    Wm(wq("What fraction is shaded?", bar_parts(3, 1, w=240, h=70)) + fr("1/{S}"), "1 third", "What fraction is shaded?", "Fractions", "last week"),
    calc("6 × 2 =", "12", "Multiplication", "last month"),
    calc("45 + 30 =", "75", "Addition", "last term"),
]

L = dict(
    id="G2_Unit_fractions_of_a_set_of_objects", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "barmodel", "fractionbar", "pv10"],
    grade="Grade 2",
    title="Unit fractions of a set of objects",
    ican="I can find a unit fraction of a set. I divide by the bottom number.",
    ccss="3.NF.A.1, 3.OA.A.2",
    wrm="WRM Year 3 · Summer Block 1 · Step 4",
    prereq=[
        dict(q=big("12 ÷ 4 = {B}"), a="3", slide="12 ÷ 4 = ___", calc=True),
        dict(q=wq("Draw 12 counters on 3 plates. Make the groups equal.", plates([0, 0, 0], empty=True)), a="4 on each plate",
             slide="Share 12 counters onto 3 plates. Make the groups equal."),
        dict(q=wq(f"Look at {U(4)}.") + fr("The whole is in {S} equal parts."), a="4", slide="1 quarter: the whole is in how many equal parts?"),
    ],
    intro=dict(
        vocab=[("whole", "all of the set"), ("equal parts", "the same number in each part"), ("divide", "share into equal parts")],
        svg=cbar(4, fill=[3, 3, 3, 3], whole=12, r=12),
        rule="The bottom number tells how many equal parts. Divide the whole set by it. 1 part is the answer: 12 ÷ 4 = 3, so 1 quarter of 12 is 3.",
        stem="The whole is divided into ___ equal parts. There are ___ in each part.",
    ),
    ido=[
        dict(prompt="Eva has 12 cars. Find 1 quarter of the cars.", svg=cbar(4, fill=[3, 3, 3, 3], whole=12, r=12),
             work=fr("12 ÷ 4 = {S}") + of(4, 12), a="12 ÷ 4 = 3, so 1 quarter of 12 is 3.",
             notes="SAY: “The bottom number is 4: 4 equal parts.” Share 12 into the 4 parts: 3 in each. “12 ÷ 4 = 3, so 1 quarter of 12 is 3.”"),
        dict(prompt="Find 1 third of 12.", svg=cbar(3, fill=[4, 4, 4], whole=12, r=12), work=fr("12 ÷ 3 = {S}") + of(3, 12), a="4",
             notes="SAY: “Thirds: 3 equal parts.” 12 ÷ 3 = 4. Compare: 1 quarter of 12 is 3, 1 third is 4."),
        dict(prompt="Find 1 half of 84. Use base 10.", svg=base10_parts(4, 2), work=of(2, 84), a="42",
             notes="Share 8 tens into 2 parts: 4 tens each. Share 4 ones: 2 each. 42 in each part."),
    ],
    wedo=[
        dict(prompt="Find 1 fifth of 15.", svg=array(5, 3, split="rows", ring=(0, 1), r=13, gap=8), work=of(5, 15), a="3",
             notes="5 equal rows: fifths. Count 1 row: 3. “15 ÷ 5 = 3.”"),
        dict(prompt="Complete the table.", svg=dtable(["Fraction", "Divide by", "Answer"], [["half of 6", 2, 3], ["quarter of 8", None, None]], widths=[250, 190, 160], rh=72, fs=34, hfs=30),
             a="1 quarter of 8: divide by 4, answer 2", notes="ASK: “What do we divide by for a quarter?” (4.) 8 ÷ 4 = 2."),
        dict(prompt="Dexter says: “To find 1 half, I divide by 2.” Do you agree? Circle.", svg=plates([3, 3], r=13), work=yes_no(),
             a="Yes. Half means 2 equal parts, so divide by 2.", notes="Share 6 onto 2 plates: 3 each. 6 ÷ 2 = 3: the same as half of 6."),
        dict(prompt="Which is greater? Circle.", svg=stack(cbar(3, fill=[5, 5, 5], r=13, bw=150), cbar(5, fill=[3, 3, 3, 3, 3], r=13, bw=90), gap=22),
             work=choices([f"{U(3)} of 15", f"{U(5)} of 15"]), a="1 third of 15 (5 is more than 3)",
             notes="1 third of 15 = 5. 1 fifth of 15 = 3. Fewer parts means bigger parts."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1 third of 9.", svg=plates([3, 3, 3], ring=(0,), r=13), work=of(3, 9), a="3"),
        dict(stars=1, prompt="Find 1 half of 16.", svg=cbar(2, fill=[8, 8], r=10), work=of(2, 16), a="8"),
        dict(stars=1, prompt="Find 1 quarter of 20. Write the number in each part.", svg=numbar(4, whole=20, w=340), work=of(4, 20), a="5"),
        dict(stars=2, prompt="Find 1 fifth of 30.", svg=numbar(5, whole=30, w=360), work=fr("30 ÷ 5 = {S}") + of(5, 30), a="6"),
        dict(stars=2, prompt="Find 1 third of 36. Use base 10.", svg=base10_parts(1, 2, 3), work=of(3, 36), a="12"),
        dict(stars=2, prompt="Complete.", svg=numbar(2, ["30", None], whole="?", w=300), work=big(f"{U(2)} of {{B}} = 30"), a="60"),
        dict(stars=3, prompt="Which is greater: 1 third of 24 or 1 quarter of 24? Explain why.", work=True,
             a="1 third of 24 = 8. 1 quarter of 24 = 6. 1 third is greater."),
        dict(stars=3, prompt="Rosie has 1 third of 24 counters. Amir has 1 quarter of 24 counters. Find how many they have in total.", work=True,
             a="24 ÷ 3 = 8. 24 ÷ 4 = 6. 8 + 6 = 14 counters."),
    ],
    exit=[
        dict(wide=True, prompt="Find 1 fifth of 20.", svg=numbar(5, whole=20, w=360), work=of(5, 20), a="4"),
        dict(wide=True, prompt="Complete.", svg=numbar(3, ["6", None, None], whole="?", w=330), work=big(f"{U(3)} of {{B}} = 6"), a="18"),
    ],
)
L["student_intro"] = "In this lesson we will find a unit fraction of a set. We divide the set into equal parts."
finish_warm(L, WARM4, "Share 12 counters onto 4 plates; fold a paper strip in 3; make 6 pairs of cubes; build 45 with base 10.")

# ---------- Guide D (Y3 Sum B1 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 4 · Unit fractions of a set of objects"
L["guide_url"] = "https://drive.google.com/file/d/1Uzyy3pDTu_rsai_pHCbr2e-McOuAOynm/view"
L["guide"] = guide(
    one="To find a unit fraction of a set, divide the set by the bottom number: 1 part is the answer: “The whole is divided into ___ equal parts. There are ___ in each part.”",
    dnm="the bottom number is how many equal parts, so we DIVIDE by it. The answer is ONE part, not the whole. The parts must be equal.",
    model="A bar model split into equal parts with counters (or base 10) dealt into it.",
    avoid="Non-unit fractions (2 thirds of a set: next lesson). Bottom numbers beyond the known tables.",
    strands=["division (fluency)", "fractions (last week)", "multiplication (last month)", "addition (last term)"],
    checks=["12 ÷ 4 = 3.", "12 counters on 3 plates: 4 each.", "1 quarter: the whole is in 4 equal parts."],
    gate="fraction of a set rests on division: if equal groups or tables are not secure, run the instructional assistant pre-teach (12 counters into 2, 3, 4 and 6 equal groups).",
    vocab=[("whole", "all of the set"), ("equal parts", "the same number in each part"), ("divide", "share into equal parts")],
    words=["“What is the whole?”", "“How many equal parts is the whole divided into?”", "“12 ÷ 4 = 3, so what is 1 quarter of 12?”"],
    routine="Read it, deal it into equal parts, say “___ in each part”, write it.",
    route=["Name the whole (the whole set).", "Read the bottom number: how many equal parts.", "Divide the set into that many parts.",
           "Count 1 part: the answer.", "Say the link: 12 ÷ 4 = 3, so 1 quarter of 12 is 3. Then bigger numbers with base 10."],
    ido_watch=["<b>Writes the whole (12):</b> “The answer is ONE part.”", "<b>Divides by the wrong number:</b> “The bottom number tells how many parts.”"],
    talk="Partner A deals counters into the parts. Partner B says “The whole is divided into ___ equal parts. There are ___ in each part.” Swap.",
    wedo_watch=["<b>Thinks 1 fifth is bigger than 1 third (5 is bigger):</b> “More parts means smaller parts.”",
                "<b>Divides 8 by 2 for a quarter:</b> “A quarter: 4 equal parts.”"],
    stuck="Use small friendly sets (6, 8, 12) with counters, then return to the bigger number.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, plates and base 10 on the tables. Read each question aloud.",
    skip="Protect: 1 part of n equal parts = set ÷ n. Leave the base 10 and ★★★ problems until small sets are secure.",
    exits=["1 fifth of 20 = 4: divides by the bottom number.", "1 third of 18 = 6: works back from 1 part to the whole."],
    show="Show 15 counters. “Find 1 fifth. How do you know?” (5 equal parts, 3 in each: 15 ÷ 5 = 3.)",
    stems="“The whole is divided into ___ equal parts.” “There are ___ in each part.” “To find 1 ___ of a set, I divide by ___.”",
    support="Counters, paper plates, base 10, paper bar strips, a multiplication chart (read down the columns).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: whole, equal parts, divide.",
                      point="The bottom number tells how many equal parts, so dividing the set by it gives the size of 1 part: 1 quarter of 12 = 12 ÷ 4 = 3.",
                      ell="Pre-teach 3 words with counters: whole (sweep the set), equal parts (deal them out), divide. Frame: “There are ___ in each part.”",
                      student="“The whole is divided into 4 equal parts. There are 3 in each part.” Rehearse: choral, partner, on your own.",
                      tier2="Deal real counters into a paper bar with the parts drawn before any division fact.",
                      watch="Students who report the whole. Response: “Point to ONE part.”")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "item": "counters"}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
attach(L, {
    "prereq": [
        N("In this problem we divide 12 by 4.", "12 shared into 4 equal groups is 3 in each.", ["Share 12 into 4 groups.", "3 in each.", "Write 3."], "Frame: “12 divided by 4 is 3.”",
          "12 counters on 4 plates.", "Writing 8 (12 − 4). Response: “Divide: share into 4 groups.”", tools=[EG(4, 3)],
          stuck="Gate: if division facts are not secure, run the instructional assistant pre-teach (12 counters into equal groups)."),
        N("In this problem we share 12 onto 3 plates.", "Dealing one at a time makes 3 equal groups of 4.", ["Draw 1 on each plate.", "Go round again.", "Stop at 12: 4 each."],
          "Frame: “4 on each plate.”", "Real counters.", "Drawing 12 on one plate. Response: “Share them.”", tools=[EG(3, 4)]),
        N("In this problem we read the bottom number.", "The bottom number 4 means the whole is in 4 equal parts.", ["Look at the bottom number: 4.", "Write 4."],
          "Frame: “The whole is in 4 equal parts.”", "Fold a paper strip into 4.", "Writing 1 (the top). Response: “The bottom tells the parts.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1}]),
    ],
    "ido": [
        N("In this problem we find 1 quarter of 12 cars.", "4 equal parts of 12: 3 in each, so 12 ÷ 4 = 3.",
          ["The whole is 12.", "The bottom number is 4: 4 equal parts.", "Deal 12 into 4 parts: 3 each.", "12 ÷ 4 = 3."], "Frame: “The whole is divided into 4 equal parts. There are 3 in each part.”",
          "Deal 12 real counters into a paper bar.", "Writing 12 or 4. Response: “The answer is ONE part.”", say="“How many equal parts is the whole divided into?”",
          student="“12 ÷ 4 = 3, so 1 quarter of 12 is 3.”", tools=[SH(12, 4), EG(4, 3)]),
        N("In this problem we find 1 third of 12.", "3 equal parts of 12: 4 in each.", ["Bottom number 3: 3 parts.", "12 ÷ 3 = 4.", "1 third of 12 is 4."],
          "Frame: “There are 4 in each part.”", "Deal counters into 3 parts.", "Writing 3 (confusing with quarters). Response: “How many parts?”", say="“12 ÷ 3 = 4, so 1 third of 12 is 4.”",
          tools=[SH(12, 3)]),
        N("In this problem we find 1 half of 84 with base 10.", "Share the tens, then the ones: 4 tens and 2 ones in each half: 42.",
          ["Share 8 tens into 2: 4 tens each.", "Share 4 ones into 2: 2 each.", "Each part: 42."], "Frame: “1 half of 84 is 42.”",
          "Real base 10: 8 rods and 4 cubes on 2 plates.", "Writing 44 (halving only the tens). Response: “Share the ones too.”", tools=[{"k": "bundles", "tens": 8, "ones": 4}, SH(84, 2)]),
    ],
    "wedo": [
        N("In this problem we find 1 fifth of 15.", "5 equal rows of 3: 1 row is 1 fifth.", ["5 rows: fifths.", "Count 1 row: 3.", "15 ÷ 5 = 3."],
          "Partner A counts the rows, partner B counts 1 row.", "Cover 4 rows with a card.", "Writing 5. Response: “How many in 1 row?”", tools=[SH(15, 5)]),
        N("In this problem we complete a table.", "A quarter means 4 equal parts, so divide 8 by 4: 2.", ["Half: divide by 2.", "Quarter: divide by 4.", "8 ÷ 4 = 2."],
          "Frame: “For 1 quarter, I divide by 4.”", "Counters on 4 plates.", "Writing 2 in “divide by”. Response: “How many parts in a quarter?”", tools=[SH(8, 4)]),
        N("In this problem we check Dexter's idea.", "Half is 2 equal parts, so finding half is dividing by 2.", ["Share 6 onto 2 plates: 3.", "6 ÷ 2 = 3.", "Circle yes."],
          "Frame: “I agree. Half means 2 equal parts.”", "Real counters.", "Circling no. Response: “Does dividing by 2 give 2 equal parts?”", tools=[SH(6, 2)]),
        N("In this problem we compare 1 third and 1 fifth of 15.", "1 third of 15 is 5; 1 fifth is 3. Fewer parts means bigger parts.",
          ["15 ÷ 3 = 5.", "15 ÷ 5 = 3.", "5 is more: circle 1 third."], "Frame: “1 third of 15 is greater.”", "Deal 15 counters both ways.",
          "Circling 1 fifth (5 is bigger). Response: “Find each one first.”", tools=[SH(15, 3), SH(15, 5)]),
    ],
    "youdo": [
        N("In this problem we find 1 third of 9.", "3 equal plates of 3.", ["3 plates.", "Count 1 plate: 3."], "Frame: “1 third of 9 is 3.”", "Real counters.",
          "Writing 9. Response: “1 plate.”", tell="“Count 1 plate.”", tools=[SH(9, 3)]),
        N("In this problem we find 1 half of 16.", "2 equal parts of 8.", ["Count 1 part: 8."], "Frame: “1 half of 16 is 8.”", "Cover 1 part.",
          "Writing 16. Response: “1 part.”", tell="“1 part only.”", tools=[SH(16, 2)]),
        N("In this problem we find 1 quarter of 20.", "20 ÷ 4 = 5 in each part.", ["4 equal parts.", "Try 5: 5, 10, 15, 20.", "Write 5 in each part."],
          "Frame: “1 quarter of 20 is 5.”", "Counters on 4 plates.", "Writing 10 (half). Response: “4 parts.”", tell="“All parts are the same.”", tools=[SH(20, 4)]),
        N("In this problem we find 1 fifth of 30.", "★★ 30 ÷ 5 = 6.", ["Bottom number 5.", "30 ÷ 5 = 6.", "Write 6."], "Frame: “1 fifth of 30 is 6.”",
          "Count in 5s or use a multiplication chart.", "Writing 25. Response: “Divide, not subtract.”", tell="“Divide by the bottom number.”", tools=[SH(30, 5)]),
        N("In this problem we find 1 third of 36 with base 10.", "★★ Each part has 1 ten and 2 ones: 12.", ["Share 3 tens: 1 each.", "Share 6 ones: 2 each.", "12."],
          "Frame: “1 third of 36 is 12.”", "Real base 10 on 3 plates.", "Writing 3 (only tens). Response: “Share the ones too.”", tell="“Share tens, then ones.”", tools=[SH(36, 3)]),
        N("In this problem 1 half of a number is 30.", "★★ 2 equal parts of 30 make 60.", ["1 part is 30.", "2 parts: 30 + 30 = 60."], "Frame: “1 half of 60 is 30.”",
          "Draw the bar: 2 parts of 30.", "Writing 15 (halving). Response: “30 is ONE part. Find the whole.”", tell="“The answer is the whole.”", tools=[SH(60, 2)]),
        N("In this problem we compare 1 third and 1 quarter of 24.", "★★★ 24 ÷ 3 = 8 and 24 ÷ 4 = 6, so 1 third is greater.",
          ["24 ÷ 3 = 8.", "24 ÷ 4 = 6.", "8 is more.", "Explain: fewer parts, bigger parts."], "Frame: “1 third of 24 is greater because 8 is more than 6.”",
          "Deal 24 counters both ways.", "Choosing 1 quarter (4 is bigger). Response: “Find both first.”", tell="“Find both. Then compare.”",
          reveals="Compares unit fractions of a set. Skip if overloaded.", tools=[SH(24, 3), SH(24, 4)]),
        N("In this problem we find a total of 2 fractions.", "★★★ Step 1: 24 ÷ 3 = 8. Step 2: 24 ÷ 4 = 6. Step 3: 8 + 6 = 14.",
          ["Rosie: 24 ÷ 3 = 8.", "Amir: 24 ÷ 4 = 6.", "Total: 8 + 6 = 14."], "Frame: “They have 14 counters in total.”",
          "Real counters; do Rosie, then Amir.", "Stopping after one child. Response: “Put together both: add.”", tell="“Find each child's counters first.”",
          reveals="Solves a 2-step fraction problem. Skip if overloaded.", tools=[SH(24, 3), SH(24, 4)]),
    ],
    "exit": [
        N("In this problem we find 1 fifth of 20.", "20 ÷ 5 = 4.", ["5 equal parts.", "20 ÷ 5 = 4."], "Read the question aloud.", "Read aloud. Allow counters.",
          "Writing 15. Note it; do not correct during the exit ticket.", reveals="Divides by the bottom number.", tools=[SH(20, 5)]),
        N("In this problem 1 third of a number is 6.", "3 equal parts of 6 make 18.", ["1 part is 6.", "3 parts: 18."], "Read the question aloud.", "Read aloud.",
          "Writing 2. Note it for tomorrow.", reveals="Works back to the whole.", tools=[SH(18, 3)]),
    ],
})
finish(L)


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _of(d, n, extra=None):
    e = n // d
    w = WORD[d]
    return SC([f"Count out {n} counters: the whole.", f"Deal them 1 at a time onto {d} plates (the bottom number is {d}).", f"Count 1 plate: {e}. 1 {w} of {n} is {e}."],
              [f"Draw a bar split into {d} equal parts. Write {n} above it.", f"Share {n}: write {e} in each part.", f"Check: {' + '.join([str(e)] * d)} = {n}."],
              f"“1 {w} means 1 of {d} equal parts, so we divide by {d}: {n} ÷ {d} = {e}.”", [SH(n, d), EG(d, e)] + (extra or []))


def _whole(d, part):
    w = WORD[d]
    return SC([f"Put {part} counters on 1 plate. That is 1 {w}.", f"Fill {d} plates with {part} each.", f"Count all the counters: {d * part}."],
              [f"Draw {d} equal parts. Write {part} in each.", f"Add the parts: {d * part}."], f"“{part} is ONE part. The whole is {d} parts.”", [SH(d * part, d), EG(d, part)])


_add_support(L, {
    "prereq": [SC(["Deal 12 counters onto 4 plates.", "Count 1 plate: 3."], ["Draw 4 rings. Share 12 dots."], "“12 shared into 4 equal groups is 3 each.”", [EG(4, 3)]),
               SC(["Deal 12 counters onto 3 paper plates, 1 at a time.", "Count each plate: 4."], ["Draw 3 plates. Draw dots round and round until 12."], "“Equal groups: the same on each plate.”", [EG(3, 4)]),
               SC(["Fold a paper strip in half, then half again: 4 parts.", "Point to 1 part: 1 quarter."], ["Draw a bar in 4 equal parts. Shade 1."], "“Quarters: 4 equal parts.”",
                  [{"k": "fractionbar", "den": 4, "shaded": 1}])],
    "ido": [_of(4, 12), _of(3, 12),
            SC(["Build 84 with 8 rods and 4 cubes.", "Share the rods onto 2 plates: 4 each. Share the cubes: 2 each.", "1 plate: 42."],
               ["Draw 2 boxes. Draw 4 sticks and 2 dots in each."], "“1 half of 84 is 84 ÷ 2: 42.”", [{"k": "bundles", "tens": 8, "ones": 4}, SH(84, 2)])],
    "wedo": [_of(5, 15),
             SC(["Share 8 counters onto 4 plates: 2 each.", "Share 6 counters onto 2 plates: 3 each."], ["Table: quarter → divide by 4 → 2."], "“The bottom number tells what we divide by.”", [SH(8, 4), SH(6, 2)]),
             _of(2, 6),
             SC(["Share 15 counters onto 3 plates: 5 each.", "Share 15 onto 5 plates: 3 each.", "Compare 1 plate of each: 5 is more."],
                ["Draw 2 bars of 15: one in 3 parts, one in 5 parts.", "Compare 1 part."], "“Fewer parts means bigger parts.”", [SH(15, 3), SH(15, 5)])],
    "youdo": [_of(3, 9), _of(2, 16), _of(4, 20), _of(5, 30),
              SC(["Build 36 with 3 rods and 6 cubes.", "Share onto 3 plates: 1 rod and 2 cubes each.", "1 plate: 12."], ["Draw 3 boxes with 1 stick and 2 dots."],
                 "“1 third of 36 is 36 ÷ 3: 12.”", [{"k": "bundles", "tens": 3, "ones": 6}, SH(36, 3)]),
              _whole(2, 30),
              SC(["Share 24 counters onto 3 plates (8) and onto 4 plates (6).", "Compare 1 plate of each."], ["Two bars of 24: 3 parts of 8 and 4 parts of 6."],
                 "“1 third is 8, 1 quarter is 6. Fewer parts means bigger parts.”", [SH(24, 3), SH(24, 4)]),
              SC(["Rosie: share 24 onto 3 plates, take 1 plate: 8.", "Amir: share 24 onto 4 plates, take 1 plate: 6.", "Put both together: 14."],
                 ["Bar model: 8 and 6 make 14."], "“Find each child's part first, then add.”",
                 [SH(24, 3), SH(24, 4), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}])],
    "exit": [_of(5, 20), _whole(3, 6)],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 15 by 5.", steps=["Count in 5s to 15.", "Count the 5s: 3.", "Write 3."], point="15 ÷ 5 asks how many 5s make 15.", ell="Frame: “15 ÷ 5 is ___.”",
       tier2="Use hands of 5.", watch="Writing 10. Response: “Divide, not take away.”", tools=[{"k": "barmodel", "mode": "group", "total": 15, "each": 5, "groups": 3}],
       support=SC(["Make towers of 5 from 15 cubes. Count the towers: 3."], ["Number line: jumps of 5 to 15."], "“3 fives make 15.”", [EG(3, 5)])),
    gd(intro="In this box we name the shaded fraction.", steps=["Count the equal parts: 3.", "1 part is shaded.", "Write 3 in the box: 1 third."], point="3 equal parts are thirds.",
       ell="Frame: “1 of 3 equal parts is shaded.”", tier2="Fold a strip in 3.", watch="Writing 2. Response: “Count all the parts.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 1}],
       support=SC(["Fold a strip into 3 equal parts. Color 1."], ["Draw a bar in 3 equal parts. Shade 1."], "“3 equal parts are thirds.”", [{"k": "fractionbar", "den": 3, "shaded": 1}])),
    gd(intro="In this box we multiply: 6 groups of 2.", steps=["Count in 2s 6 times.", "2, 4 … 12.", "Write 12."], point="6 × 2 is double 6.", ell="Frame: “6 groups of 2 is ___.”",
       tier2="Use 6 pairs of cubes.", watch="Writing 8. Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}],
       support=SC(["Make 6 pairs of cubes. Count in 2s."], ["Draw 6 pairs of dots."], "“Double 6 is 12.”", [{"k": "array", "rows": 6, "cols": 2}])),
    gd(intro="In this box we add 45 + 30.", steps=["30 is 3 tens.", "55, 65, 75.", "Write 75."], point="Adding tens changes only the tens.", ell="Frame: “45 and 3 tens is ___.”",
       tier2="Use base 10.", watch="Writing 48. Response: “30 is 3 tens.”", tools=[{"k": "bundles", "tens": 4, "ones": 5}],
       support=SC(["Build 45. Add 3 rods. Count: 75."], ["Number line from 45: 3 jumps of 10."], "“Only the tens change.”",
                  [{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Fractions of a set of objects use fraction notation (3.NF.A.1) and fraction x whole number (4.NF.B.4); Grade 2 partitions shapes into halves, thirds, fourths (2.G.A.3)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'group', 'total': 15, 'each': 5, 'groups': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='1 third', correct_when='Points to or taps 1 third: 1 third', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 30 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 4 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'counters'}),
        dict(mode='build', prompt='Use the tool to make the groups equal.', correct_when='Builds it: 4 on each plate', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 4 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 12 ÷ 4 = 3, so 1 quarter of 12 is 3.', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 3, 'each': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 (the number cards): 42', tool={'k': 'bundles', 'tens': 8, 'ones': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='say', prompt='Tell me your answer.', frame='1 quarter of 8: divide by 4, answer ___.', correct_when='Says it (or points while the adult says it): 1 quarter of 8: divide by 4, answer 2', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Half means 2 equal parts, so divide by 2.', tool={'k': 'barmodel', 'mode': 'share', 'total': 6, 'groups': 2, 'each': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='1 third', correct_when='Points to or taps 1 third: 1 third of 15 (5 is more than 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 3, 'each': 5}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 9, 'groups': 3, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 2, 'each': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'share', 'total': 30, 'groups': 5, 'each': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'barmodel', 'mode': 'share', 'total': 36, 'groups': 3, 'each': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'barmodel', 'mode': 'share', 'total': 60, 'groups': 2, 'each': 30}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 1 third of 24 = 8. 1 quarter of 24 = 6. 1 third is greater.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 3, 'each': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 counters after the steps: 24 ÷ 3 = 8. 24 ÷ 4 = 6. 8 + 6 = 14 counters.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 3, 'each': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 5, 'each': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 3, 'each': 6}),
    ],
})
