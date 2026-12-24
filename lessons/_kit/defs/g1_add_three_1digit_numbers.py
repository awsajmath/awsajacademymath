"""Grade 1 · Add three 1-digit numbers.
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 7 teaching slides and its Guide D teaching guide
(Curriculum Hub). Grade 1 support-block lesson. Pictures are our own: three groups of counters in 3 colors and ten
frames. CCSS test formats added (gaps_by_lesson.md, OA test Q3 and Q5): word problems that add 3 numbers, "9 + 2 + 3 = ___",
the missing addend "9 + ___ = 14" and true / false equations. Year build yb23 (24 Nov)."""
import svg
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, pick, choices, wq, Wm, calc, nc,
                        dots3, tf2, tf_row, cards, rect_parts, F, INK)
from defs._yb01 import nl100
from defs._w07_g1 import b10


def tfl(text):
    return fr(f'{text} &nbsp; ' + pick("True", "False"))


S3 = "{S} + {S} + {S} = {S}"


def cq(expr, a):
    """a bare calculation (option A: grid cell)."""
    return dict(work=f'<p class="big">{expr}</p>', a=a, calc=True)


WARM4 = [
    calc("8 + 2 =", "10", "Addition", "fluency"),
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0,), w=240, h=80), "{B} fourth"), "1/4", "What fraction is shaded?", "Fractions", "last week"),
    Wm(wq("Circle the <b>greater</b> number.") + choices([56, 65]), "65", "Circle the greater number: 56 or 65.", "Compare", "last month"),
    Wm(wq("How many?", b10(34, s=11), "{B}"), "34", "3 tens and 4 ones. How many?", "Place value", "last term"),
]

L = dict(
    id="G1_Add_three_1digit_numbers", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numberline", "partwhole"],
    grade="Grade 1",
    title="Add three 1-digit numbers",
    ican="I can add three numbers. I look for 2 numbers that make 10 first.",
    ccss="1.OA.A.2, 1.OA.B.3",
    wrm="WRM Year 2 · Autumn Block 2 · Step 7",
    prereq=[
        dict(q=big("7 + 3 = {B}"), a="10", slide="7 + 3 = ___"),
        dict(q=big("10 + 6 = {B}"), a="16", slide="10 + 6 = ___"),
        dict(q=wq("Circle 2 numbers that make 10.", cards([4, 5, 6], w=70, h=70, fs=40)), a="4 and 6", slide="Which 2 numbers make 10: 4, 5, 6?"),
    ],
    intro=dict(
        vocab=[("total", "all the numbers added"), ("bond to 10", "2 numbers that make 10"), ("any order", "a different order, the same total")],
        svg=dots3(7, 6, 3),
        rule="Find 2 numbers that make 10. Add them first. Then add the last number: 7 + 3 = 10, 10 + 6 = 16.",
        stem="___ and ___ make 10. 10 + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find the total. Add the bond to 10 first.", svg=dots3(5, 9, 1),
             work=frs("9 + 1 = {S}", "10 + 5 = {S}", "5 + 9 + 1 = {S}"), a="10, 15, 15",
             notes="9 and 1 make 10. Then 10 + 5 = 15. We can add the numbers in any order."),
        dict(prompt="Same numbers, different order. Find each total.",
             work=frs("5 + 9 + 1 = 15", "1 + 5 + 9 = {S}", "9 + 1 + 5 = {S}"), a="15, 15",
             notes="The same 3 numbers, so the same total. Order does not change the total."),
        dict(prompt="Ali has 6 red crayons, 5 blue crayons and 4 green crayons. How many crayons does Ali have?", multistep=True,
             work=fr("{S} crayons"), a="6 + 5 + 4 = 15 crayons (6 + 4 = 10, 10 + 5 = 15)",
             notes="Write the 3 numbers. 6 and 4 make 10. 10 + 5 = 15 crayons."),
    ],
    wedo=[
        dict(prompt="Make 10 first.", work=frs("7 + 6 + 3 = {S}"), calc=False, a="16 (7 + 3 = 10, 10 + 6 = 16)",
             notes="Which 2 make 10? 7 and 3. Then 10 + 6 = 16."),
        dict(prompt="Find the total.", wide=True, svg=dots3(4, 8, 2), work=fr(S3), a="4 + 8 + 2 = 14",
             notes="8 red and 2 yellow make 10. 10 + 4 = 14."),
        dict(prompt="Sara has 3 pens, 5 pencils and 7 crayons. How many does Sara have in all?", multistep=True,
             work=fr("{S} in all"), a="3 + 5 + 7 = 15 (3 + 7 = 10, 10 + 5 = 15)",
             notes="Write the 3 numbers. 3 and 7 make 10. 10 + 5 = 15."),
        dict(prompt="Circle True or False.", work=tfl("4 + 3 + 6 = 6 + 3 + 4"), a="True. Same numbers, same total: 13.",
             notes="Both sides have 4, 3 and 6. Any order: the same total, 13."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total.", svg=dots3(2, 5, 8), work=fr("2 + 5 + 8 = {S}"), a="15"),
        dict(stars=1, prompt="", **cq("9 + 2 + 1 =", "12")),
        dict(stars=1, prompt="", **cq("6 + 4 + 7 =", "17")),
        dict(stars=2, prompt="Work it out.", **cq("9 + 2 + 3 =", "14")),
        dict(stars=2, prompt="Find the missing number.", svg=tf_row(tf2(9, cell=34), tf2(0, cell=34), gap=24), work=fr("9 + {S} = 14"), a="5"),
        dict(stars=2, prompt="Ali has 6 red crayons, 6 blue crayons and 5 green crayons. How many crayons does Ali have?", multistep=True,
             work=fr("{S} crayons"), a="6 + 6 + 5 = 17 crayons"),
        dict(stars=3, prompt="Circle True or False.", work=tfl("5 + 8 + 5 = 8 + 10") + tfl("3 + 7 + 4 = 15"), a="True (18 = 18). False (3 + 7 + 4 = 14)."),
        dict(stars=3, prompt="Use 3 cards to make 15. Write the number sentence.", svg=cards([9, 1, 5, 4], w=70, h=70, fs=40),
             work=fr("{S} + {S} + {S} = 15"), a="9 + 1 + 5 = 15 (or 1 + 5 + 9, any order)"),
    ],
    exit=[
        dict(wide=True, prompt="", **cq("8 + 5 + 2 =", "15 (8 + 2 = 10, 10 + 5 = 15)")),
        dict(wide=True, prompt="Find the missing number.", work=fr("8 + {S} = 15"), a="7"),
    ],
)
L["student_intro"] = "In this lesson we will add three numbers. We find 2 numbers that make 10 first. Then we add the last number."
finish_warm(L, WARM4, "Make 8 on a ten frame and fill it; fold a strip into 4; build both numbers with rods and cubes; count the rods in 10s.")

