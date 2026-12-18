"""Grade 1 · Find a quarter.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 6 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: counters shared onto 4 plates, a bar in 4 equal
parts, arrays in 4 equal rows, halve then halve again, big and uncluttered for SPED / ELL Grade 1 students.
Test formats added (CCSS Geometry test, 1.G.A.3): "How much is shaded?" word multiple choice, true or false, explain why.
Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no, coins_svg
from defs._yb36 import (choices, N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, W, TF, pick, cbar, array,
                        loose, plates, numbar, bar_parts, pie, square_grid, dtable, mc, QUARTER, HALF)

Q, H = QUARTER, HALF

WARM4 = [
    calc("7 + 7 =", "14", "Addition", "fluency"),
    Wm(big("6 tens and 2 ones = {B}"), "62", "6 tens and 2 ones = ___", "Place value", "last term"),
    Wm(f'Count the tens and ones.{svg.base10(1, 6)}' + big("{B}"), "16", "Count the tens and ones: 1 ten and 6 ones.", "Place value", "last week"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
    calc("50 − 30 =", "20", "Subtract tens", "last month"),
]

L = dict(
    id="G1_Find_a_quarter", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "fractionbar", "array"],
    grade="Grade 1",
    title="Find a quarter",
    ican="I can find a quarter of an amount. I share it into 4 equal groups.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 6",
    prereq=[
        dict(q=wq(f"Find {H} of 8.", plates([4, 4], r=10)) + fr(f"{H} of 8 = {{S}}"), a="4", slide="Find half of 8."),
        dict(q=wq(f"Is {Q} shaded? Circle.", square_grid(2, 2, (0,), s=90)) + choices(["Yes", "No"]), a="yes", slide="Is 1 quarter shaded?"),
        dict(q=wq("Draw 8 counters on 4 plates. Make the groups equal.", plates([0, 0, 0, 0], empty=True)), a="2 on each plate",
             slide="Share 8 counters onto 4 plates. Make the groups equal."),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal parts or groups"), ("equal groups", "groups with the same number"), ("altogether", "the whole amount")],
        svg=plates([2, 2, 2, 2], ring=(0,), r=15),
        rule="Share the whole amount into 4 equal groups. 1 group is a quarter. A quarter of 8 is 2.",
        stem="There are ___ altogether. I share into 4 equal groups. There are ___ in each group. A quarter of ___ is ___.",
    ),
    ido=[
        dict(prompt="Share 20 counters into 4 equal groups. Find a quarter of 20.", svg=plates([5, 5, 5, 5], ring=(0,), r=12),
             work=fr("{S} in each group") + big(f"{Q} of 20 = {{B}}"), a="20 altogether, 5 in each group. A quarter of 20 is 5.",
             notes="DO: Deal 20 counters one at a time onto 4 plates. Point to ONE plate: “A quarter of 20 is 5.”"),
        dict(prompt="Find a quarter of 16. Use the array.", svg=array(4, 4, split="rows", ring=(0, 1), r=11, gap=8), work=big(f"{Q} of 16 = {{B}}"), a="4",
             notes="SAY: “4 equal rows. 1 row is a quarter.” Count the ringed row: 4."),
    ],
    wedo=[
        dict(prompt="Find a quarter of 8.", svg=plates([2, 2, 2, 2], r=14), work=big(f"{Q} of 8 = {{B}}"), a="2",
             notes="Partners: A counts the plates (4), B counts 1 plate (2). “A quarter of 8 is 2.”"),
        dict(prompt="Find a quarter of 12. Halve 12. Then halve again.", svg=numbar(2, ["?", "?"], whole=12, w=300),
             work=big(f"{Q} of 12 = {{B}}"), a="6, then 3. A quarter of 12 is 3.",
             notes="Khadija's method: half of 12 is 6. Half of 6 is 3. “Halve, then halve again: a quarter.”"),
        dict(prompt="True or false?", svg=loose(8, per=8, r=15), work=big(f"{Q} of 8 = 4") + TF, a="False. A quarter of 8 is 2. Half of 8 is 4.",
             notes="Share 8 counters onto 4 plates: 2 each. ASK: “Is 4 a quarter or a half?” (Half.)"),
        dict(prompt="Find a quarter of 20. Write the number in each part.", svg=W(numbar(4, whole=20, w=360)), work=big(f"{Q} of 20 = {{B}}"),
             a="5 (5 in each part)", notes="ASK: “4 equal parts. What number makes 20 with 4 equal parts?” Try 5: 5, 10, 15, 20."),
    ],
    youdo=[
        dict(stars=1, prompt="Find a quarter of 4.", svg=svg.stack(loose(4, per=4, r=16), plates([0] * 4, empty=True), gap=14), work=big(f"{Q} of 4 = {{B}}"), a="1"),
        dict(stars=1, prompt="Find a quarter of 8.", svg=svg.stack(loose(8, per=8, r=13), W(cbar(4, r=13, bw=100)), gap=14), work=big(f"{Q} of 8 = {{B}}"), a="2"),
        dict(stars=1, prompt="Find a quarter of 12.", svg=array(4, 3, split="rows", ring=(0, 1), r=14), work=big(f"{Q} of 12 = {{B}}"), a="3"),
        dict(stars=2, prompt="Find a quarter of 16. Write the number in each part.", svg=W(numbar(4, whole=16, w=340)), work=big(f"{Q} of 16 = {{B}}"),
             a="4 (4 in each part)"),
        dict(stars=2, prompt="Complete the table.", svg=dtable(["Amount", "Half", "Quarter"], [[8, 4, None], [16, None, None]], widths=[140, 120, 140]),
             a="8: half 4, quarter 2. 16: half 8, quarter 4."),
        dict(stars=2, prompt="How much is shaded? Circle.", svg=bar_parts(4, 1, w=300, h=80), work=mc("one quarter", "two quarters", "one half", "one whole"),
             a="A. one quarter"),
        dict(stars=3, prompt="A quarter of a number is 2. Find the number.", svg=numbar(4, ["2", None, None, None], whole="?", w=340), work=big("{B}"), a="8"),
        dict(stars=3, prompt="Ali says: “A quarter of 20 is 4.” Mona says: “A quarter of 20 is 5.” Who is right? Explain why.",
             svg=loose(20, per=10, r=12, gap=7), work=f'<p class="frame">{pick("Ali", "Mona")}</p>' + fr("5 + 5 + 5 + 5 = {B}"),
             a="Mona. 5 + 5 + 5 + 5 = 20, so a quarter of 20 is 5."),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="Share 16 into 4 equal groups. Find a quarter of 16.", svg=plates([0, 0, 0, 0], empty=True),
             work=big(f"{Q} of 16 = {{B}}"), a="4"),
        dict(wide=True, prompt="A quarter of a number is 3. Find the number.", svg=numbar(4, ["3", None, None, None], whole="?", w=340), work=big("{B}"), a="12"),
    ],
)
L["student_intro"] = "In this lesson we will find a quarter of an amount. We share it into 4 equal groups. 1 group is a quarter."
finish_warm(L, WARM4, "Make the double with cubes; build 62 with tens and ones; count the rod, then count on the cubes; count back in tens on a number line.")

# ---------- Guide D (Y2 Sum B1 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 6 · Find a quarter"
L["guide_url"] = "https://drive.google.com/file/d/1h-5B20XGEQeVZ9FgY0p-Oezd_Z74GLAf/view"
L["guide"] = guide(
    one="To find a quarter of an amount, share it into 4 equal groups and take 1 group: “There are ___ altogether. I share into 4 equal groups. There are ___ in each group. A quarter of ___ is ___.”",
    dnm="the answer is ONE group, not the total. Share into 4 groups, not 2. Halve, then halve again (not once).",
    model="Counters dealt onto 4 plates; a bar in 4 equal parts; an array in 4 equal rows.",
    avoid="Amounts that do not share into 4. Three quarters (a later lesson). Division symbols.",
    strands=["addition (fluency)", "place value (last term)", "tens and ones (last week)", "subtract tens (last month)"],
    checks=["Half of 8 is 4.", "A square in 4 equal parts, 1 shaded: a quarter.", "8 counters on 4 plates: 2 each."],
    gate="if students cannot share equally into 4, stay here. Run the instructional assistant pre-teach: 20 counters dealt one at a time onto 4 plates.",
    vocab=[("quarter", "1 of 4 equal parts or groups"), ("equal groups", "the same number in each group"), ("altogether", "the whole amount")],
    words=["“How many are there altogether?”", "“Share them equally into 4 groups.”", "“How many in each group? That one group is the quarter.”",
           "“Can you halve it, then halve again?”"],
    routine="See it, touch it (deal into 4), say it, write it.",
    route=["Count the whole amount: 20 altogether.", "Deal one at a time into 4 equal groups.", "Check the groups are equal.",
           "Take 1 group: a quarter of 20 is 5.", "Link to a bar in 4 parts and an array in 4 rows; then halve, then halve again."],
    ido_watch=["<b>Writes the total (a quarter of 20 is 20):</b> “Point to just ONE group. That is the quarter.”",
               "<b>Shares into 2 groups:</b> “A quarter needs 4 equal groups. Count the plates.”"],
    talk="Partner A deals the counters onto 4 plates. Partner B points to one plate and says “A quarter of ___ is ___.” Swap.",
    wedo_watch=["<b>Halves only once (says a quarter of 12 is 6):</b> “Halve, then halve AGAIN.”",
                "<b>Says true for a quarter of 8 = 4:</b> “Share 8 onto 4 plates. How many on 1 plate?”"],
    stuck="Share 8 onto 4 plates first, then 12, then return to the bigger number.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 paper plates on the tables. Read each question aloud.",
    skip="Protect: share into 4, take 1 group, say “A quarter of ___ is ___.” Leave the table and the ★★★ problems until sharing is secure.",
    exits=["A quarter of 16 = 4: shares into 4 and takes 1 group.", "A quarter of a number is 3: the number is 12. Reasons back to the whole."],
    show="Show 12 counters. “Share into 4 equal groups. What is a quarter of 12? How do you know?” (also halve, then halve again).",
    stems="“There are ___ altogether.” “I share into 4 equal groups.” “There are ___ in each group.” “A quarter of ___ is ___.”",
    support="Counters, 4 paper plates, paper strips to fold in 4.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter, equal groups, altogether.",
                      point="A quarter of an amount is 1 of 4 equal groups, so we share the whole into 4 groups with the same number in each.",
                      ell="Pre-teach 3 words with counters: altogether (sweep the whole set), equal groups (same number on each plate), quarter (1 plate). Say “a quarter of 8 is 2”.",
                      student="“There are 8 altogether. I share into 4 equal groups. There are 2 in each group. A quarter of 8 is 2.” Rehearse: choral, partner, alone.",
                      tier2="Deal real counters onto 4 plates before any number sentence. Start with 8, then 12.",
                      watch="Students who write the total. Response: “Point to ONE plate.”")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "item": "counters"}
FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
CT = lambda n: {"k": "counters", "n": n}
attach(L, {
    "prereq": [
        N("In this problem we find half of 8.", "8 shared into 2 equal groups is 4 and 4; 1 group is half.",
          ["Look at the 2 plates.", "Count 1 plate: 4.", "Write 4."], "Frame: “Half of 8 is 4.”", "Share 8 counters onto 2 plates.",
          "Writing 8. Response: “Half is ONE plate.”", tools=[EG(2, 4)]),
        N("In this problem we check if 1 quarter is shaded.", "4 equal parts, 1 shaded: a quarter.",
          ["Count the equal parts: 4.", "1 is shaded.", "Circle yes."], "Frame: “It is a quarter.”", "Fold a paper square into 4.",
          "Circling no. Response: “4 equal parts, 1 shaded.”", tools=[FB(4)]),
        N("In this problem we share 8 counters onto 4 plates.", "Equal groups have the same number: 8 shares into 2, 2, 2 and 2.",
          ["Draw 1 counter on each plate.", "Go round again.", "Stop at 8. Count: 2 on each."], "Frame: “2 on each plate.”",
          "Give 8 real counters and 4 plates.", "Drawing 8 on one plate. Response: “Share them: one on each plate.”", tools=[EG(4, 2), CT(8)],
          stuck="Gate: if sharing into 4 is not secure, run the instructional assistant pre-teach (20 counters onto 4 plates)."),
    ],
    "ido": [
        N("In this problem we share 20 counters into 4 equal groups.", "Dealing one at a time keeps the 4 groups equal; 1 group of 5 is a quarter of 20.",
          ["Count: 20 altogether.", "Deal one at a time onto 4 plates.", "Count 1 plate: 5.", "Say “A quarter of 20 is 5.”"],
          "Point to the whole, then to 1 plate. Frame: “A quarter of 20 is 5.”", "Deal real counters onto 4 plates.",
          "Writing 20. Response: “The quarter is ONE group.”", say="“How many in each group? That one group is the quarter.”",
          student="“There are 20 altogether. I share into 4 equal groups. There are 5 in each group. A quarter of 20 is 5.”", tools=[EG(4, 5), CT(20)]),
        N("In this problem we use an array to find a quarter of 16.", "16 in 4 equal rows; 1 row is a quarter, 4.",
          ["Count the rows: 4.", "The rows are equal.", "Count 1 row: 4."], "Frame: “A quarter of 16 is 4.”",
          "Cover 3 rows with a card.", "Writing 16 or 8. Response: “1 row of 4 rows.”", tools=[{"k": "array", "rows": 4, "cols": 4}, CT(16)]),
    ],
    "wedo": [
        N("In this problem we find a quarter of 8.", "8 on 4 plates is 2 on each; 1 plate is a quarter.",
          ["Count the plates: 4.", "Count 1 plate: 2.", "Write 2."], "Partners: A counts plates, B counts 1 plate.",
          "Real counters on 4 plates.", "Writing 4 (the plates). Response: “How many ON 1 plate?”", tools=[EG(4, 2), CT(8)]),
        N("In this problem we halve, then halve again.", "Half of a half is a quarter: half of 12 is 6, half of 6 is 3.",
          ["Half of 12 = 6.", "Half of 6 = 3.", "A quarter of 12 = 3."], "Frame: “Half of 12 is 6. Half of 6 is 3.”",
          "Share 12 counters onto 2 plates, then share 1 plate again onto 2.", "Stopping at 6. Response: “Halve, then halve AGAIN.”",
          tools=[EG(2, 6), EG(4, 3)]),
        N("In this problem we check a quarter of 8 = 4.", "4 is half of 8; a quarter of 8 is 2, so it is false.",
          ["Share 8 onto 4 plates.", "1 plate has 2.", "2 is not 4: circle false."], "Frame: “It is false. A quarter of 8 is 2.”",
          "Real counters on 4 plates.", "Circling true (4 is in the question). Response: “How many on 1 of the 4 plates?”", tools=[EG(4, 2), CT(8)]),
        N("In this problem we find a quarter of 20 on a bar.", "4 equal parts make 20, so each part is 5.",
          ["The whole is 20.", "Try 5 in each part: 5, 10, 15, 20.", "Write 5 in each part."], "Frame: “A quarter of 20 is 5.”",
          "Share 20 counters onto 4 plates.", "Writing 4 in each part. Response: “Do 4, 4, 4, 4 make 20?”", tools=[EG(4, 5), FB(4)]),
    ],
    "youdo": [
        N("In this problem we find a quarter of 4.", "4 on 4 plates is 1 on each; 1 plate is a quarter.",
          ["Look at the ringed plate.", "Count: 1.", "Write 1."], "Frame: “A quarter of 4 is 1.”", "Real counters on 4 plates.",
          "Writing 4. Response: “1 plate only.”", tell="“Count only the ringed plate.”", tools=[EG(4, 1)]),
        N("In this problem we find a quarter of 8 with a bar.", "4 equal parts of 8: 2 in each part.",
          ["Count 1 part: 2.", "Write 2."], "Frame: “A quarter of 8 is 2.”", "Cover 3 parts with your hand.",
          "Writing 8. Response: “1 part only.”", tell="“Count 1 part of the bar.”", tools=[FB(4), EG(4, 2)]),
        N("In this problem we find a quarter of 12 with an array.", "4 equal rows of 3; 1 row is a quarter.",
          ["Count the rows: 4.", "Count the ringed row: 3.", "Write 3."], "Frame: “A quarter of 12 is 3.”", "Cover the other rows.",
          "Writing 4 (the rows). Response: “How many in 1 row?”", tell="“Count 1 row.”", tools=[{"k": "array", "rows": 4, "cols": 3}, EG(4, 3)]),
        N("In this problem we find a quarter of 16 on a bar.", "★★ 4 equal parts make 16, so each part is 4.",
          ["The whole is 16.", "Try 4 in each part: 4, 8, 12, 16.", "Write 4 in each part."], "Frame: “A quarter of 16 is 4.”",
          "Share 16 counters onto 4 plates.", "Writing 8 (half). Response: “4 parts, not 2.”", tell="“All 4 parts must be the same.”", tools=[EG(4, 4), FB(4)]),
        N("In this problem we complete a half and quarter table.", "★★ A quarter is half of a half: half of 8 is 4, half of 4 is 2.",
          ["Read 8: half is 4.", "Quarter of 8: half of 4 = 2.", "16: half is 8.", "Quarter of 16: half of 8 = 4."],
          "Frame: “Half of ___ is ___. A quarter of ___ is ___.”", "Use counters on 2 plates, then 4 plates.",
          "Writing the half in the quarter column. Response: “Halve AGAIN for a quarter.”", tell="“Halve for half. Halve again for a quarter.”",
          tools=[EG(2, 4), EG(4, 2), EG(4, 4)]),
        N("In this problem we choose the words for the shaded part.", "★★ 4 equal parts, 1 shaded: one quarter.",
          ["Count the equal parts: 4.", "Count the shaded parts: 1.", "Circle A, one quarter."], "Read the 4 choices aloud.",
          "Fold a strip into 4 to match.", "Circling one half. Response: “Half is 2 parts. Count the parts.”", tell="“Count the parts first.”", tools=[FB(4)]),
        N("In this problem a quarter of a number is 2.", "★★★ 1 part is 2, and all 4 parts are equal: 2, 4, 6, 8.",
          ["1 part is 2.", "All 4 parts are 2.", "Count: 2, 4, 6, 8.", "Write 8."], "Frame: “A quarter of 8 is 2.”",
          "Put 2 counters on each of 4 plates.", "Writing 2 or 4. Response: “How many on ALL 4 plates?”", tell="“All 4 parts are the same.”",
          reveals="Works back from a quarter to the whole. Skip if overloaded.", tools=[EG(4, 2)]),
        N("In this problem we check Ali's and Mona's answers.", "★★★ 4 groups of 5 make 20, so a quarter of 20 is 5: Mona is right.",
          ["Try Mona's 5: 5 + 5 + 5 + 5 = 20.", "It makes 20.", "Circle Mona."], "Frame: “Mona is right because 5 + 5 + 5 + 5 = 20.”",
          "Share 20 counters onto 4 plates.", "Circling Ali. Response: “Do 4 groups of 4 make 20?”", tell="“Check: do the 4 groups make the whole?”",
          reveals="Explains with a check. Skip if overloaded.", tools=[EG(4, 5), CT(20)]),
    ],
    "exit": [
        N("In this problem we find a quarter of 16.", "Share 16 into 4 equal groups: 4 in each.", ["Draw 16 counters, one on each plate at a time.", "Count 1 plate: 4.", "Write 4."],
          "Read the question aloud.", "Read aloud. Allow counters.", "Writing 16 or 8. Note it; do not correct during the exit ticket.",
          reveals="Shares into 4 and takes 1 group.", tools=[EG(4, 4)]),
        N("In this problem a quarter of a number is 3.", "4 equal parts of 3: 3, 6, 9, 12.", ["1 part is 3.", "4 parts: 3, 6, 9, 12.", "Write 12."],
          "Read the question aloud.", "Read aloud.", "Writing 3 or 6. Note it for tomorrow.", reveals="Reasons back from 1 group to the whole.", tools=[EG(4, 3)]),
    ],
})
finish(L)

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def QTR(n):
    """support card: a quarter of n by sharing onto 4 plates, then a bar in 4 equal parts."""
    q = n // 4
    return S([f"Count out {n} counters.", "Deal them one at a time onto 4 plates.", f"Count 1 plate: {q}."],
             [f"Draw a bar. Write {n} above it.", "Split it into 4 equal parts.", f"Write {q} in each part: " + " + ".join([str(q)] * 4) + f" = {n}."],
             f"“{n} shared into 4 equal groups is {q} in each group. 1 group is a quarter.”", [EG(4, q), CT(n), FB(4)])


def BACK(q):
    """support card: a quarter is q, find the whole."""
    return S([f"Put {q} counters on 1 plate.", f"Put {q} on each of the other 3 plates too.", f"Count them all: {4 * q}."],
             ["Draw a bar in 4 equal parts.", f"Write {q} in every part.", f"Count on in {q}s: " + ", ".join(str(q * i) for i in range(1, 5)) + "."],
             f"“All 4 quarters are the same. 4 groups of {q} make {4 * q}.”", [EG(4, q), FB(4)])


SUP = {
    "prereq": [
        S(["Count out 8 counters.", "Deal them onto 2 plates.", "Count 1 plate: 4."], ["Draw 8 dots. Draw a line down the middle.", "Count 1 side."], "“Half is 1 of 2 equal groups.”", [EG(2, 4)]),
        S(["Fold a paper square in half, then in half again.", "Open it: 4 equal parts.", "Color 1 part."], ["Draw a square in 4 equal parts.", "Shade 1 part: 1 quarter."], "“1 of 4 equal parts is a quarter.”", [FB(4)]),
        S(["Give 8 counters and 4 plates.", "Deal 1 to each plate, then again.", "Check: 2 on every plate."], ["Draw 4 circles.", "Draw 1 dot in each, then 1 more in each."], "“Equal groups have the same number.”", [EG(4, 2), CT(8)]),
    ],
    "ido": [QTR(20),
            S(["Build 16 cubes in 4 equal rows.", "Cover 3 rows with a card.", "Count the row you see: 4."], ["Draw 4 rows of 4 dots.", "Ring 1 row."], "“4 equal rows. 1 row is a quarter.”",
              [{"k": "array", "rows": 4, "cols": 4}, CT(16)])],
    "wedo": [QTR(8),
             S(["Count out 12 counters. Share onto 2 plates: 6 each.", "Take 1 plate. Share its 6 onto 2 more plates: 3 each.", "A quarter of 12 is 3."],
               ["Draw a bar of 12 in 2 halves: 6 and 6.", "Split each half again: 3, 3, 3, 3."], "“Half of a half is a quarter.”", [EG(2, 6), EG(4, 3)]),
             S(["Share 8 counters onto 4 plates: 2 each.", "Share 8 onto 2 plates: 4 each.", "4 is a half, not a quarter: false."], ["Draw 8 dots in 4 equal groups.", "Count 1 group: 2."],
               "“A quarter is smaller than a half: 4 groups, not 2.”", [EG(4, 2), EG(2, 4)]),
             QTR(20)],
    "youdo": [QTR(4), QTR(8),
              S(["Build 12 cubes in 4 equal rows of 3.", "Cover 3 rows.", "Count the row you see: 3."], ["Draw 4 rows of 3 dots.", "Ring 1 row."], "“4 equal rows. 1 row is a quarter.”",
                [{"k": "array", "rows": 4, "cols": 3}, EG(4, 3)]),
              QTR(16),
              S(["Share 8 counters onto 2 plates (half: 4), then onto 4 plates (quarter: 2).", "Do the same with 16: half 8, quarter 4."], ["Draw a bar in 2 parts, then split each part again.", "Write the numbers in the table."],
                "“Halve for a half. Halve again for a quarter.”", [EG(2, 4), EG(4, 2), EG(2, 8), EG(4, 4)]),
              S(["Fold a paper strip into 4 equal parts.", "Color 1 part.", "Match it to the picture."], ["Count the equal parts: 4.", "Count the shaded parts: 1."], "“1 shaded part out of 4 equal parts is one quarter.”", [FB(4)]),
              BACK(2),
              S(["Share 20 counters onto 4 plates.", "Count 1 plate: 5.", "Try 4 on each plate: only 16. So Ali is wrong."], ["Draw a bar of 20 in 4 parts.", "Write 5 in each: 5 + 5 + 5 + 5 = 20."],
                "“Check: do the 4 equal groups make the whole?”", [EG(4, 5), CT(20)])],
    "exit": [QTR(16), BACK(3)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we double 7.", steps=["7 + 7.", "7 + 3 = 10.", "4 more: 14."], point="Double 7 is 7 and 7 more: 10 and 4.",
        ell="Frame: “7 + 7 = 14.”", tier2="Show 7 counters in each of 2 rows.", watch="Writing 13. Response: “Count on 7 from 7.”", tools=[{"k": "tenframe", "count": 7, "count2": 7}],
        support=dict(concrete=["Put 7 counters in a ten frame. Add 7 more.", "3 fill the frame, 4 go in the next.", "10 and 4: 14."], visual=["Draw a number line 7 to 14.", "Jump 3 to 10, then 4 to 14."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 6, "to": 15, "jumps": [[7, 10, "+3"], [10, 14, "+4"]]}])),
    _gd(intro="In this box we write a number from tens and ones.", steps=["6 tens is 60.", "2 ones is 2.", "Write 62."], point="The tens digit says how many tens, the ones digit how many ones.",
        ell="Frame: “6 tens and 2 ones is 62.”", tier2="Give 6 rods and 2 cubes.", watch="Writing 26. Response: “Tens first.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 62}],
        support=dict(concrete=["Take 6 ten rods and 2 cubes.", "Count the rods: 10, 20 ... 60.", "Count on: 61, 62."], visual=["Draw 6 long lines and 2 dots.", "Count in 10s, then 1s."],
                     say="“Tens first, then ones.”", tools=[{"k": "bundles", "tens": 6, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 62}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10.", "Count on the ones to 16.", "Write 16."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “1 ten and 6 ones is 16.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10.”",
        tools=[{"k": "bundles", "tens": 1, "ones": 6}],
        support=dict(concrete=["Take 1 ten rod and 6 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 1 stick and 6 dots.", "Count 10, then the dots."],
                     say="“1 ten and 6 ones is 16.”", tools=[{"k": "bundles", "tens": 1, "ones": 6}])),
    _gd(intro="In this box we take 3 tens from 5 tens.", steps=["50 is 5 tens.", "Take away 3 tens.", "2 tens: 20."], point="5 tens take away 3 tens is 2 tens, like 5 − 3 = 2.",
        ell="Frame: “50 − 30 = 20.”", tier2="Give 5 ten rods.", watch="Writing 2. Response: “2 tens: how much is that?”", tools=[{"k": "bundles", "tens": 5, "ones": 0}],
        support=dict(concrete=["Lay down 5 ten rods: 50.", "Take away 3 rods.", "Count the rods left in 10s: 20."], visual=["Draw a number line in 10s.", "Jump back 30 from 50."],
                     say="“5 − 3 = 2, so 5 tens − 3 tens = 2 tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 20, "−30"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 6, "to": 15, "jumps": [[7, 10, "+3"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 7], "answer": 14}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 62}, {"k": "bundles", "tens": 6, "ones": 2}, {"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 16}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 20, "−30"]]}, {"k": "base10", "a": 50, "b": 30, "op": "-", "cols": ["T", "O"], "answer": 20}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "equalgroups", "groups": 4, "each": 2, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "counters", "n": 20}],
        [{"k": "array", "rows": 4, "cols": 4}, {"k": "equalgroups", "groups": 4, "each": 4, "total": 16}, {"k": "counters", "n": 16}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 4, "each": 2, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}],
        [{"k": "equalgroups", "groups": 4, "each": 2, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "counters", "n": 20}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 4, "each": 1, "item": "counters"}, {"k": "sharemat", "total": 4, "groups": 4, "mode": "share"}, {"k": "counters", "n": 4}],
        [{"k": "equalgroups", "groups": 4, "each": 2, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}],
        [{"k": "equalgroups", "groups": 4, "each": 4, "item": "counters"}, {"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "counters", "n": 16}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "equalgroups", "groups": 4, "each": 2, "item": "counters"}, {"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "counters", "n": 20}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 4, "each": 4, "item": "counters"}, {"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "counters", "n": 16}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 6, "to": 15, "jumps": [[7, 10, "+3"], [10, 14, "+4"]]}),
        ({"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 2}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 6}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[50, 20, "−30"]]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "array", "rows": 4, "cols": 4}, {"k": "counters", "n": 16}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 4, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "array", "rows": 4, "cols": 3}, {"k": "counters", "n": 12, "rows": 5}),
        ({"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "item": "counters"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 8, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 5, "item": "counters"}),
    ],
    "exit": [
        ({"k": "sharemat", "total": 16, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "fractionbar", "den": 4, "shaded": 1}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[61, 62, 63], answer=62, correct_when='Shows 62 (the number cards): 62', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 62}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 30 with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a quarter shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='build', prompt='Put 8 counters on 4 plates, then make the groups equal.', correct_when='Builds it: 2 on each plate', tool={'k': 'equalgroups', 'groups': 4, 'each': '?', 'total': 8, 'item': 'counters'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ in each group, a quarter of 20 = ___', correct_when='Says 20, 5, 20 and 5 (or holds up the cards): 20 altogether, 5 in each group. A quarter of 20 is 5.', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'array', 'rows': 4, 'cols': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 6, then 3. A quarter of 12 is 3.', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A quarter of 8 is 2. Half of 8 is 4.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (5 in each part)', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'item': 'counters'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'equalgroups', 'groups': 4, 'each': 1, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (4 in each part)', tool={'k': 'equalgroups', 'groups': 4, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8: half 4, quarter 2. 16: half 8, quarter 4.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'counters'}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '1 half', '1 whole'], answer='1 quarter', correct_when='Points to or taps 1 quarter: A. one quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'item': 'counters'}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Ali', 'Mona'], answer='Mona', correct_when='Points to or taps Mona: Mona. 5 + 5 + 5 + 5 = 20, so a quarter of 20 is 5.', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'counters'}),
    ],
})
