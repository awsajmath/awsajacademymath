"""Grade 2 · Represent numbers to 100.
Sources: WRM Y3 Autumn Block 1 (Place value) Step 1 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A 2-digit number is a number of tens and a number of ones; 10 ones make 1 ten. Read numbers from
a bead string and base 10 (any layout), exchange 1 ten for 10 ones (41 = 3 tens and 11 ones), and record with lines
and dots (a line is a ten, a dot is a one). Place value counters are not used (WRM: they hide that a ten is 10 ones).
Test format added (CCSS G2 NBT test Q3): count tens rods and say how many groups of 100 (10 tens = 100).
Also practised: circle all that apply, multiple choice, True / False with Explain. Pictures are our own. Year build yb77."""
from defs._k_w09 import trk
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, beads, tens_rods, ld,
                        drawbox, lettered, hrods)

TO = "{B} tens and {B} ones"
NUM = "The number is {B}."

WARM4 = [
    calc("6 + 4 =", "10", "Addition facts", "fluency"),
    Wm(wq("Count in 10s.", trk([10, 20, 30, None], cell=78, h=66, fs=32)), "40", "Count in 10s: 10, 20, 30, ___", "Counting", "last term"),
    calc("15 − 5 =", "10", "Subtraction", "last term"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=78, h=66, fs=32)), "20", "Count in 5s: 5, 10, 15, ___", "Counting", "earlier grade"),
]