# ---------- Guide D (Y2 Aut B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 7 · Add three 1-digit numbers"
L["guide_url"] = "https://drive.google.com/file/d/1Y0QsbokqgtV9xdkdZ2R2jDrYXXpOjixS/view"
L["guide"] = guide(
    one="We can add three numbers in any order, so we find a pair that makes 10 first, then add the third: “___ and ___ make 10. 10 + ___ = ___.”",
    dnm="use each number once. Cross it off after you add it. The order does not change the total.",
    model="Three groups of counters in 3 colors; move the bond-to-10 pair onto one ten frame.",
    avoid="Forcing left to right. Counting all from 1. Column methods with regrouping.",
    strands=["addition (fluency)", "fractions (last week)", "compare (last month)", "place value (last term)"],
    checks=["7 + 3 = 10.", "10 + 6 = 16.", "4 and 6 make 10."],
    gate="if bonds to 10 are slow, practice them on a ten frame first: this lesson needs them.",
    vocab=[("total", "all the numbers added"), ("bond to 10", "2 numbers that make 10"), ("any order", "a different order, the same total")],
    words=["“Which 2 numbers make 10?”", "“Add those first. Then add the last one.”", "“Did you use every number once?”",
           "“Does the order change the total? How do you know?”"],
    routine="Spot the bond, make 10, add the rest, cross off each number.",
    route=["Read the 3 numbers. “Which 2 make 10?”", "Add that pair: 10 (fill a ten frame).", "Add the third number to 10.",
           "Same numbers in another order: same total.", "Word problems: write the 3 numbers, then add."],
    ido_watch=["<b>Uses a number twice (7 + 6, then 6 + 5):</b> “Each number is used once. Cross it off.”",
               "<b>Counts all from 1:</b> “Make 10 first. Then count on from 10.”"],
    talk="Partner A finds the bond to 10 and says it. Partner B adds the last number and says the total. Swap.",
    wedo_watch=["<b>Adds only 2 of the 3 numbers in a story:</b> “How many numbers are in the story? Write all 3.”",
                "<b>Circles False for the same numbers in a different order:</b> “Same numbers, same total.”"],
    stuck="Give 3 groups of real counters; slide the pair that makes 10 onto a ten frame.",
    indep="Check every student's first ★ problem within 2 minutes. Keep ten frames and counters on the tables. Read each question aloud.",
    skip="Protect: find the bond to 10, then add the third. Leave the ★★★ problems until that is secure.",
    exits=["15: makes 10 (8 + 2) and adds 5.", "7: finds a missing addend (8 + 7 = 15)."],
    show="Show 7 + 6 + 3. “Which 2 make 10? What is the total?” (7 + 3 = 10, 10 + 6 = 16.)",
    stems="“___ and ___ make 10. 10 + ___ = ___.” “The total is ___.” “It is True because ___.”",
    support="Ten frames, counters in 3 colors, and a 0 to 20 number line on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: total, bond to 10, any order.",
                      point="We can add numbers in any order and get the same total, so we choose the pair that makes 10 first. 10 + a number is easy.",
                      ell="Point to each group, then sweep all three: “total”. Swap two cards: “any order”. Students echo the stem.",
                      student="“7 and 3 make 10. 10 + 6 = 16.” Rehearse: choral, partner, on your own.",
                      tier2="Use 3 groups of real counters; slide the 2 groups that make 10 onto one ten frame.")

