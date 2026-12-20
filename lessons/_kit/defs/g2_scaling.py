"""Grade 2 · Scaling.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 10 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two rows of counters,
ribbons against a scale, comparison bar models with one equal part for each "time", big and uncluttered for SPED / ELL
students. Test formats added: multiple choice, explain why, multi-step problems with a working grid. Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, choices, labeled, cmp_bars,
                        ribbons, numbar, F, INK, RED, YEL)


def two_rows(a, b, ca=YEL, cb=RED, r=15, gap=10, la="", lb="", fs=24, lw=90):
    """2 rows of counters lined up from the left, with a name on each row."""
    sp = 2 * r + gap
    out = ""
    for row, (n, col, lab) in enumerate(((a, ca, la), (b, cb, lb))):
        y = 8 + r + row * (sp + 10)
        out += f'<text x="{lw - 10}" y="{y + fs * 0.36:.1f}" {F} font-size="{fs}" font-weight="700" text-anchor="end">{lab}</text>'
        for i in range(n):
            out += f'<circle cx="{lw + r + i * sp}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    return svg._svg(lw + max(a, b) * sp, 2 * sp + 26, out)


WARM4 = [
    calc("5 × 3 =", "15", "Multiplication", "fluency"),
    Wm(big("Double 15 = {B}"), "30", "Double 15 = ___", "Doubles", "last month"),
    Wm(wq("Count the money.", __import__("lessons").coins_svg([25, 25, 10], grade="Grade 2")) + fr("{S} dirhams"), "60 dirhams", "Count the money.", "Money", "last week"),
    calc("63 − 28 =", "35", "Subtraction", "last term"),
]

L = dict(
    id="G2_Scaling", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "equalgroups", "multchart"],
    grade="Grade 2",
    title="Scaling",
    ican="I can solve “times as many” problems with a bar model.",
    ccss="3.OA.A.1, 4.OA.A.1",
    wrm="WRM Year 3 · Spring Block 1 · Step 10",
    prereq=[
        dict(q=wq("Find 2 groups of 5.") + fr("{S}"), a="10", slide="2 groups of 5 = ___"),
        dict(q=wq("Find 3 groups of 10.") + fr("{S}"), a="30", slide="3 groups of 10 = ___"),
        dict(q=wq("Count the equal parts.", numbar(3, w=240, h=56)) + fr("{S} parts"), a="3 parts", slide="How many equal parts?"),
    ],
    intro=dict(
        vocab=[("times as many", "multiply: make that many equal copies"), ("multiply", "add equal groups"), ("bar model", "bars that show the numbers")],
        svg=cmp_bars([("Talal", 1, "3"), ("Ahmed", 2, "3")]),
        rule="Twice as many means 2 times as many. 3 times as many means multiply by 3. Draw 1 equal part for each time.",
        stem="There are ___ times as many ___ as ___.",
    ),
    ido=[
        dict(prompt="Talal has 3 snowballs. Ahmed has twice as many. Find how many Ahmed has.", svg=cmp_bars([("Talal", 1, "3"), ("Ahmed", 2, "3")], whole=(1, "?")),
             work=fr("2 × 3 = {S}"), a="2 × 3 = 6 snowballs",
             notes="SAY: “Twice as many: 2 times as many.” Draw 2 parts of 3 for Ahmed. 2 × 3 = 6."),
        dict(prompt="Amna has 10 stickers. Rashid has 3 times as many. Find how many Rashid has.", svg=cmp_bars([("Amna", 1, "10"), ("Rashid", 3, "10")], whole=(1, "?")),
             work=fr("3 × 10 = {S}"), a="3 × 10 = 30 stickers",
             notes="SAY: “3 times as many: draw 3 equal parts, each 10.” 3 × 10 = 30. NOT 10 + 3."),
        dict(prompt="Complete the sentences.", svg=two_rows(3, 9, la="yellow", lb="red"),
             work=frs("There are {S} yellow.", "There are {S} red.", "There are {S} times as many red."), a="3 yellow, 9 red: 3 times as many red as yellow.",
             notes="Ring the reds in groups of 3: 3 groups. “There are 3 times as many red as yellow.”"),
    ],
    wedo=[
        dict(prompt="Complete the sentence.", svg=ribbons(4, 16, unit=22, la="spotty", lb="plain"), work=fr("The plain ribbon is {S} times as long."),
             a="4 (16 = 4 × 4)", notes="Mark 4 lengths of the spotted ribbon along the plain ribbon: 4 times as long."),
        dict(prompt="There are 3 purple balloons. There are 4 times as many pink. Find how many pink.", svg=cmp_bars([("purple", 1, "3"), ("pink", 4, "3")], whole=(1, "?")),
             work=fr("4 × 3 = {S}"), a="12 pink balloons", notes="One part for each time: 4 parts of 3. 4 × 3 = 12."),
        dict(prompt="Which bar model shows 3 times as many boys as girls? Circle.", wide=True,
             svg=labeled([cmp_bars([("girls", 1, ""), ("boys", 4, "")], unit=44, h=40, lab_w=80), cmp_bars([("girls", 1, ""), ("boys", 3, "")], unit=44, h=40, lab_w=80)], gap=60),
             work=choices(["A", "B"]), a="B", notes="Count the boys' parts: A has 4, B has 3. 3 times as many: B."),
        dict(prompt="Bilal says: “Twice as many as 6 is 8.” Is Bilal right? Circle.", svg=cmp_bars([("6", 1, "6"), ("twice", 2, "6")]), work=yes_no(),
             a="No. 2 × 6 = 12. Bilal added 2.", notes="ASK: “Twice as many: add 2, or 2 times?” 2 × 6 = 12."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=two_rows(2, 6, la="cats", lb="dogs"), work=fr("There are {S} times as many dogs as cats."), a="3"),
        dict(stars=1, prompt="A red rope is 5 m. A blue rope is twice as long. Find the length of the blue rope.",
             svg=cmp_bars([("red", 1, "5"), ("blue", 2, "5")], whole=(1, "?")), work=fr("{S} m"), a="10 m"),
        dict(stars=1, prompt="Saad has 4 cards. Laith has 3 times as many. Find how many Laith has.", svg=cmp_bars([("Saad", 1, "4"), ("Laith", 3, "4")], whole=(1, "?")),
             work=fr("3 × 4 = {S}"), a="12 cards"),
        dict(stars=2, prompt="A red rope is 8 m. A blue rope is 5 times as long. Find the length of the blue rope.",
             svg=cmp_bars([("red", 1, "8"), ("blue", 5, None)], unit=56, whole=(1, "?")), work=fr("{S} m"), a="5 × 8 = 40 m"),
        dict(stars=2, prompt="Rashid has 4 apples. Ebtisam has 5 times as many. Draw a bar model. Find how many Ebtisam has.", work=True, a="5 × 4 = 20 apples"),
        dict(stars=2, prompt="Which number is 3 times as many as 4? Circle.", svg=cmp_bars([("4", 1, "4"), ("3 times", 3, "4")], lab_w=120), work=choices(["7", "12", "34", "1"]), a="12"),
        dict(stars=3, prompt="Amna has 10 stickers. Rashid has 3 times as many. Find how many more Rashid has than Amna.", work=True,
             a="3 × 10 = 30. 30 − 10 = 20 more."),
        dict(stars=3, prompt="Amir has twice as many cards as Rashid. They have 24 cards in total. Find how many Amir has.", work=True,
             a="3 equal parts make 24. 24 ÷ 3 = 8. Amir has 2 × 8 = 16 cards."),
    ],
    exit=[
        dict(wide=True, prompt="Rashid has 5 bananas. Ebtisam has 6 times as many. Find how many Ebtisam has.", svg=cmp_bars([("Rashid", 1, "5"), ("Ebtisam", 6, None)], unit=52, whole=(1, "?")),
             work=fr("{S} bananas"), a="6 × 5 = 30 bananas"),
        dict(wide=True, prompt="Fatima says: “3 times as many as 4 is 7.” Is Fatima right? Explain why.", work=yes_no() + fr("3 × 4 = {S}"), a="No. 3 × 4 = 12. 7 is 3 more, not 3 times."),
    ],
)
L["student_intro"] = "In this lesson we will solve “times as many” problems. Times as many means multiply."
finish_warm(L, WARM4, "Skip count on fingers; build 15 twice with base 10; count play coins from the greatest; jump back on a number line.")

# ---------- Guide D (Y3 Spr B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 10 · Scaling"
L["guide_url"] = "https://drive.google.com/file/d/13-thVu5zDuvSzW3-YLKxuJ7EQWrFofU6/view"
L["guide"] = guide(
    one="Scaling makes an amount a number of times as big: “3 times as many” means multiply by 3, one equal part for each time: “There are ___ times as many ___ as ___.”",
    dnm="times as many is MULTIPLY, not add: 3 times as many as 4 is 12, not 7. Draw one equal part for each time. Times as many is not the same as more than.",
    model="Counters or cubes first, then a comparison bar model with one part per time.",
    avoid="Adding the scale number. Mixing “times as many” and “more than”. Skipping the counters before the bar model.",
    strands=["multiplication (fluency)", "doubles (last month)", "money (last week)", "subtraction (last term)"],
    checks=["2 × 5 = 10.", "3 × 10 = 30.", "A bar in 3 equal parts."],
    gate="if “twice as many” is unclear, run the instructional assistant pre-teach: 2 red and 4 yellow counters, “twice as many”; add more for “3 times as many”.",
    vocab=[("times as many", "multiply: equal copies"), ("multiply", "add equal groups"), ("bar model", "bars that show the numbers")],
    words=["“Twice as many means how many groups? Show me.”", "“How many equal parts should the longer bar have?”",
           "“What else can the bar tell us: how many more? the total?”", "“Times as many is multiplying, not adding.”"],
    routine="Read it, build it, draw the bars, say the sentence, solve it, check “times, not more”.",
    route=["Build the small set; make twice as many.", "Twice as many: 2 × 3 = 6.", "3 times as many: 3 parts of 10 = 30.",
           "Compare rows of counters: 3 times as many red.", "Read more from the bar: how many more, the total; then work back from a total."],
    ido_watch=["<b>Adds 3 for “3 times as many” (13):</b> “Make 3 copies of the set, not 3 more.”",
               "<b>Draws the wrong number of parts:</b> “One equal part for each time: draw 3.”"],
    talk="Partner A reads the problem and builds it with counters. Partner B draws the bars and says the sentence. Swap.",
    wedo_watch=["<b>Says twice as many as 6 is 8:</b> “Twice: 2 groups of 6.”", "<b>Picks bar A (4 parts):</b> “Count the parts: 3 times means 3 parts.”"],
    stuck="Start with twice as many as a small set (3 → 6) with counters before 3 times and before working back.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, cubes and a multiplication chart on the tables. Read each question aloud.",
    skip="Protect: twice or 3 times as many, build it, bar model, find the amount. Leave the ★★★ problems (how many more, work back from a total) until the bar model is secure.",
    exits=["Rashid 5, Ebtisam 6 times as many: 30. Scales up with a bar model.", "3 times as many as 4 is 12, not 7. Explains times, not more."],
    show="Draw a red rope of 8 m and a blue rope 5 times as long. “How many parts? How long is blue?” (5 parts of 8: 40 m.)",
    stems="“There are ___ times as many ___ as ___.” “___ multiplied by ___ is ___.” “The longer bar has ___ equal parts.” “Times as many is multiplying, not adding.”",
    support="Counters, cubes, paper strips for bars, a multiplication chart (read down the columns).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: times as many, multiply, bar model.",
                      point="Times as many makes equal copies of the small amount, so we multiply; each copy is one equal part of the long bar.",
                      ell="Pre-teach 3 words with counters: times as many (make copies), multiply, bar model (draw it). Frame: “There are ___ times as many ___ as ___.”",
                      student="“There are 2 times as many snowballs. 2 × 3 = 6.” Rehearse: choral, partner, on your own.",
                      tier2="Build both amounts with counters, then lay paper strips as bars. Start with twice as many.",
                      watch="Students who add the number of times. Response: “Copies, not more.”")

BM = lambda small, times, la="small", lb="big": {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": small}, {"label": lb, "value": small * times}], "diff": "?", "answer": small * times}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
CT = lambda n: {"k": "counters", "n": n}
attach(L, {
    "prereq": [
        N("In this problem we multiply 2 by 5.", "2 × 5 is 2 groups of 5: 10.", ["Count in 5s: 5, 10.", "Write 10."], "Frame: “2 times 5 is 10.”",
          "2 groups of 5 counters.", "Writing 7 (adds). Response: “Times: 2 groups of 5.”", tools=[EG(2, 5)],
          stuck="Gate: if multiplying small numbers is not secure, use a multiplication chart (read down the columns)."),
        N("In this problem we multiply 3 by 10.", "3 groups of 10 are 30.", ["Count in 10s: 10, 20, 30."], "Frame: “3 times 10 is 30.”",
          "3 ten rods.", "Writing 13. Response: “3 groups of 10.”", tools=[EG(3, 10)]),
        N("In this problem we count the equal parts of a bar.", "The bar has 3 equal parts.", ["Touch each part.", "Count: 3."], "Frame: “There are 3 equal parts.”",
          "Fold a paper strip in 3.", "Writing 2 (the lines). Response: “Count the parts.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 0}]),
    ],
    "ido": [
        N("In this problem Ahmed has twice as many as Talal.", "Twice as many is 2 equal copies of 3: 2 × 3 = 6.",
          ["Talal: 1 part of 3.", "Ahmed: 2 parts of 3.", "2 × 3 = 6."], "Gesture 2 equal copies. Frame: “Ahmed has 2 times as many.”",
          "Build 3 counters, then 2 groups of 3.", "Writing 5 (3 + 2). Response: “Twice: 2 copies.”", say="“Twice as many means how many groups? Show me.”",
          student="“There are 2 times as many snowballs. 2 × 3 = 6.”", tools=[BM(3, 2, "Talal", "Ahmed"), EG(2, 3)]),
        N("In this problem Rashid has 3 times as many as Amna.", "3 times as many: 3 equal parts of 10, so 3 × 10 = 30.",
          ["Amna: 1 part of 10.", "Rashid: 3 parts of 10.", "3 × 10 = 30."], "Frame: “Rashid has 3 times as many.”",
          "Build with 3 ten rods.", "Writing 13 (adds 3). Response: “3 copies of 10.”", say="“How many equal parts should the longer bar have?”",
          tools=[BM(10, 3, "Amna", "Rashid"), EG(3, 10)]),
        N("In this problem we compare 2 rows of counters.", "9 red is 3 groups of 3 yellow, so 3 times as many red.",
          ["Count yellow: 3.", "Count red: 9.", "Ring the red in 3s: 3 groups.", "3 times as many."], "Frame: “There are 3 times as many red as yellow.”",
          "Real counters; ring groups of 3.", "Writing 6 (9 − 3). Response: “Times as many: how many groups of 3?”", tools=[CT(12), EG(3, 3)]),
    ],
    "wedo": [
        N("In this problem we compare 2 ribbons.", "4 spotted ribbons fit along the plain ribbon: 4 times as long.", ["Spotted: 4.", "Plain: 16.", "4 × 4 = 16: 4 times."],
          "Partners mark the spotted length along the plain ribbon.", "Use paper strips.", "Writing 12 (16 − 4). Response: “How many spotted ribbons fit?”",
          tools=[BM(4, 4, "spotty", "plain")]),
        N("In this problem pink is 4 times as many as purple.", "4 equal parts of 3: 4 × 3 = 12.", ["Purple: 1 part of 3.", "Pink: 4 parts of 3.", "4 × 3 = 12."],
          "Frame: “There are 12 pink balloons.”", "4 groups of 3 counters.", "Writing 7. Response: “4 copies of 3.”", tools=[BM(3, 4, "purple", "pink")]),
        N("In this problem we match a bar model to a sentence.", "3 times as many boys means the boys' bar has 3 parts: B.",
          ["Count the boys' parts in A: 4.", "Count in B: 3.", "Circle B."], "Frame: “B shows 3 times as many.”", "Cover A, then B.",
          "Circling A. Response: “Count the parts.”", tools=[BM(1, 3, "girls", "boys")]),
        N("In this problem we check Bilal's idea.", "Twice as many as 6 is 2 × 6 = 12, not 6 + 2.", ["Twice: 2 copies.", "2 × 6 = 12.", "Circle no."],
          "Frame: “Bilal is wrong. Twice as many as 6 is 12.”", "2 groups of 6 counters.", "Agreeing with Bilal. Response: “Copies or more?”", tools=[BM(6, 2, "6", "twice")]),
    ],
    "youdo": [
        N("In this problem we compare cats and dogs.", "6 dogs is 3 groups of 2 cats: 3 times as many.", ["Cats: 2.", "Dogs: 6.", "Ring the dogs in 2s: 3 groups."],
          "Frame: “There are 3 times as many dogs as cats.”", "Real counters.", "Writing 4 (6 − 2). Response: “How many groups of 2?”",
          tell="“Ring groups the size of the small row.”", tools=[EG(3, 2)]),
        N("In this problem the blue rope is twice as long.", "2 parts of 5: 10 m.", ["Red: 5.", "Blue: 2 parts of 5.", "2 × 5 = 10."], "Frame: “The blue rope is 10 m.”",
          "Paper strips.", "Writing 7. Response: “Twice: 2 copies.”", tell="“Twice means 2 times.”", tools=[BM(5, 2, "red", "blue")]),
        N("In this problem Laith has 3 times as many as Saad.", "3 parts of 4: 12.", ["Saad: 4.", "Laith: 3 parts of 4.", "3 × 4 = 12."], "Frame: “Laith has 12 cards.”",
          "3 groups of 4 counters.", "Writing 7. Response: “3 copies of 4.”", tell="“One part for each time.”", tools=[BM(4, 3, "Saad", "Laith")]),
        N("In this problem the blue rope is 5 times as long.", "★★ 5 parts of 8: 40 m.", ["Red: 8.", "Blue: 5 parts of 8.", "5 × 8 = 40."], "Frame: “The blue rope is 40 m.”",
          "Count in 8s on a multiplication chart (down the column).", "Writing 13. Response: “5 copies of 8.”", tell="“Write 8 in each part first.”", tools=[BM(8, 5, "red", "blue")]),
        N("In this problem we draw our own bar model.", "★★ Rashid 1 part of 4; Ebtisam 5 parts of 4: 20.", ["Draw Rashid's bar: 4.", "Draw Ebtisam's bar: 5 parts of 4.", "5 × 4 = 20."],
          "Frame: “Ebtisam has 20 apples.”", "Lay out paper strips first.", "Drawing 5 parts but writing 9. Response: “Each part is 4.”",
          tell="“Draw the small bar first. Then 5 equal parts.”", tools=[BM(4, 5, "Rashid", "Ebtisam")]),
        N("In this problem we choose 3 times as many as 4.", "★★ 3 × 4 = 12; 7 is 3 more, not 3 times.", ["3 parts of 4.", "4, 8, 12.", "Circle 12."],
          "Read the 4 choices aloud.", "3 groups of 4 counters.", "Circling 7. Response: “Times, not more.”", tell="“Times as many: multiply.”", tools=[BM(4, 3, "4", "3 times")]),
        N("In this problem we find how many more Rashid has.", "★★★ Step 1: 3 × 10 = 30. Step 2: 30 − 10 = 20 more.",
          ["Draw the bars: Amna 1 part, Rashid 3 parts of 10.", "Rashid: 3 × 10 = 30.", "The gap is 2 parts.", "30 − 10 = 20."],
          "Frame: “Rashid has 20 more than Amna.”", "Paper strips: cover Amna's part on Rashid's bar.", "Writing 30 (stops after step 1). Response: “How many MORE?”",
          tell="“Find Rashid's amount first. Then the difference.”", reveals="Reads the difference from a scaling bar. Skip if overloaded.", tools=[BM(10, 3, "Amna", "Rashid")]),
        N("In this problem we work back from a total.", "★★★ Rashid 1 part, Amir 2 parts: 3 equal parts make 24, so 1 part is 8 and Amir has 16.",
          ["Draw Rashid: 1 part. Amir: 2 parts.", "3 parts make 24.", "24 ÷ 3 = 8.", "Amir: 2 × 8 = 16."], "Frame: “1 part is 8. Amir has 16.”",
          "Share 24 counters into 3 equal groups.", "Writing 12 (24 ÷ 2). Response: “How many parts in all?”",
          tell="“Count ALL the parts first.”", reveals="Works back from a total. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": 8}]),
    ],
    "exit": [
        N("In this problem Ebtisam has 6 times as many.", "6 parts of 5: 30.", ["Rashid: 5.", "Ebtisam: 6 parts of 5.", "6 × 5 = 30."],
          "Read the question aloud.", "Read aloud. Allow counters.", "Writing 11. Note it; do not correct during the exit ticket.", reveals="Scales up with a bar model.", tools=[BM(5, 6, "Rashid", "Ebtisam")]),
        N("In this problem we check Fatima's idea.", "3 times as many as 4 is 12; 7 is 3 more.", ["3 × 4 = 12.", "Circle no."],
          "Read the question aloud.", "Read aloud.", "Agreeing with Fatima. Note it for tomorrow.", reveals="Knows times is not more.", tools=[BM(4, 3, "4", "3 times")]),
    ],
})
finish(L)


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, ARR, BUN, CMP, SHARE, CUBES, FB, MONEY, COL, TF

_T = {2: "twice", 3: "3 times", 4: "4 times", 5: "5 times", 6: "6 times"}


def _sc(a, k, an, bn, unit=None):
    b = a * k
    return S([f"Make a tower of {a} cubes for {an}.", f"Make {k} towers of {a} for {bn}. Push them together: {b}."],
             [f"Draw a bar of {a} for {an}.", f"Draw {k} bars of {a} end to end for {bn}: {k} × {a} = {b}."], f"“{_T[k]} as many means {k} groups of {a}.”",
             [CMP(an, a, bn, b, unit, answer=b), CUBES([a] * k)])


def _howmany(a, b, an, bn):
    k = b // a
    return S([f"Make a tower of {a} cubes ({an}) and a tower of {b} ({bn}).", f"How many towers of {a} fit in {b}? {k}."],
             [f"Draw a bar of {b}. Mark it in parts of {a}.", f"Count the parts: {k}."], f"“{b} is {k} times {a}.”",
             [CMP(an, a, bn, b, answer=k), CUBES([a] * k)])


sup(L, {
    "prereq": [
        S(["Make 2 groups of 5 counters. Count: 10."], ["Draw 2 rows of 5 dots."], "“2 groups of 5 is 10.”", [EQ(2, 5)]),
        S(["Make 3 rods of 10. Count in 10s: 30."], ["Draw 3 sticks. Write 10, 20, 30."], "“3 groups of 10 is 30.”", [EQ(3, 10), BUN(30)]),
        S(["Fold a strip into 3 equal parts.", "Count the parts: 3."], ["Draw a bar. Split it into 3 equal parts."], "“3 equal parts.”", [FB(3, 0)]),
    ],
    "ido": [_sc(3, 2, "Talal", "Ahmed"), _sc(10, 3, "Amna", "Rashid"), _howmany(3, 9, "yellow", "red")],
    "wedo": [_howmany(4, 16, "spotty", "plain"), _sc(3, 4, "purple", "pink"),
             S(["Make 1 cube for girls. Make 3 cubes for boys.", "Boys is 3 of the girls’ cube: 3 times as many."], ["Look at each bar model: is the boys bar 3 equal girls bars?"],
               "“3 times as many: 3 equal bars.”", [CMP("girls", 1, "boys", 3, answer=3), CUBES([1, 1, 1])]),
             S(["Make a tower of 6. Make 2 towers of 6 for twice: 12.", "Bilal made 6 + 2 = 8. That is 2 more, not twice."], ["Draw a bar of 6. Draw 2 bars of 6: 12."],
               "“Twice means 2 groups of 6, not 2 more.”", [CMP("6", 6, "twice", 12, answer=12), CUBES([6, 6])])],
    "youdo": [_howmany(2, 6, "cats", "dogs"), _sc(5, 2, "red", "blue", "m"), _sc(4, 3, "Saad", "Laith"), _sc(8, 5, "red", "blue", "m"), _sc(4, 5, "Rashid", "Ebtisam"),
              S(["Make a tower of 4. Make 3 towers of 4: 12."], ["Draw 3 bars of 4 end to end: 12."], "“3 times 4 is 3 groups of 4: 12.”",
                [CMP("4", 4, "3 times", 12, answer=12), CUBES([4, 4, 4])]),
              S(["Make a tower of 10 for Amna. Make 3 towers of 10 for Rashid: 30.", "Line them up: Rashid has 2 more towers, 20 more."], ["Draw 1 bar of 10 and 3 bars of 10. The extra part is 20."],
                "“First find Rashid’s. Then find the difference.”", [CMP("Amna", 10, "Rashid", 30, answer=20), CUBES([10, 10, 10])]),
              S(["Rashid is 1 tower. Amir is 2 towers the same size. That is 3 towers.", "Share 24 cubes into 3 towers: 8 each. Amir has 2 towers: 16."],
                ["Draw 1 bar for Rashid and 2 bars for Amir. Write 24 over all 3.", "Each bar is 8."], "“3 equal parts make 24.”", [SHARE(24, 3, 8), CUBES([8, 8, 8])])],
    "exit": [_sc(5, 6, "Rashid", "Ebtisam"),
             S(["Make a tower of 4. Make 3 towers of 4: 12.", "7 is 4 + 3: that is 3 more, not 3 times."], ["Draw 3 bars of 4 end to end: 12."],
               "“3 times means 3 lots.”", [CMP("4", 4, "3 times", 12, answer=12), CUBES([4, 4, 4])])],
})

warm(L, [
    Wn("In this box we find 5 × 3.", ["3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."], "5 × 3 is 3 equal groups of 5.", "Frame: “3 groups of 5 is ___.”",
       "Hold up 3 hands. Count the fingers in 5s.", "Writing 8 (5 + 3). Response: “× means groups.”", [EQ(3, 5), ARR(3, 5)],
       S(["Make 3 groups of 5 counters. Count in 5s."], ["Draw 3 rows of 5 dots."], "“3 fives is 15.”", [ARR(3, 5)])),
    Wn("In this box we double 15.", ["Double means 2 groups of 15.", "Double 10 is 20. Double 5 is 10.", "20 + 10 = 30."], "Double the tens, double the ones, then add.",
       "Frame: “Double 15 is ___.”", "Build 15 twice with base 10.", "Writing 17 (15 + 2). Response: “Double is 15 + 15.”", [BUN(30), CUBES([15, 15])],
       S(["Build 15 with base 10. Build another 15.", "Count: 2 tens and 10 ones = 30."], ["Draw 15 twice: sticks and dots. Count all: 30."], "“15 and 15 is 30.”", [BUN(30)])),
    Wn("In this box we count the money.", ["Start with the biggest coin.", "Count on, coin by coin.", "Write 60 dirhams."],
       "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
       "Writing the number of coins. Response: “Read the value on each coin.”", [MONEY(coins=[25, 25, 10])],
       S(["Lay out the coins from biggest to smallest.", "Count on: 25, 50, 60."], ["Draw the coins. Jump on a number line."], "“Big coins first. Count on.”",
         [MONEY(coins=[25, 25, 10]), NL(0, 60, 5, marks=[25, 50, 60])])),
    Wn("In this box we subtract 28 from 63.", ["Ones: 3 take 8? Not enough.", "Exchange 1 ten: 13 − 8 = 5.", "Tens: 5 − 2 = 3. Write 35."],
       "When there are not enough ones, exchange 1 ten for 10 ones.", "Frame: “I exchange 1 ten for 10 ones.”", "Build 63 with base 10.",
       "Writing 45 (8 − 3). Response: “We take 8 from 3: not enough. Exchange.”", [COL("-", 63, 28)],
       S(["Build 63. Swap 1 rod for 10 cubes.", "Take away 2 rods and 8 cubes. 35 is left."], ["Draw 6 sticks and 3 dots. Cross out 1 stick, draw 10 dots."],
         "“Not enough ones: exchange a ten.”", [BUN(63), COL("-", 63, 28)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Multiplicative comparison (times as many) is Grade 4 (4.OA.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 28 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35'),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 3, 'each': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 parts (fingers or the 3 card): 3 parts', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 2 × 3 = 6 snowballs', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Talal', 'value': 3}, {'label': 'Ahmed', 'value': 6}], 'diff': '?', 'answer': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 10 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 3 × 10 = 30 stickers', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Amna', 'value': 10}, {'label': 'Rashid', 'value': 30}], 'diff': '?', 'answer': 30}),
        dict(mode='say', prompt='Tell me your answer.', frame='3 yellow, 9 red: ___ times as many red as yellow.', correct_when='Says it (or points while the adult says it): 3 yellow, 9 red: 3 times as many red as yellow.', tool={'k': 'counters', 'n': 12}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (16 = 4 × 4)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'spotty', 'value': 4}, {'label': 'plain', 'value': 16}], 'diff': '?', 'answer': 16}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 pink balloons', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'purple', 'value': 3}, {'label': 'pink', 'value': 12}], 'diff': '?', 'answer': 12}),
        dict(mode='point', prompt='Point to the one: which bar model shows 3 times as many boys as girls?', correct_when='Points to B', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'girls', 'value': 1}, {'label': 'boys', 'value': 3}], 'diff': '?', 'answer': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 2 × 6 = 12. Bilal added 2.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '6', 'value': 6}, {'label': 'twice', 'value': 12}], 'diff': '?', 'answer': 12}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 m (fingers or the 10 card): 10 m', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red', 'value': 5}, {'label': 'blue', 'value': 10}], 'diff': '?', 'answer': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 cards', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Saad', 'value': 4}, {'label': 'Laith', 'value': 12}], 'diff': '?', 'answer': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 m (the number cards): 5 × 8 = 40 m', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red', 'value': 8}, {'label': 'blue', 'value': 40}], 'diff': '?', 'answer': 40}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 apples (the number cards): 5 × 4 = 20 apples', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Rashid', 'value': 4}, {'label': 'Ebtisam', 'value': 20}], 'diff': '?', 'answer': 20}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '4', 'value': 4}, {'label': '3 times', 'value': 12}], 'diff': '?', 'answer': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 more after the steps: 3 × 10 = 30. 30 − 10 = 20 more.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Amna', 'value': 10}, {'label': 'Rashid', 'value': 30}], 'diff': '?', 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cards after the steps: 3 equal parts make 24. 24 ÷ 3 = 8. Amir has 2 × 8 = 16 cards.', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 3, 'each': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 bananas (the number cards): 6 × 5 = 30 bananas', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Rashid', 'value': 5}, {'label': 'Ebtisam', 'value': 30}], 'diff': '?', 'answer': 30}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Fatima right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 3 × 4 = 12. 7 is 3 more, not 3 times.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '4', 'value': 4}, {'label': '3 times', 'value': 12}], 'diff': '?', 'answer': 12}),
    ],
})