L = dict(
    id="G2_Represent_numbers_to_100", warm_h=30, check_h=48,
    tools=["rod", "cube", "pvchart", "hundred", "numberline"],
    grade="Grade 2",
    title="Represent numbers to 100",
    ican="I can show a number to 100 as tens and ones.",
    ccss="2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 1",
    prereq=[
        dict(q=wq("10 ones make how many tens?", tens_rods(0, 10, s=22), "{B} ten"), a="1", slide="10 ones = ___ ten"),
        dict(q=wq("How many cubes?", tens_rods(1, 4, s=20), "{B}"), a="14", slide="1 ten and 4 ones. How many cubes?"),
        dict(q=wq("Count in 10s.", trk([40, 50, 60, None], cell=78, h=66, fs=32)), a="70", slide="40, 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("tens", "groups of 10"), ("ones", "single objects"), ("exchange", "swap 10 ones for 1 ten")],
        svg=tens_rods(4, 2, s=24),
        rule="Count the tens first: 10, 20, 30, 40. Then the ones: 41, 42. 4 tens and 2 ones make 42.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the beads.", svg=beads(23, r=14), work=frs(TO, NUM), a="2 tens and 3 ones. 23.",
             notes="Each color is a ten. Count the tens: 10, 20. Then the ones: 21, 22, 23."),
        dict(wide=True, prompt="Count the tens and ones.", svg=tens_rods(4, 2, s=24), work=frs(TO, NUM), a="4 tens and 2 ones. 42.",
             notes="A rod is a ten. 10, 20, 30, 40, then 41, 42. The 4 is the tens digit."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the pictures that show 32.", svg=lettered([hrods(3, 2, s=20), hrods(2, 3, s=20), ld(3, 2, h=104, gap=36, r=10)], gap=60),
             work=choices(["A", "B", "C"]), a="A and C",
             notes="A: 3 tens 2 ones. B: 2 tens 3 ones is 23. C: 3 lines and 2 dots is 32. Count tens and ones, not the shape of the picture."),
        dict(wide=True, prompt="Exchange 1 ten for 10 ones. Complete.", svg=tens_rods(4, 1, s=20), work=frs("41 = 4 tens and {B} one", "41 = 3 tens and {B} ones"),
             a="1; 11", notes="Break 1 rod into 10 cubes. 3 tens are left. 1 one + 10 ones = 11 ones. Still 41."),
        dict(wide=True, prompt="Draw 43 with lines and dots.", svg=drawbox(900, 220, "a line = 1 ten · a dot = 1 one"), work=fr(TO),
             a="4 lines and 3 dots. 4 tens and 3 ones.", notes="4 lines for the tens, 3 dots for the ones. Do not draw the cubes in each ten."),
        dict(wide=True, prompt="Tiny says: “This shows 34.” Circle True or False. Explain.", svg=ld(4, 3, h=120), work=TF + fr(NUM),
             a="False. 4 tens and 3 ones is 43.", notes="Count the lines first: 4 tens is 40. 3 dots: 43. Tiny swapped the digits."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tens and ones.", svg=tens_rods(5, 6, s=20), work=fr(NUM), a="56"),
        dict(stars=1, wide=True, prompt="Count the beads.", svg=beads(37, r=17, per=20), work=frs(TO, NUM), a="3 tens and 7 ones. 37."),
        dict(stars=1, prompt="Write the number.", svg=ld(6, 4, h=120), work=fr(NUM), a="64"),
        dict(stars=2, prompt="Draw 50 with lines and dots.", svg=drawbox(600, 300), work=fr(TO), a="5 lines, 0 dots. 5 tens and 0 ones."),
        dict(stars=2, wide=True, prompt="Exchange 1 ten for 10 ones. Complete.", svg=tens_rods(4, 7, s=20), work=frs("47 = 4 tens and {B} ones", "47 = 3 tens and {B} ones"), a="7; 17"),
        dict(stars=2, prompt="Which number is 8 tens and 5 ones? Circle it.", work=mc(["58", "85", "805"]), a="b) 85"),
        dict(stars=3, wide=True, prompt="10 tens make 100. Count the tens. How many groups of 100?", svg=tens_rods(10, 0, s=19),
             work=frs("There are {B} tens.", "{B} tens = {B}"), a="10 tens; 10 tens = 100. 1 group of 100."),
        dict(stars=3, prompt="Use the cards 7, 0 and 2. Make the smallest 2-digit number. Explain.", work=choices([7, 0, 2]) + fr(NUM),
             a="20. 0 tens is not a 2-digit number, so 2 goes in the tens."),
    ],
    exit=[
        dict(wide=True, prompt="Draw 52 with lines and dots.", svg=drawbox(800, 240), work=fr(TO), a="5 lines, 2 dots. 5 tens and 2 ones."),
        dict(wide=True, prompt="A bead string has 6 tens and 7 ones. Write the number.", work=fr(NUM), a="67"),
    ],
)
L["student_intro"] = "In this lesson we will show numbers to 100 as tens and ones. 10 ones make 1 ten."
finish_warm(L, WARM4, "Count on from 6 with fingers for box 1; a hundred square for box 2; count back on a number line for box 3; count in 5s with hands for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 1 · Represent numbers to 100"
L["guide_url"] = ""
L["guide"] = guide(
    one="A 2-digit number is a number of tens and a number of ones, and 10 ones make 1 ten: “There are ___ tens and ___ ones. The number is ___.”",
    dnm="count a ten as 10, not 1. The first digit is the tens: 4 tens and 3 ones is 43, not 34. A line is a ten, a dot is a one.",
    model="Bead strings and base 10 (a rod is 10 cubes long), then lines and dots to record.",
    avoid="Place value counters (they hide that a ten is 10 ones). Numbers past 100.",
    strands=["addition facts (fluency)", "counting in 10s (last term)", "subtraction (last term)", "counting in 5s (earlier grade)"],
    checks=["10 ones = 1 ten.", "1 ten and 4 ones is 14.", "40, 50, 60, 70."],
    gate="if “10 ones = 1 ten” is not secure, stop here. Make a ten from 10 cubes and put it beside a rod: the same length.",
    vocab=[("tens", "groups of 10"), ("ones", "single objects"), ("exchange", "swap 10 ones for 1 ten")],
    words=["“How many ones make 1 ten?”", "“How many tens? How many ones?”", "“Is it quicker to count in ones or in tens?”", "“How else can you show this number?”"],
    routine="See it, touch it (tens first, then ones), say it with the stem, write it.",
    route=["Recap: 10 ones = 1 ten; count in 10s.", "Bead string: 23 (2 tens, 3 ones).", "Base 10: 42.", "Which pictures show 32? Count tens and ones in any layout.",
           "Exchange: 41 = 3 tens and 11 ones.", "Record with lines and dots."],
    ido_watch=["<b>Counts a rod as 1:</b> “How many cubes long is a rod? Count with me: it is 10.”", "<b>Says “four two”:</b> “Say it: 4 tens and 2 ones. Forty-two.”"],
    talk="Partner A builds a number with rods and cubes. Partner B says the stem: “___ tens and ___ ones. The number is ___.” Swap.",
    wedo_watch=["<b>Picks B for 32:</b> “Count the tens in B. 2 tens is 20.”", "<b>Agrees with Tiny:</b> “Which digit tells the tens? Count the lines.”"],
    stuck="Use a smaller number (23) with real rods and cubes. Cover the ones, count the tens, then show the ones.",
    indep="Check every child's first ★ problem within 2 minutes. Rods and cubes on every table. Read each question aloud.",
    skip="Protect: read and write numbers as tens and ones; lines and dots. Leave digit cards (★★★) until the core is secure.",
    exits=["52: 5 lines, 2 dots; 5 tens and 2 ones.", "6 tens and 7 ones is 67."],
    show="Show Tiny's picture of 43 read as “34”. “Is Tiny right? How do you know?” (No: 4 tens and 3 ones is 43.)",
    stems="“There are ___ tens and ___ ones.” “The number is ___.” “Ten ones are equal to one ten.” “A line is a ten; a dot is a one.”",
    support="Base 10 rods and cubes, bead strings, straws in bundles of 10, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tens, ones and exchange.",
                      point="A rod is 10 cubes joined, so we count rods in 10s: 10, 20, 30, 40. Then we count on the ones: 41, 42. 4 tens and 2 ones make 42.",
                      ell="Hold up a rod: “ten.” A cube: “one.” Swap 10 cubes for a rod: “exchange.” Students echo.",
                      student="“There are 4 tens and 2 ones. The number is 42.” Choral, partner, alone.",
                      tier2="Lay 10 cubes next to a rod: the same length. Then build 42.",
                      watch="Children who count each rod as 1. Response: “Count the cubes in a rod. It is 10.”")

R = lambda t, o: {"k": "rod", "n": t}
HS = {"k": "hundred"}
PVC = lambda d: {"k": "pvchart", "cols": ["T", "O"], "digits": d}
attach(L, {
    "prereq": [
        N("In this problem we exchange 10 ones.", "10 single cubes join to make 1 rod: 1 ten.", ["Count 10 cubes.", "Join them.", "Write 1."],
          "Frame: “10 ones make 1 ten.”", "Join 10 real cubes and lay them by a rod.", "Writing 10. Response: “How many rods do 10 cubes make?”", tools=[R(1, 0)],
          stuck="Gate: if this is not secure, build a ten from 10 cubes before the lesson."),
        N("In this problem we count a ten and 4 ones.", "The rod is 10; count on 4: 11, 12, 13, 14.", ["Say 10 for the rod.", "Count on the cubes.", "Write 14."],
          "Frame: “1 ten and 4 ones is 14.”", "Real rod and cubes.", "Writing 5 (rod counted as 1). Response: “The rod is 10.”", tools=[PVC("14")]),
        N("In this problem we count in 10s.", "Each step adds 1 ten: 60, then 70.", ["Say 40, 50, 60.", "Add 1 more ten.", "Write 70."], "Frame: “After 60 comes 70.”",
          "Hundred square: go down 1 row.", "Writing 61. Response: “We count in 10s.”", tools=[HS]),
    ],
    "ido": [
        N("In this problem we count a bead string.", "Each color is a group of 10 beads, so we count the colors in 10s: 10, 20. Then the ones: 21, 22, 23.",
          ["Count the tens: 10, 20.", "Count on the ones: 21, 22, 23.", "Say: “2 tens and 3 ones. The number is 23.”"],
          "Point to a color group: “ten.” Frame: “There are 2 tens and 3 ones.”", "A real bead string; slide each ten across.",
          "Counting every bead from 1. Response: “Is it quicker to count in tens?”", say="“How many tens? How many ones?”", tools=[R(2, 3)]),
        N("In this problem we read base 10.", "A rod is 10 cubes long, so 4 rods are 40. 2 more cubes make 42. The tens digit is 4.",
          ["Touch each rod: 10, 20, 30, 40.", "Touch each cube: 41, 42.", "Write 42: 4 tens, 2 ones."],
          "Frame: “4 tens and 2 ones. The number is 42.”", "Build it with real rods and cubes.", "Writing 24. Response: “Which digit is the tens? How many rods?”",
          tools=[PVC("42")]),
    ],
    "wedo": [
        N("In this problem we find all the pictures of 32.", "The layout can change; the number depends on how many tens and ones. A and C show 3 tens and 2 ones.",
          ["Count tens and ones in A: 32.", "In B: 2 tens, 3 ones, 23.", "In C: 3 lines, 2 dots, 32.", "Circle A and C."],
          "Teach “circle all”: there may be more than 1. Frame: “A shows 3 tens and 2 ones.”", "Build 32 with rods; hold it next to each picture.",
          "Circling B. Response: “How many tens in B?”", tools=[PVC("32")]),
        N("In this problem we exchange 1 ten for 10 ones.", "We can break 1 ten into 10 ones. 41 is still 41: 3 tens and 11 ones.",
          ["41 = 4 tens and 1 one.", "Break 1 rod into 10 cubes.", "3 tens are left.", "1 + 10 = 11 ones."],
          "Frame: “41 is 3 tens and 11 ones.”", "Swap a real rod for 10 cubes.", "Writing 3 tens and 1 one. Response: “Where did the 10 cubes go?”", tools=[R(4, 1)]),
        N("In this problem we draw 43 with lines and dots.", "A line stands for 1 ten, so we do not draw its 10 cubes. 4 lines, 3 dots.",
          ["Draw 4 lines.", "Draw 3 dots.", "Say: “4 tens and 3 ones.”"], "Frame: “The line is a ten; the dot is a one.”", "Build 43 first, then draw it.",
          "Drawing 43 dots or 3 lines and 4 dots. Response: “How many tens in 43?”", tools=[PVC("43")]),
        N("In this problem we check Tiny.", "4 lines are 4 tens, 40. 3 dots: 43. Tiny swapped the tens and ones.", ["Count the lines: 4 tens.", "Count the dots: 3 ones.", "Circle False.", "Write 43."],
          "Frame: “Tiny is wrong because there are 4 tens.”", "Build both 34 and 43 with rods.", "Circling True. Response: “The tens digit comes first.”", tools=[PVC("43")]),
    ],
    "youdo": [
        N("In this problem we read base 10.", "5 rods are 50; 6 cubes: 56.", ["Count the rods in 10s.", "Count on the cubes.", "Write 56."], "Frame: “5 tens and 6 ones is 56.”",
          "Real rods and cubes.", "Writing 65. Response: “Tens first.”", tell="“Count the rods in 10s first.”", tools=[PVC("56")]),
        N("In this problem we count a bead string.", "3 color groups: 30. 7 more: 37.", ["Count the tens: 10, 20, 30.", "Count on: 31 to 37.", "Write 3, 7 and 37."],
          "Frame: “3 tens and 7 ones.”", "A real bead string.", "Counting from 1 and losing count. Response: “Count the tens first.”",
          tell="“Each color is 10.”", tools=[R(3, 7)]),
        N("In this problem we read lines and dots.", "6 lines are 6 tens, 60. 4 dots: 64.", ["Count the lines.", "Count the dots.", "Write 64."], "Frame: “6 tens and 4 ones.”",
          "Build it with rods.", "Writing 46. Response: “Lines are tens.”", tell="“Lines are tens. Dots are ones.”", tools=[PVC("64")]),
        N("In this problem we draw 50.", "★★ 50 is 5 tens and 0 ones: 5 lines, no dots.", ["Draw 5 lines.", "No dots.", "Write 5 and 0."], "Frame: “5 tens and 0 ones.”",
          "Build 50 with rods.", "Drawing 5 dots. Response: “How many tens in 50?”", tell="“0 ones means no dots.”", tools=[PVC("50")]),
        N("In this problem we exchange 1 ten.", "★★ 47 = 4 tens and 7 ones = 3 tens and 17 ones.", ["4 tens and 7 ones.", "Break 1 ten: 3 tens.", "7 + 10 = 17 ones."],
          "Frame: “47 is 3 tens and 17 ones.”", "Swap a rod for 10 cubes.", "Writing 7 in the second line. Response: “Add the 10 new ones.”",
          tell="“The number stays 47.”", tools=[R(4, 7)]),
        N("In this problem we choose 8 tens and 5 ones.", "★★ 8 tens is 80; 5 more is 85.", ["8 tens: 80.", "5 ones: 85.", "Circle b)."], "Frame: “8 tens and 5 ones is 85.”",
          "Place value chart: 8 in tens, 5 in ones.", "Circling 58. Response: “Which digit shows the tens?”", tell="“The tens digit comes first.”", tools=[PVC("85")]),
        N("In this problem we count 10 tens. This is a test question.", "★★★ 10 tens make 100, so the 10 rods make 1 group of 100.",
          ["Count the rods in 10s: 10 to 100.", "Write 10 tens.", "Write 10 tens = 100.", "Say: “1 group of 100.”"],
          "Frame: “10 tens make 100.”", "Lay 10 rods on a hundred flat.", "Writing 10 for the total. Response: “Count in 10s: what do you reach?”",
          tell="“Count the rods in 10s.”", reveals="Sees 10 tens as 100. Skip if overloaded.", tools=[HS]),
        N("In this problem we make the smallest 2-digit number.", "★★★ 0 cannot be the tens digit (02 is just 2). The smallest tens digit is 2, then 0 ones: 20.",
          ["Try the smallest digit in the tens: 0? No.", "Next smallest: 2.", "Put 0 in the ones: 20.", "Explain with tens and ones."],
          "Frame: “20 is smallest because ___.”", "Digit cards on a T O chart.", "Writing 02. Response: “Is 02 a 2-digit number?”",
          tell="“The tens digit cannot be 0.”", reveals="Reasons about zero in the tens. Skip if overloaded.", tools=[PVC("20")]),
    ],
    "exit": [
        N("In this problem we draw 52.", "5 lines, 2 dots: 5 tens and 2 ones.", ["Draw 5 lines.", "Draw 2 dots.", "Write 5 and 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Drawing 52 dots. Note it.", reveals="Represents and records a number."),
        N("In this problem we read 6 tens and 7 ones.", "60 and 7 is 67.", ["6 tens: 60.", "7 ones: 67."], "Read the question aloud.", "Read aloud.",
          "Writing 76. Note it.", reveals="Reads tens and ones."),
    ],
})