TF_ = lambda n: {"k": "tenframe", "count": n, "frames": 2}
NL = lambda *j: {"k": "numberline", "from": 0, "to": 20, "jumps": [list(x) for x in j]}
CNT = lambda n: {"k": "counters", "n": n}
attach(L, {
    "prereq": [
        N("In this problem we find a bond to 10.", "7 and 3 make 10.", ["Think of a ten frame with 7.", "3 empty squares.", "Write 10."],
          "Frame: “7 and 3 make 10.”", "Ten frame and counters.", "Writing 4 (subtracting). Response: “Add means put together.”",
          stuck="Gate: if bonds to 10 are slow, practice them first.", tools=[TF_(10)]),
        N("In this problem we add a number to 10.", "10 + 6 is 1 ten and 6 ones: 16.", ["Start at 10.", "Count on 6: 11 to 16.", "Write 16."],
          "Frame: “10 and 6 make 16.”", "A full ten frame and 6 counters.", "Writing 7 (counting 10 as 1). Response: “Start at 10.”", tools=[TF_(16)]),
        N("In this problem we spot a bond to 10.", "4 and 6 make 10.", ["Try 4 + 5: 9.", "Try 4 + 6: 10.", "Circle 4 and 6."],
          "Frame: “4 and 6 make 10.”", "Ten frame with 4; count the empty squares.", "Circling 5 and 6 (11). Response: “Add them. Is it 10?”", tools=[TF_(4)]),
    ],
    "ido": [
        N("In this problem we add 5, 9 and 1.", "9 and 1 make 10, so we add them first. 10 + 5 = 15.",
          ["Look for a bond to 10: 9 and 1.", "9 + 1 = 10.", "10 + 5 = 15.", "Write 15."], "Frame: “9 and 1 make 10. 10 + 5 = 15.”",
          "Slide the 9 and the 1 onto one ten frame.", "Adding 5 + 9 first and losing count. Response: “Which 2 make 10?”",
          say="“Add these two first, then this one.”", student="“9 and 1 make 10. 10 + 5 = 15.”", tools=[TF_(15), CNT(15)]),
        N("In this problem the order changes.", "The same 3 numbers in any order give the same total: 15.",
          ["Read 1 + 5 + 9: the same numbers.", "So the total is 15.", "Check: 9 + 1 = 10, 10 + 5 = 15."], "Frame: “The order does not change the total.”",
          "Move 3 number cards around.", "Working it all out again from 1. Response: “Are they the same numbers?”",
          student="“Same numbers, same total.”", tools=[CNT(15)]),
        N("In this problem Ali has 3 colors of crayons.", "We add all 3 numbers: 6 and 4 make 10, then 10 + 5 = 15.",
          ["Find the 3 numbers: 6, 5, 4.", "6 and 4 make 10.", "10 + 5 = 15.", "Write 15 crayons."], "Pre-teach “crayons”. Frame: “Ali has 15 crayons.”",
          "Write 6 + 5 + 4 on the grid, then draw 3 groups of dots.", "Adding only 2 numbers. Response: “How many colors? Add all 3.”",
          tools=[{"k": "objects", "items": [{"kind": "cube", "n": 6, "color": "red"}, {"kind": "cube", "n": 5, "color": "blue"}, {"kind": "cube", "n": 4, "color": "green"}]}]),
    ],
    "wedo": [
        N("In this problem we add 7, 6 and 3.", "7 and 3 make 10. 10 + 6 = 16.", ["Which 2 make 10? 7 and 3.", "10 + 6 = 16.", "Write 16."],
          "Partner A finds the bond, partner B adds the rest.", "Ten frames and counters.", "Adding 7 + 6 + 6 (6 twice). Response: “Cross off each number.”",
          tools=[TF_(16)]),
        N("In this problem 3 groups of counters.", "8 and 2 make 10. 10 + 4 = 14.", ["Count each group: 4, 8, 2.", "8 + 2 = 10.", "10 + 4 = 14.", "Write the sentence."],
          "Frame: “8 and 2 make 10. 10 + 4 = 14.”", "Put real counters on 2 ten frames.", "Writing 4 + 8 = 12 and stopping. Response: “Add the last group.”",
          tools=[TF_(14)]),
        N("In this problem Sara has pens, pencils and crayons.", "Add all 3: 3 and 7 make 10, 10 + 5 = 15.",
          ["Find the 3 numbers: 3, 5, 7.", "3 + 7 = 10.", "10 + 5 = 15."], "Pre-teach “pens”, “pencils”, “in all”.",
          "Draw 3 groups of dots on the grid.", "Writing 8 (3 + 5). Response: “Are there 2 numbers or 3?”", tools=[TF_(15)]),
        N("In this problem we check an equation.", "Both sides use 4, 3 and 6, so both are 13: True.", ["Left side: 4 + 3 + 6 = 13.", "Right side: 6 + 3 + 4 = 13.", "13 = 13: True."],
          "Frame: “It is True because both sides are 13.”", "Use number cards on each side.", "Circling False (different order). Response: “Are the numbers the same?”",
          tools=[CNT(13)]),
    ],
    "youdo": [
        N("In this problem 3 groups of counters.", "2 + 8 = 10. 10 + 5 = 15.", ["Find the bond: 2 and 8.", "10 + 5 = 15.", "Write 15."],
          "Frame: “2 and 8 make 10.”", "Real counters.", "Counting all from 1. Response: “Make 10 first.”",
          tell="“Look for 2 numbers that make 10.”", tools=[TF_(15)]),
        N("In this problem we add 9, 2 and 1.", "9 and 1 make 10. 10 + 2 = 12.", ["Bond: 9 and 1.", "10 + 2 = 12.", "Write 12 on the grid."],
          "Frame: “9 and 1 make 10.”", "Ten frame.", "Adding left to right and slipping (11, 13). Response: “Find the 10 first.”",
          tell="“The 10 can be at the start or the end.”", tools=[TF_(12)]),
        N("In this problem we add 6, 4 and 7.", "6 and 4 make 10. 10 + 7 = 17.", ["Bond: 6 and 4.", "10 + 7 = 17.", "Write 17."],
          "Frame: “6 and 4 make 10.”", "Ten frames.", "Writing 16. Response: “Count on 7 from 10.”", tell="“Cross off each number you add.”", tools=[TF_(17)]),
        N("In this problem no pair makes 10.", "9 + 2 = 11, then 11 + 3 = 14. Or 2 + 3 = 5, then 9 + 5 = 14.",
          ["Add 2 + 3 = 5.", "9 + 5: make 10 with 1, then 4 more.", "Write 14."], "Frame: “The total is 14.”",
          "Use 2 ten frames.", "Writing 13 (a counting slip). Response: “Rebuild it on 2 ten frames.”",
          tell="“No bond to 10? Add any 2 first.”", tools=[TF_(14), NL([9, 14, "+5"])]),
        N("In this problem we find a missing number.", "9 and what make 14? 9 + 1 = 10, then 4 more: 5.",
          ["Start at 9.", "Count on to 14: 10, 11, 12, 13, 14.", "That is 5 jumps.", "Write 5."], "Frame: “9 and 5 make 14.”",
          "Fill the first frame, then count the counters on the second.", "Writing 23 (adding). Response: “14 is the total.”",
          tell="“14 is the whole. Find the missing part.”", tools=[TF_(9), NL([9, 14, "?"])]),
        N("In this problem Ali has 3 colors of crayons.", "6 + 6 + 5 = 17: double 6 is 12, 12 + 5 = 17.",
          ["Write the 3 numbers: 6, 6, 5.", "6 + 6 = 12.", "12 + 5 = 17.", "Write 17 crayons."], "Frame: “Ali has 17 crayons.”",
          "Draw 3 groups of dots on the grid.", "Adding only 2 numbers. Response: “How many colors?”",
          tell="“Write all 3 numbers first.”", tools=[TF_(17)]),
        N("In this problem we check 2 equations.", "5 + 8 + 5 = 18 and 8 + 10 = 18, so True. 3 + 7 + 4 = 14, not 15: False.",
          ["5 + 5 = 10, 10 + 8 = 18. 8 + 10 = 18. True.", "3 + 7 = 10, 10 + 4 = 14. Not 15. False."], "Frame: “It is False because ___.”",
          "Work each side on the grid.", "Circling False because the right side is short. Response: “Work out both sides.”",
          tell="“Work out each side, then compare.”", reveals="Reads = as “the same as”. Skip if overloaded.", tools=[CNT(18)]),
        N("In this problem we choose 3 cards.", "9 and 1 make 10, and 10 + 5 = 15.", ["Look for a bond to 10: 9 and 1.", "15 is 10 + 5.", "Write 9 + 1 + 5 = 15."],
          "Frame: “9 and 1 make 10. 10 + 5 = 15.”", "Cut out the cards and move them.", "Using a card twice. Response: “Each card once.”",
          tell="“Make 10 first. What is left to make 15?”", reveals="Uses bonds flexibly. Skip if overloaded.", tools=[TF_(15)]),
    ],
    "exit": [
        N("In this problem we add 8, 5 and 2.", "8 and 2 make 10. 10 + 5 = 15.", ["Bond: 8 and 2.", "10 + 5 = 15."],
          "Read the question aloud.", "Read aloud; no prompting.", "Adding left to right and slipping. Note it.", reveals="15: uses a bond to 10."),
        N("In this problem we find a missing number.", "8 and 7 make 15.", ["Count on from 8 to 15: 7."],
          "Read the question aloud.", "Read aloud.", "Writing 23. Note it for tomorrow.", reveals="7."),
    ],
})

