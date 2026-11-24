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
    Wm(wq("What fraction is shaded?", rect_parts([1, 1, 1, 1], shaded=(0,), w=240, h=80), "{B}"), "1/4", "What fraction is shaded?", "Fractions", "last week"),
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
        dict(prompt="Find 2 numbers that make 10 first. Find the total.", work=frs("7 + 6 + 3 = {S}"), a="16 (7 + 3 = 10, 10 + 6 = 16)",
             notes="Which 2 make 10? 7 and 3. Then 10 + 6 = 16."),
        dict(prompt="Find the total.", svg=dots3(4, 8, 2), work=fr(S3), a="4 + 8 + 2 = 14",
             notes="8 red and 2 yellow make 10. 10 + 4 = 14."),
        dict(prompt="Sara has 3 pens, 5 pencils and 7 crayons. How many does Sara have in all?", multistep=True,
             work=fr("{S} in all"), a="3 + 5 + 7 = 15 (3 + 7 = 10, 10 + 5 = 15)",
             notes="Write the 3 numbers. 3 and 7 make 10. 10 + 5 = 15."),
        dict(prompt="Circle True or False.", work=tfl("4 + 3 + 6 = 6 + 3 + 4"), a="True. Same numbers, same total: 13.",
             notes="Both sides have 4, 3 and 6. Any order: the same total, 13."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total.", svg=dots3(2, 5, 8), work=fr("2 + 5 + 8 = {S}"), a="15"),
        dict(stars=1, prompt="Find the total.", **cq("9 + 2 + 1 =", "12")),
        dict(stars=1, prompt="Find the total.", **cq("6 + 4 + 7 =", "17")),
        dict(stars=2, prompt="Add.", **cq("9 + 2 + 3 =", "14")),
        dict(stars=2, prompt="Find the missing number.", svg=tf_row(tf2(9, cell=34), tf2(0, cell=34), gap=24), work=fr("9 + {S} = 14"), a="5"),
        dict(stars=2, prompt="Ali has 6 red crayons, 6 blue crayons and 5 green crayons. How many crayons does Ali have?", multistep=True,
             work=fr("{S} crayons"), a="6 + 6 + 5 = 17 crayons"),
        dict(stars=3, prompt="Circle True or False.", work=tfl("5 + 8 + 5 = 8 + 10") + tfl("3 + 7 + 4 = 15"), a="True (18 = 18). False (3 + 7 + 4 = 14)."),
        dict(stars=3, prompt="Use 3 cards to make 15. Write the number sentence.", svg=cards([9, 1, 5, 4], w=70, h=70, fs=40),
             work=fr("{S} + {S} + {S} = 15"), a="9 + 1 + 5 = 15 (or 1 + 5 + 9, any order)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the total.", **cq("8 + 5 + 2 =", "15 (8 + 2 = 10, 10 + 5 = 15)")),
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