from defs._yb24 import finish as _finish  # teacher wording: fractions in words, never a slash
_finish(L)


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, CNT, BUN, PV, FB, CMP, HUND, OBJ  # noqa: E402

add_support(L, {
    "prereq": [
        S(["Put 7 counters on a ten frame.", "Fill the empty squares: 3 more.", "The frame is full: 10."], ["Draw a ten frame with 7 dots.", "Draw 3 more dots. Count: 10."],
          "“7 and 3 make 10. The frame is full.”", [TF(7), NL(0, 10, [7, 10, "+3"])]),
        S(["Put a full ten frame and 6 counters.", "Say 10, then count on: 11 to 16."], ["Draw 1 rod and 6 dots.", "1 ten and 6 ones is 16."],
          "“Start at 10. Count on 6.”", [TF(10, 6), BUN(16)]),
        S(["Put 4 counters on a ten frame.", "Try 5 more: not full. Try 6 more: full."], ["Draw a ten frame with 4 dots.", "Count the empty squares: 6."],
          "“4 and 6 make 10.”", [TF(4), NL(0, 10, [4, 10, "+6"])]),
    ],
    "ido": [
        S(["Make 3 groups: 5, 9 and 1 counters.", "Slide the 9 and the 1 onto one ten frame: full.", "Add the 5: 15."], ["Draw the 3 groups.", "Loop 9 and 1: 10. Then 10 and 5."],
          "“9 and 1 make 10. 10 + 5 = 15.”", [TF(10, 5), CNT(15)]),
        S(["Use 3 number cards: 5, 9, 1.", "Move them into a new order.", "Count the counters again: still 15."], ["Draw the 3 groups in each order.", "Same dots each time: 15."],
          "“Same numbers. Same total.”", [CNT(15), TF(10, 5)]),
        S(["Use 6 red, 5 blue and 4 green cubes.", "Put the 6 and the 4 together: 10.", "Add the 5: 15."], ["Draw 3 groups of crayons.", "Loop 6 and 4: 10. Then 5 more."],
          "“6 and 4 make 10. Then add 5.”", [OBJ(("cube", 6, "red"), ("cube", 5, "blue"), ("cube", 4, "green")), TF(10, 5)]),
    ],
    "wedo": [
        S(["Make groups of 7, 6 and 3 counters.", "Put the 7 and 3 on one ten frame: full.", "Add the 6: 16."], ["Draw 7, 6 and 3 dots.", "Loop 7 and 3. Write 10. Then 10 + 6."],
          "“Find the 10 first.”", [TF(10, 6), NL(0, 20, [7, 10, "+3"], [10, 16, "+6"])]),
        S(["Make groups of 4, 8 and 2 counters.", "Put the 8 and 2 on one frame: full.", "Add the 4: 14."], ["Loop the 8 and the 2 on the picture.", "Write 10, then 10 + 4."],
          "“8 and 2 make 10.”", [TF(10, 4), CNT(14)]),
        S(["Put out 3 pens, 5 pencils and 7 crayons (or cubes).", "Put the 3 and 7 together: 10.", "Add the 5: 15."], ["Draw 3 groups of dots.", "Loop 3 and 7: 10. Then 5 more."],
          "“3 groups, so 3 numbers to add.”", [OBJ(("cube", 3, "red"), ("cube", 5, "blue"), ("cube", 7, "green")), TF(10, 5)]),
        S(["Make 4, 3 and 6 counters on one side.", "Make 6, 3 and 4 on the other side.", "Count both: 13 and 13."], ["Draw both sides as dots.", "Same dots, same total."],
          "“Both sides have 4, 3 and 6. Both are 13.”", [CNT(13), TF(10, 3)]),
    ],
    "youdo": [
        S(["Make groups of 2, 5 and 8 counters.", "Put the 2 and 8 together: 10.", "Add the 5: 15."], ["Loop 2 and 8 on the picture.", "Write 10, then 10 + 5."],
          "“2 and 8 make 10.”", [TF(10, 5), CNT(15)]),
        S(["Make 9, 2 and 1 counters.", "Put the 9 and 1 on a frame: full.", "Add the 2: 12."], ["Draw 9, 2 and 1 dots.", "Loop 9 and 1. Then 10 + 2."],
          "“9 and 1 make 10.”", [TF(10, 2), NL(0, 20, [9, 10, "+1"], [10, 12, "+2"])]),
        S(["Make 6, 4 and 7 counters.", "Put the 6 and 4 on a frame: full.", "Add the 7: 17."], ["Draw the dots. Loop 6 and 4.", "10 and 7 is 17."],
          "“6 and 4 make 10.”", [TF(10, 7), CNT(17)]),
        S(["Make 9, 2 and 3 counters.", "No pair makes 10. Add 2 and 3: 5.", "Put 9 on a frame. Move 1 of the 5 to fill it. 4 left: 14."], ["Draw a number line.", "Start at 9. Jump 1 to 10, then 4 to 14."],
          "“No 10? Add any 2 first. Then make 10.”", [TF(9, 5), NL(0, 20, [9, 10, "+1"], [10, 14, "+4"])]),
        S(["Put 9 counters on a ten frame.", "Add counters until there are 14.", "Count the ones you added: 5."], ["Draw a number line 9 to 14.", "Count the jumps: 5."],
          "“14 is the whole. 9 is one part. Find the other part.”", [TF(9), NL(9, 14, [9, 14, "?"]), {"k": "partwhole", "whole": 14, "parts": [9, "?"]}]),
        S(["Use 6 red, 6 blue and 5 green cubes.", "Double 6: 12.", "Add the 5: 17."], ["Draw 3 groups of crayons.", "Loop the 2 sixes: 12. Then 5 more."],
          "“Write all 3 numbers. Then add.”", [OBJ(("cube", 6, "red"), ("cube", 6, "blue"), ("cube", 5, "green")), TF(10, 7)]),
        S(["Build each side with counters.", "5 + 8 + 5: 18. 8 + 10: 18. Same.", "3 + 7 + 4: 14, not 15."], ["Draw dots for each side.", "Count both sides. Same? True."],
          "“Work out both sides. Then compare.”", [CNT(18), TF(10, 8), CNT(14)]),
        S(["Use the 4 cards: 9, 1, 5, 4.", "Pick 9 and 1: 10.", "What makes 10 into 15? The 5."], ["Draw a ten frame full and 5 more.", "That is 9 + 1 + 5."],
          "“Make 10 first. Then what is left to 15?”", [TF(10, 5), NL(0, 20, [9, 10, "+1"], [10, 15, "+5"])]),
    ],
    "exit": [
        S(["Make 8, 5 and 2 counters.", "Put the 8 and 2 on a frame: full.", "Add the 5: 15."], ["Loop 8 and 2. Write 10.", "10 + 5 = 15."],
          "“8 and 2 make 10.”", [TF(10, 5), CNT(15)]),
        S(["Put 8 counters on a ten frame.", "Add counters until there are 15.", "Count the ones you added: 7."], ["Draw a number line 8 to 15.", "Count the jumps: 7."],
          "“15 is the whole. Find the missing part.”", [TF(8, 7), NL(8, 15, [8, 15, "?"])]),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 2.", ["Show 8 on a ten frame.", "Add 2 more.", "The frame is full: 10."], "8 and 2 make 10.",
      "Frame: “8 + 2 = ___.”", "Use a ten frame and counters.", "Writing 82 or 6. Response: “Add means put together. Count them.”", [TF(8), NL(0, 10, [8, 10, "+2"])],
      S(["Put 8 counters on a ten frame.", "Add 2 more. Count: 10."], ["Draw a ten frame with 8 dots.", "Draw 2 more dots: full."], "“8 and 2 make 10.”", [TF(8), TF(10)])),
    W("In this box we name the shaded part.", ["Count the equal parts: 4.", "Count the shaded parts: 1.", "1 of 4 equal parts is 1 quarter."], "4 equal parts, 1 shaded: 1 quarter.",
      "Frame: “1 of 4 equal parts is shaded.”", "Fold a paper strip into 4. Color 1 part.", "Writing 1 half. Response: “How many equal parts?”", [FB(4, 1)],
      S(["Fold a paper strip in half, then in half again: 4 parts.", "Color 1 part."], ["Draw a bar in 4 equal parts.", "Shade 1 part."], "“4 equal parts. 1 is shaded.”", [FB(4, 1)])),
    W("In this box we compare 56 and 65.", ["Look at the tens first.", "56 has 5 tens. 65 has 6 tens.", "6 tens is more: circle 65."], "Compare the tens first.",
      "Frame: “65 is greater than 56.”", "Build both with rods and cubes.", "Circling 56 (it has a 6). Response: “Which has more tens?”", [CMP(56, 65), BUN(56), BUN(65)],
      S(["Build 56 and 65 with rods and cubes.", "Line up the rods. 65 has 1 more rod."], ["Find 56 and 65 on a hundred square.", "65 comes later: it is greater."], "“More tens means greater.”", [BUN(65), HUND([56, 65])])),
    W("In this box we find 3 tens and 4 ones.", ["Count the rods in 10s: 10, 20, 30.", "Count on the cubes: 31, 32, 33, 34.", "Write 34."], "3 tens and 4 ones is 34.",
      "Frame: “3 tens and 4 ones is ___.”", "Build it with rods and cubes.", "Writing 43. Response: “Tens digit first.”", [BUN(34), PV(34)],
      S(["Build 3 rods and 4 cubes.", "Count in 10s, then on in 1s: 34."], ["Write 3 under T and 4 under O.", "Read it: 34."], "“3 tens and 4 ones is 34.”", [BUN(34), PV(34)])),
])
L["warm4"][1]["a"] = "1 fourth"  # no slash fraction on the answer slide


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 10, "+2"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 2], "answer": 10}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "compare", "a": 56, "b": 65}, {"k": "bundles", "tens": 5, "ones": 6}, {"k": "hundred", "shade": [56, 65]}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "pvchart", "digits": 34, "cols": ["T", "O"]}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 10, "+3"]]}],
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [10, 6], "answer": 16}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[10, 16, "+6"]]}],
        [{"k": "tenframe", "count": 4, "frames": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 10, "+6"]]}, {"k": "counters", "n": 4, "rows": 5}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "partwhole", "whole": 16, "parts": [10, 6]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 16, "+6"]]}],
        [{"k": "tenframe", "count": 14, "frames": 2}, {"k": "partwhole", "whole": 14, "parts": [10, 4]}, {"k": "partmat", "whole": 14, "parts": [10, 4], "start": "parts"}],
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "partwhole", "whole": 13, "parts": [10, 3]}, {"k": "partmat", "whole": 13, "parts": [10, 3], "start": "parts"}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "partwhole", "whole": 12, "parts": [10, 2]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 12, "+2"]]}],
        [{"k": "tenframe", "count": 17, "frames": 2}, {"k": "partwhole", "whole": 17, "parts": [10, 7]}, {"k": "partmat", "whole": 17, "parts": [10, 7], "start": "parts"}],
        [{"k": "tenframe", "count": 14, "frames": 2}, {"k": "partwhole", "whole": 14, "parts": [9, 5]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 14, "+5"]]}],
        [{"k": "tenframe", "count": 9, "frames": 2}, {"k": "partwhole", "whole": 14, "parts": [9, "?"]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 14, "?"]]}],
        [{"k": "tenframe", "count": 17, "frames": 2}, {"k": "partwhole", "whole": 17, "parts": [10, 7]}, {"k": "partmat", "whole": 17, "parts": [10, 7], "start": "parts"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 8}, {"k": "partwhole", "whole": 18, "parts": [10, 8]}, {"k": "partmat", "whole": 18, "parts": [10, 8], "start": "parts"}],
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [10, 5]}, {"k": "partmat", "whole": 15, "parts": [10, 5], "start": "parts"}],
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "partwhole", "whole": 15, "parts": [8, 7]}, {"k": "numberline", "from": 8, "to": 15, "jumps": [[8, 15, "?"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2}, {"k": "tenframe", "count": 10, "frames": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "base10", "a": 56, "b": 65, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [56, 65]}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 7, "frames": 2}, {"k": "tenframe", "count": 10, "frames": 2}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "counters", "n": 16, "rows": 5}),
        ({"k": "tenframe", "count": 4, "frames": 2}, {"k": "tenframe", "count": 4, "count2": 6}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "counters", "n": 15}),
        ({"k": "counters", "n": 15}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}),
        ({"k": "objects", "items": [{"kind": "cube", "n": 6, "color": "red"}, {"kind": "cube", "n": 5, "color": "blue"}, {"kind": "cube", "n": 4, "color": "green"}]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "counters", "n": 16, "rows": 5}),
        ({"k": "counters", "n": 14}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 4}),
        ({"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 5, "color": "blue"}, {"kind": "cube", "n": 7, "color": "green"}]}, {"k": "counters", "n": 15, "rows": 5}),
        ({"k": "counters", "n": 13}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 3}),
    ],
    "youdo": [
        ({"k": "counters", "n": 15}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}),
        ({"k": "counters", "n": 12, "rows": 5}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}),
        ({"k": "counters", "n": 17}, {"k": "counters", "n": 17, "rows": 5}),
        ({"k": "counters", "n": 14, "rows": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}),
        ({"k": "tenframe", "count": 9, "frames": 2}, {"k": "numberline", "from": 9, "to": 14, "jumps": [[9, 14, "?"]]}),
        ({"k": "objects", "items": [{"kind": "cube", "n": 6, "color": "red"}, {"kind": "cube", "n": 6, "color": "blue"}, {"kind": "cube", "n": 5, "color": "green"}]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}),
        ({"k": "counters", "n": 18}, {"k": "counters", "n": 14}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "tenframe", "count": 15, "frames": 2}),
    ],
    "exit": [
        ({"k": "counters", "n": 15}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}),
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "numberline", "from": 8, "to": 15, "jumps": [[8, 15, "?"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 + 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 8, 'frames': 2}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[56, 65], answer=65, correct_when='Points to or taps 65: 65', tool={'k': 'compare', 'a': 56, 'b': 65}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 6 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='point', prompt='Point to 2 numbers that make 10.', correct_when='Points to 4 and 6', tool={'k': 'tenframe', 'count': 4, 'frames': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '9 + 1 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '5 + 9 + 1 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 10, 15 and 15 (or holds up the cards): 10, 15, 15', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '1 + 5 + 9 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '9 + 1 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15 and 15 (or holds up the cards): 15, 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show how many crayons with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: 6 + 5 + 4 = 15 crayons (6 + 4 = 10, 10 + 5 = 15)', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
    ],
    "wedo": [
        dict(mode='build', prompt='Make 10 first, using counters on the ten frame.', correct_when='Builds it: 16 (7 + 3 = 10, 10 + 6 = 16)', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 + ___ + ... = ...', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '4 + 8 + ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '4 + 8 + 2 = ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 4, 8, 2 and 14 (or holds up the cards): 4 + 8 + 2 = 14', tool={'k': 'tenframe', 'count': 14, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: 3 + 5 + 7 = 15 (3 + 7 = 10, 10 + 5 = 15)', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Same numbers, same total: 13.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'tenframe', 'count': 17, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 14, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 9, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many crayons with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 after the steps: 6 + 6 + 5 = 17 crayons', tool={'k': 'tenframe', 'count': 17, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True (18 = 18). False (3 + 7 + 4 = 14).', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ + ... + ... = 15.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '9 + ___ + ... = 15.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '9 + 1 + ___ = 15.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 9 + 1 + 5 = 15 (or 1 + 5 + 9, any order) (or holds up the cards): 9 + 1 + 5 = 15 (or 1 + 5 + 9, any ...', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 after the steps: 15 (8 + 2 = 10, 10 + 5 = 15)', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 7}),
    ],
})
