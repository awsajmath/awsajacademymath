"""Grade 4 · Powers of 10 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 6 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). 10 of these make 1 of those (10 ones = 1 ten, 10 tens = 1 hundred ...); moving 1 place left
makes a digit 10 times the size (513, 5,130, 51,300: the same digits move); how many tens in 200, hundreds in 5,200;
the Gattegno chart (up 1 row = 10 times the size, down 1 row = one-tenth the size); 10 times 10 times is 100 times.
No exponents yet. 4.NBT.A.1 test item: which number has a digit worth 10 times another. Simplified for Grade 4
(SPED / ELL). Test formats practised: 4-option multiple choice, circle all that apply, True / False, "Explain".
Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, gat, shift,
                        PVT, lines, Q, bx, KEYS)
from defs._yb64 import sqgrid  # noqa: F401
from defs._yb48 import square

C5 = ["TTh", "Th", "H", "T", "O"]
GT = (1, 10, 100, 1000)

WARM4 = [
    calc("48 ÷ 6 =", "8", "Divide", "fluency"),
    Wm(wq("Find the minutes from 7:15 to 7:50.", None, "{B} minutes"), "35", "7:15 to 7:50 is ___ minutes",
       "Time", "last term"),
    Wm(wq("Find the perimeter of the square.", square(6), "{B} cm"), "24", "A square with 6 cm sides. Perimeter = ___ cm", "Perimeter", "last term"),
    Wm(wq("Count the right angles in a square.", None, "{B}"), "4", "Count the right angles in a square. ___", "Angles", "last term"),
]

L = dict(
    id="G4_Powers_of_10", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "multchart", "grid"],
    grade="Grade 4",
    title="Powers of 10",
    ican="I can say how a digit changes when it moves 1 place: 10 times the size or one-tenth the size.",
    ccss="4.NBT.A.1, 5.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 6",
    prereq=[
        Q("Complete.", "10", "___ ones make 1 ten.", None, "{B} ones make 1 ten."),
        Q("Complete.", "60", "10 times the size of 6 is ___.", None, "6 × 10 = {B}"),
        Q("Name the places. Write the missing place.", "H", "Th, ___, T, O", None, "Th, {B}, T, O"),
    ],
    intro=dict(
        vocab=[("10 times the size", "× 10: 60 is 10 times the size of 6"), ("one-tenth the size", "÷ 10: 6 is one-tenth the size of 60"),
               ("power of 10", "10, 100, 1,000, 10,000 ...")],
        svg=shift(513, C5, 1, lab="× 10"),
        rule="When a number is 10 times the size, every digit moves 1 place left. One-tenth the size: 1 place right.",
        stem="___ is 10 times the size of ___. ___ is one-tenth the size of ___.",
    ),
    ido=[
        dict(prompt="What is 10 times the size of 513? What is 100 times the size?", svg=shift(513, C5, 1, lab="× 10"),
             work=frs("513 × 10 = {B}", "513 × 100 = {B}"), a="5,130; 51,300",
             notes="The same digits move 1 place left: 5,130. 2 places left is 100 times the size: 51,300. The 0 holds the ones place."),
        dict(prompt="What is the number 1 row up? What is the number 3 rows up?", svg=gat(GT, hl=[(1, 6)], ds=range(4, 9), fs=28), work=frs("1 row up: {B}", "3 rows up: {B}"),
             a="60; 6,000", notes="On the Gattegno chart, 1 row up is 10 times the size: 6 to 60. 3 rows up is 1,000 times: 6,000."),
    ],
    wedo=[
        dict(prompt="Complete.", work=frs("There are {B} tens in 200.", "There are {B} tens in 1,000."), a="20; 100"),
        dict(prompt="Complete.", svg=shift(43, C5, 1, lab="× 10", b_=430), work=fr("430 is {B} times the size of 43."), a="10"),
        dict(prompt="What is one-tenth the size of 430?", svg=gat(GT, hl=[(100, 4), (10, 3)], ds=range(2, 6), fs=28), work=fr("one-tenth of 430 = {B}"), a="43"),
        dict(prompt="Hamad says: “× 10, then × 10 is × 20.” Circle True or False.", work=TF + fr("6 × 10 × 10 = {B}"),
             a="False. 6 × 10 × 10 = 600 = 6 × 100. × 10 twice is × 100."),
    ],
    youdo=[
        dict(stars=1, prompt="What is 10 times the size of 274?", svg=shift(274, C5, 1, lab="× 10"), work="", a="2,740"),
        dict(stars=1, prompt="Complete.", work=frs("There are {B} hundreds in 2,000.", "There are {B} hundreds in 5,200."), a="20; 52"),
        dict(stars=1, prompt="What is one-tenth the size of 7,200?", work=fr("one-tenth of 7,200 = {B}"), a="720"),
        dict(stars=2, prompt="Which number is 100 times the size of 35? Circle.", work=mc(["350", "3,500", "35,000", "135"]), a="b) 3,500"),
        dict(stars=2, prompt="Look at the 5 in 3,452. Which number has a 5 worth 10 times as much? Circle.",
             work=mc(["2,561", "4,325", "5,123", "1,205"]), a="a) 2,561 (the 5 is worth 500; in 3,452 it is worth 50)"),
        dict(stars=2, prompt="Circle all the numbers that are 10 times the size of a number in the box: 8, 15, 120.",
             work=choices(["80", "150", "1,200", "18"]), a="80, 150 and 1,200"),
        dict(stars=3, prompt="A box has 100 pencils. The school buys 30 boxes. How many pencils does the school buy?", work=fr("{B} pencils"),
             a="3,000 pencils"),
        dict(stars=3, prompt="Explain why 4 × 10 × 10 is not 4 × 20.", work=frs("4 × 10 × 10 = {B}", "4 × 20 = {B}") + lines(1),
             a="400 and 80. × 10 twice moves the digits 2 places: × 100."),
    ],
    exit=[
        dict(wide=True, prompt="How many tens are in 2,000?", work=fr("{B} tens"), a="200"),
        dict(wide=True, prompt="What is one-tenth the size of 830?", svg=gat(GT, hl=[(100, 8), (10, 3)]), work=fr("{B}"), a="83"),
    ],
)
L["student_intro"] = "In this lesson we will make numbers 10 times the size and one-tenth the size. The digits move 1 place."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a ruler for box 3 and a right-angle checker for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 6 · Powers of 10"
L["guide_url"] = "https://drive.google.com/file/d/1JbsGv0VUv0dDc6BDiXjk1EKdcIQS-Z-R/view"
L["guide"] = guide(
    one="Moving a digit 1 place left (1 row up on a Gattegno chart) makes it 10 times the size; 1 place right (1 row down) makes it one-tenth the size: “There are ___ tens in ___.”",
    dnm="× 10 then × 10 is × 100, not × 20. Name the direction every time: left on the place value chart, up on the Gattegno chart.",
    model="A place value chart with the same digits moving 1 or 2 places left (arrows); a Gattegno chart (1 to 9, 10 to 90, 100 to 900, 1,000 to 9,000).",
    avoid="“Add a zero” (say “the digits move 1 place left”); exponents (later); written × and ÷ methods.",
    strands=["divide (fluency)", "time (last term)", "perimeter (last term)", "angles (last term)"],
    checks=["10 ones make 1 ten.", "6 × 10 = 60.", "Th, H, T, O."],
    gate="if “10 of these make 1 of those” is not secure, make 27 and 270 with counters first (instructional assistant pre-teach).",
    vocab=[("10 times the size", "× 10"), ("one-tenth the size", "÷ 10"), ("power of 10", "10, 100, 1,000 ...")],
    words=["“How many tens are in 100? In 1,000?”", "“Move the digits 1 place left. How many times the size?”", "“Which way do we move for one-tenth?”"],
    routine="Read it, move the digits (or the counter), say “10 times the size” or “one-tenth the size”, check.",
    route=["10 ones = 1 ten, 10 tens = 1 hundred.", "513 to 5,130 to 51,300: the same digits move.", "Gattegno: up 1 row, up 3 rows.",
           "Tens in 200 and 1,000.", "One-tenth of 430.", "× 10 then × 10 is × 100."],
    ido_watch=["<b>Says “add a zero”:</b> “Show the digits moving 1 place left.”", "<b>Moves down for × 10:</b> “10 times the size is bigger: up.”"],
    talk="Partner A points to a number on the Gattegno chart, partner B moves up or down and says “___ is 10 times the size of ___”.",
    wedo_watch=["<b>Says 2 tens in 200:</b> “2 hundreds. Each hundred is 10 tens.”", "<b>Agrees with Hamad:</b> “Show 6 × 10 × 10 on the chart.”"],
    stuck="Use counters: make 10 of one place and exchange for 1 of the next place.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and a Gattegno chart on the tables.",
    skip="Protect: × 10 and one-tenth on the charts, tens in a number. Leave the pencil story and the Explain until the charts are secure.",
    exits=["200. Shows: tens in a number by place value.", "83. Shows: one-tenth is 1 row down."],
    show="Circle 7 on the Gattegno chart. “Show 10 times the size, then 100 times. Which way did you move? Why?”",
    stems="“There are ___ tens in ___.” “___ is 10 times the size of ___.” “___ is one-tenth the size of ___.”",
    support="A place value chart, counters, a Gattegno chart, base 10 blocks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 10 times the size, one-tenth the size, power of 10.",
                      point="10 of one place make 1 of the next place, so moving 1 place left makes a digit worth 10 times as much.",
                      ell="Gesture: hand moves left and up for “10 times the size”, right and down for “one-tenth”. Students copy.",
                      student="“5,130 is 10 times the size of 513.” Choral, partner, on your own.",
                      tier2="Move real digit cards 1 place left on a chart.",
                      watch="Students who say “ten more”. Response: “10 times the size, not 10 more: 6 becomes 60, not 16.”")

attach(L, {
    "prereq": [
        N("In this problem we exchange.", "10 ones make 1 ten.", ["Count 10 ones.", "Swap for 1 ten."], "Frame: “10 ones make 1 ten.”", "Base 10 blocks.",
          "Writing 1. Response: “How many ones?”", stuck="Gate: make 27 and 270 with counters first.", tools=[PVT(10, ["T", "O"])]),
        N("In this problem we multiply by 10.", "6 × 10 = 60: the 6 moves to the tens.", ["6 ones.", "10 times the size: 6 tens.", "Write 60."],
          "Frame: “6 tens is ___.”", "Multiplication chart.", "Writing 16. Response: “10 times, not 10 more.”", tools=[PVT(60, ["T", "O"])]),
        N("In this problem we name the places.", "From the right: ones, tens, hundreds, thousands.", ["Say the places from the right.", "Write H."],
          "Say the places together.", "A place strip.", "Writing T. Response: “Point and say each place.”", tools=[PVT(1234, ["Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we make 513 10 and 100 times the size.", "Each digit moves 1 place left, so each is worth 10 times as much: 5,130. 2 places is 100 times: 51,300.",
          ["Write 513 in the chart.", "Move each digit 1 place left.", "0 holds the ones: 5,130.", "Move 2 places: 51,300."],
          "Point to the arrows as you say “1 place left”.", "Digit cards on a chart.", "Writing 5,013. Response: “Every digit moves.”",
          say="“The same digits, a new place.”", tools=[PVT(5130, C5)]),
        N("In this problem we use the Gattegno chart.", "Each row up is 10 times the row below: 6, 60, 600, 6,000. 3 rows up is 1,000 times the size.",
          ["Find 6.", "Move up 1 row: 60.", "Move up 3 rows: 6,000."], "Frame: “Up 1 row is ___ times the size.”", "Point and move a counter.",
          "Moving across the row. Response: “Up, not across.”", student="“6,000 is 1,000 times the size of 6.”", tools=[PVT(6000, ["Th", "H", "T", "O"])]),
    ],
    "wedo": [
        N("In this problem we count tens.", "200 = 2 hundreds = 20 tens. 1,000 = 10 hundreds = 100 tens.", ["How many hundreds?", "Each hundred is 10 tens.", "Multiply."],
          "Frame: “There are ___ tens in ___.”", "Base 10: hundreds made of tens.", "Writing 2. Response: “2 hundreds. How many tens?”", tools=[PVT(200, ["H", "T", "O"])]),
        N("In this problem we compare 43 and 430.", "The digits moved 1 place left, so 430 is 10 times the size of 43.", ["Look at the arrows.", "1 place left.", "10 times."],
          "Frame: “___ is 10 times the size of ___.”", "Digit cards.", "Writing 387 (430 − 43). Response: “Times the size, not how many more.”", tools=[PVT(430, C5)]),
        N("In this problem we find one-tenth.", "One-tenth the size moves each digit 1 place right (1 row down): 430 to 43.", ["Find 400 and 30.", "Move down 1 row: 40 and 3.", "43."],
          "Frame: “___ is one-tenth the size of ___.”", "Gattegno chart.", "Moving up. Response: “One-tenth is smaller: down.”", tools=[PVT(43, C5)]),
        N("In this problem we check Hamad.", "× 10 moves 1 place, × 10 again moves 1 more: 2 places is × 100. 6 × 10 × 10 = 600, not 120.",
          ["6 × 10 = 60.", "60 × 10 = 600.", "6 × 20 = 120.", "Circle False."], "Frame: “× 10 twice is ×___.”", "Gattegno: up 2 rows.",
          "Circling True. Response: “Is 600 the same as 120?”", tools=[PVT(600, ["H", "T", "O"])]),
    ],
    "youdo": [
        N("In this problem we make 274 10 times the size.", "Each digit moves 1 place left: 2,740.", ["Write 274.", "Move each digit 1 place left.", "0 in the ones."],
          "Frame: “___ is 10 times the size of 274.”", "Digit cards.", "Writing 2,704. Response: “Follow each arrow.”", tell="“Every digit moves 1 place.”",
          tools=[PVT(2740, C5)]),
        N("In this problem we count hundreds.", "2,000 = 20 hundreds. 5,200 = 52 hundreds (5 thousands = 50 hundreds, + 2).", ["Cover the tens and ones.", "Read the hundreds.", "Write it."],
          "Frame: “There are ___ hundreds in ___.”", "Base 10.", "Writing 2 and 2. Response: “Each thousand is 10 hundreds.”", tell="“Cover the tens and ones.”",
          tools=[PVT(5200, ["Th", "H", "T", "O"])]),
        N("In this problem we find one-tenth.", "Each digit moves 1 place right: 7,200 to 720.", ["7 thousands to 7 hundreds.", "2 hundreds to 2 tens.", "720."],
          "Frame: “___ is one-tenth the size of 7,200.”", "Gattegno chart: down 1 row.", "Writing 72. Response: “1 place, not 2.”", tell="“One-tenth: 1 place right.”",
          tools=[PVT(720, ["Th", "H", "T", "O"])]),
        N("In this problem we choose 100 times the size.", "100 times is 2 places left: 35 to 3,500.", ["2 places left.", "3,500.", "Circle b)."], "Read the choices aloud.",
          "Digit cards.", "Circling 350. Response: “That is 10 times. Move 1 more place.”", tell="“100 times: 2 places.”", tools=[PVT(3500, C5)]),
        N("In this problem we compare digit values.", "In 3,452 the 5 is worth 50. 10 times that is 500: the 5 must be in the hundreds. 2,561.",
          ["Value of the 5 in 3,452: 50.", "10 times: 500.", "Find a 5 in the hundreds: 2,561."], "Read the choices aloud. Frame: “The 5 is worth ___.”",
          "Write each number in a chart.", "Circling 5,123. Response: “That 5 is worth 5,000: 100 times.”", tell="“Find the value of the 5 first.”",
          tools=[PVT(3452, ["Th", "H", "T", "O"])]),
        N("In this problem we find 10 times the size.", "8 × 10 = 80, 15 × 10 = 150, 120 × 10 = 1,200. 18 is 10 more, not 10 times.",
          ["Multiply each box number by 10.", "Find it in the list.", "Circle all."], "Frame: “___ is 10 times the size of ___.”", "Multiplication chart.",
          "Circling 18. Response: “Is that 10 times or 10 more?”", tell="“There is more than 1.”"),
        N("In this problem we find 30 boxes of 100.", "30 × 100: 3 tens moved 2 places left: 3,000 pencils.", ["30 boxes of 100.", "30 × 100.", "Digits move 2 places: 3,000."],
          "Pre-teach “box”. Frame: “There are ___ pencils.”", "Base 10: 1 flat = 100.", "Writing 130. Response: “30 groups of 100.”",
          tell="“100 times: 2 places left.”", tools=[PVT(3000, C5)]),
        N("In this problem we explain.", "4 × 10 × 10 = 400: 2 places left is × 100. 4 × 20 = 80. Two × 10s multiply, they do not add.",
          ["Work out both.", "Compare.", "Write the reason."], "Frame: “× 10 twice is ×___, so ___.”", "Gattegno: up 2 rows.",
          "Saying they are the same. Response: “Work them out. Compare.”", tell="“Work out both first.”", tools=[PVT(400, ["H", "T", "O"])]),
    ],
    "exit": [
        N("In this problem we count tens.", "2,000 = 20 hundreds = 200 tens.", ["Cover the ones.", "Read the tens."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 2 or 20. Note it.", reveals="Tens in a number by place value."),
        N("In this problem we find one-tenth.", "1 row down: 800 to 80, 30 to 3: 83.", ["Move each part down 1 row.", "Add: 83."], "Read aloud.", "Read aloud.",
          "Writing 8,300. Note it.", reveals="One-tenth is 1 row down."),
    ],
})

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from lessons import _gd as _gd0  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            kw["support"] = s
            if pt is not None:
                kw["tools"] = pt
            p["guide"] = gd(**kw)

C4 = ["Th", "H", "T", "O"]
H3 = ["H", "T", "O"]
_sup(L, {
    "prereq": [
        S(["Line up 10 unit cubes next to 1 rod.", "They are the same length: 10 ones = 1 ten."], ["Draw 10 dots in a ten frame. Ring it: 1 ten."], "“10 of these make 1 of those.”",
          [PVT(10, ["T", "O"]), {"k": "tenframe", "count": 10}]),
        S(["Make 6 rods of 10 cubes.", "Count in tens: 10, 20 ... 60."], ["Chart: 6 in the ones; arrow to 6 in the tens."], "“6 tens are 60: 10 times the size of 6.”",
          [{"k": "array", "rows": 6, "cols": 10, "showTotal": True}, PVT(60, ["T", "O"])]),
        S(["Lay place cards O, T, H, Th from right to left.", "Say each name."], ["Write the place headings over 1,234."], "“Each place is 10 times the place on its right.”", [PVT(1234, C4)]),
    ],
    "ido": [
        S(["Put digit cards 5, 1, 3 on a chart.", "Slide every card 1 place left. Put a 0 card in the ones.", "Slide again: 51,300."],
          ["Draw arrows from each digit 1 place left."], "“The digits move; the 0 holds the ones.”", [PVT(513, C5), PVT(5130, C5), PVT(51300, C5)]),
        S(["Put a counter on 6 on the Gattegno chart.", "Move it up 1 row: 60. Up 2 more rows: 6,000."], ["Draw 6 → 60 → 600 → 6,000 with × 10 on each arrow."],
          "“Each row up is 10 times the size.”", [PVT(6, C4), PVT(6000, C4)]),
    ],
    "wedo": [
        S(["Build 200 with 2 flats.", "Swap each flat for 10 rods: 20 rods."], ["Count in tens on a number line to 200: 20 jumps."], "“Each hundred is 10 tens.”",
          [PVT(200, H3), {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 100, 200]}], ptools=[PVT(200, H3), PVT(1000, C4)]),
        S(["Put digit cards 4, 3 on a chart.", "Slide them 1 place left. Put 0 in the ones: 430."], ["Draw the arrows: 1 place left."], "“1 place left is 10 times the size.”",
          [PVT(43, C5), PVT(430, C5)], ptools=[PVT(43, C5), PVT(430, C5)]),
        S(["Put counters on 400 and 30 on the Gattegno chart.", "Move each down 1 row: 40 and 3."], ["Digit cards 4, 3, 0: slide 1 place right: 43."],
          "“One-tenth: 1 place right, 1 row down.”", [PVT(430, C5), PVT(43, C5)]),
        S(["Make 6 with 6 cubes. × 10: 6 rods. × 10 again: 6 flats = 600."], ["Draw 6 → 60 → 600. Compare 6 × 20 = 120."], "“× 10 twice is × 100.”",
          [PVT(6, H3), PVT(600, H3), {"k": "compare", "a": 600, "b": 120}]),
    ],
    "youdo": [
        S(["Put digit cards 2, 7, 4 on a chart.", "Slide each 1 place left. 0 in the ones."], ["Draw the arrows."], "“2,740 is 10 times the size of 274.”", [PVT(274, C5), PVT(2740, C5)]),
        S(["Build 2,000 with 2 big cubes. Swap each for 10 flats: 20.", "5,200: 5 big cubes = 50 flats, + 2 flats = 52."], ["Cover the tens and ones in 5,200. Read 52."],
          "“Each thousand is 10 hundreds.”", [PVT(2000, C4), PVT(5200, C4)], ptools=[PVT(2000, C4), PVT(5200, C4)]),
        S(["Put digit cards 7, 2, 0, 0 on a chart.", "Slide each 1 place right: 720."], ["Gattegno: 7,000 → 700, 200 → 20."], "“One-tenth: 1 place right.”",
          [PVT(7200, C4), PVT(720, C4)], ptools=[PVT(7200, C4), PVT(720, C4)]),
        S(["Put digit cards 3, 5 on a chart.", "Slide them 2 places left: 3,500."], ["Draw 2 arrows: × 10, × 10."], "“100 times: 2 places left.”", [PVT(35, C5), PVT(3500, C5)]),
        S(["Write 3,452 and 2,561 on charts.", "Put a counter on each 5. Read its value: 50 and 500."], ["Write the value under each 5."], "“500 is 10 times 50.”",
          [PVT(3452, C4), PVT(2561, C4)], ptools=[PVT(3452, C4), PVT(2561, C4)]),
        S(["Put digit cards 8, then 15, then 120 on a chart.", "Slide each 1 place left."], ["Write 8 → 80, 15 → 150, 120 → 1,200."], "“18 is 10 more, not 10 times.”",
          [PVT(8, C4), PVT(15, C4), PVT(120, C4)], ptools=[PVT(80, C4), PVT(150, C4), PVT(1200, C4)]),
        S(["Use flats: 1 flat = 100 pencils.", "Make 30 flats: 10 flats = 1,000. 30 flats = 3,000."], ["Digit cards 3, 0: slide 2 places left: 3,000."],
          "“30 groups of 100 is 3,000.”", [PVT(30, C5), PVT(3000, C5), {"k": "barmodel", "mode": "equal", "groups": 30, "each": 100, "total": "?", "answer": 3000, "unit": "pencils"}]),
        S(["Make 4 cubes. × 10: 4 rods (40). × 10 again: 4 flats (400).", "Make 4 × 20: 80. Compare."], ["Draw 4 → 40 → 400 and 4 → 80."],
          "“Two × 10s move 2 places: × 100.”", [PVT(400, H3), {"k": "compare", "a": 400, "b": 80}]),
    ],
    "exit": [
        S(["Build 2,000 with 2 big cubes. Each is 100 rods."], ["Cover the ones digit: read 200 tens."], "“2,000 is 200 tens.”", [PVT(2000, C4)], ptools=[PVT(2000, C4)]),
        S(["Put counters on 800 and 30 on the Gattegno chart. Move down 1 row."], ["Slide 8, 3, 0 one place right: 83."], "“One-tenth: 1 row down.”",
          [PVT(830, C4), PVT(83, C4)], ptools=[PVT(830, C4), PVT(83, C4)]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we divide 48 by 6.", steps=["Think: 6 times what is 48?", "6 × 8 = 48.", "Write 8."],
         point="Division undoes multiplication: 48 in 6 equal groups is 8 in each.", ell="Frame: “48 ÷ 6 = ___ because 6 × ___ = 48.”",
         tier2="Find 48 in the 6 column of a multiplication chart.", watch="Writing 7 or 9. Response: “Check: 6 × your answer.”",
         tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
         support=dict(concrete=["Share 48 counters into 6 cups.", "Count 1 cup: 8."], visual=["Draw 6 groups. Count in 8s to 48."],
                      say="“6 equal groups of 8 make 48.”", tools=[{"k": "equalgroups", "groups": 6, "each": 8, "total": 48}])),
    _gd0(intro="In this box we find the time from 7:15 to 7:50.", steps=["Count on in 5s from 7:15.", "7:15 to 7:45 is 30 minutes. 7:45 to 7:50 is 5.", "Write 35."],
         point="Elapsed time is how far the long hand moves: count on from the start to the end.", ell="Frame: “From 7:15 to 7:50 is ___ minutes.”",
         tier2="Move the long hand on a toy clock and count in 5s.", watch="Writing 65 or 50 − 15 = 35 without checking. Response: “Count on round the clock.”",
         tools=[{"k": "clock", "time": "7:15", "to": "7:50"}],
         support=dict(concrete=["Set a toy clock to 7:15.", "Move the long hand to 7:50, counting in 5s."], visual=["Time line 7:15 to 7:50: jump 30, then 5."],
                      say="“30 minutes and 5 minutes make 35 minutes.”", tools=[{"k": "clock", "time": "7:15", "to": "7:50"}])),
    _gd0(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "4 × 6 = 24.", "Write 24 cm."],
         point="Perimeter is all the way around; 4 equal sides of 6 cm is 4 × 6.", ell="Frame: “The perimeter is ___ cm.”",
         tier2="Trace each side and say 6.", watch="Writing 36 (area). Response: “Around the outside, not inside.”",
         tools=[{"k": "grid", "cols": 6, "rows": 6}],
         support=dict(concrete=["Make a 6 cm square on cm grid paper.", "Count the cm all round: 24."], visual=["Bar: 4 equal parts of 6."],
                      say="“4 sides of 6 cm make 24 cm.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24, "unit": "cm"}])),
    _gd0(intro="In this box we count right angles in a square.", steps=["Check each corner with a paper corner.", "All 4 corners are square.", "Write 4."],
         point="A square has 4 square corners, so it has 4 right angles.", ell="Frame: “A square has ___ right angles.”",
         tier2="Use a folded paper corner as a right-angle checker.", watch="Writing 2. Response: “Check every corner.”",
         tools=[{"k": "shapes2d", "shape": "square", "show": ["angles"]}],
         support=dict(concrete=["Hold a paper corner in each corner of a square tile.", "Count the corners that match."], visual=["Draw a square. Mark each right angle."],
                      say="“4 corners, 4 right angles.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["angles"]}, {"k": "angle", "deg": 90}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}],
        [{"k": "clock", "time": "7:15", "to": "7:50"}, {"k": "timeline", "start": "7:15", "end": "7:50", "ticks": 5}],
        [{"k": "grid", "cols": 6, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 6}],
        [{"k": "shapes2d", "shape": "square", "show": ["angles"]}, {"k": "geoboard", "size": 5}, {"k": "angle", "deg": 90}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 10, "show": "hidden", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "ends", "marks": [10]}, {"k": "arrowcards", "n": 10, "split": True}],
        [{"k": "pvslide", "n": 6, "op": "×", "by": 10}, {"k": "pvchart", "digits": 60, "show": "hidden", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [60]}],
        [{"k": "pvchart", "digits": 1234, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1234]}, {"k": "arrowcards", "n": 1234, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 5130, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5130]}, {"k": "arrowcards", "n": 5130, "split": True}],
        [{"k": "pvchart", "digits": 6000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6000]}, {"k": "arrowcards", "n": 6000, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 200, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 100, 200]}, {"k": "arrowcards", "n": 200, "split": True}],
        [{"k": "pvchart", "digits": 43, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [43]}, {"k": "arrowcards", "n": 43, "split": True}],
        [{"k": "pvchart", "digits": 43, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [43]}, {"k": "arrowcards", "n": 43, "split": True}],
        [{"k": "pvchart", "digits": 600, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}, {"k": "arrowcards", "n": 600, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 2740, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2740]}, {"k": "arrowcards", "n": 2740, "split": True}],
        [{"k": "pvchart", "digits": 2000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2000]}, {"k": "arrowcards", "n": 2000, "split": True}],
        [{"k": "pvchart", "digits": 7200, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7200]}, {"k": "arrowcards", "n": 7200, "split": True}],
        [{"k": "pvchart", "digits": 3500, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500]}, {"k": "arrowcards", "n": 3500, "split": True}],
        [{"k": "pvchart", "digits": 3452, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3452]}, {"k": "arrowcards", "n": 3452, "split": True}],
        [{"k": "pvchart", "digits": 80, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": "ends", "marks": [80]}, {"k": "arrowcards", "n": 80, "split": True}],
        [{"k": "pvchart", "digits": 3000, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3000]}, {"k": "arrowcards", "n": 3000, "split": True}],
        [{"k": "pvslide", "n": 4, "op": "×", "by": 10}, {"k": "pvchart", "digits": 400, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [400]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 2000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2000]}, {"k": "arrowcards", "n": 2000, "split": True}],
        [{"k": "pvchart", "digits": 830, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [830]}, {"k": "arrowcards", "n": 830, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 48, "groups": 6, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}], {"k": "equalgroups", "groups": 6, "each": 8, "total": 48}),
        ({"k": "clock", "time": "7:15", "to": "7:50"}, [{"k": "timeline", "start": "7:15", "end": "7:50", "ticks": 5}, {"k": "clock", "time": "7:15", "to": "7:50"}]),
        ({"k": "grid", "cols": 6, "rows": 6}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24, "unit": "cm"}),
        ({"k": "shapes2d", "shape": "square", "show": ["angles"]}, {"k": "angle", "deg": 90}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 10, "show": "hidden", "cols": ["T", "O"]}, {"k": "tenframe", "count": 10}),
        ({"k": "pvchart", "digits": 60, "show": "hidden", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 60, "show": "hidden", "cols": ["T", "O"]}),
        ({"k": "pvchart", "digits": 1234, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1234]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 513, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 5130, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 6, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 6000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 200, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": [0, 100, 200]}),
        ({"k": "pvchart", "digits": 43, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 430, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 430, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 43, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 6, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 600, "show": "hidden", "cols": ["H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 274, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 2740, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 2000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 5200, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 7200, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 720, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 35, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3500, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 3452, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 2561, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 8, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 15, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 30, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3000, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 400, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "compare", "a": 400, "b": 80}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 2000, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2000]}),
        ({"k": "pvchart", "digits": 830, "show": "hidden", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 83, "show": "hidden", "cols": ["Th", "H", "T", "O"]}),
    ],
})
# ---- end best tools ----

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402,F401
_PB = lambda n, m: [{"k": "pvchart", "cols": C5, "digits": str(n)}, {"k": "pvchart", "cols": C5, "digits": str(m)}, {"k": "arrowcards", "n": n, "split": True}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): 361 × 10 = 3,610 is done in the chart; students write 100 times the size
add_problem(L, "wedo", dict(prompt="What is 100 times the size of 361?", svg=shift(361, C5, 1, lab="× 10", b_=3610),
                            work=fr("361 × 10 = 3,610. 361 × 100 = {B}"), a="36,100 (361 × 10 = 3,610 is done)",
                            notes="Partly worked: 10 times the size (3,610) is done. Students write 100 times the size: the digits move 1 more place left."),
            dict(intro="In this problem we finish the last step.", point="10 times the size is done: each digit moved 1 place left, 3,610. 100 times the size is 2 places left: 36,100.",
                 steps=["Read the chart: 361 moved 1 place left, 3,610.", "Move the digits 1 more place left.", "0 holds the tens and the ones.", "Students write 36,100."],
                 say="“10 times is done. 100 times: move the digits 1 more place left.”", student="“36,100 is 100 times the size of 361.”",
                 ell="Frame: “___ is 100 times the size of ___.”", tier2="Digit cards 3, 6, 1 on a chart: slide them 1 place left, then 1 more.",
                 watch="Writing 3,6100 or 361,00. Response: “Move every digit 2 places. Put 0 in the empty places.”",
                 stuck="Reteach the prerequisite: 10 times the size. Slide digit cards 3, 6, 1 one place left on a chart and put 0 in the ones.", tools=[PVT(3610, C5), PVT(36100, C5)]),
            dict(concrete=["Put digit cards 3, 6, 1 on a chart.", "Slide every card 1 place left: 3,610. Slide again: 36,100."], visual=["Draw the arrows: 1 place, then 1 more place."],
                 say="“100 times: 2 places left.”", tools=[PVT(361, C5), PVT(3610, C5), PVT(36100, C5)]),
            best=_PB(3610, 36100), tools=(PVT(361, C5), PVT(36100, C5)), at=0)
# decision 7: 3 ★ problems of one type in a row (10 times the size on the digit chart, the I Do 1 type): 274, then 2 new
for _i, (_n, _m) in enumerate([(58, 580), (1306, 13060)], 1):
    _tn, _tm = f"{_n:,}", f"{_m:,}"
    add_problem(L, "youdo", dict(stars=1, prompt=f"What is 10 times the size of {_tn}?", svg=shift(_n, C5, 1, lab="× 10"), work="", a=_tm),
                dict(intro=f"In this problem we make {_tn} 10 times the size.", point=f"★ Each digit moves 1 place left: {_tm}.",
                     steps=[f"Write {_tn}.", "Move each digit 1 place left.", "0 in the ones."], tell="“Every digit moves 1 place.”",
                     ell=f"Frame: “___ is 10 times the size of {_tn}.”", tier2="Digit cards on a chart.", watch=f"Writing {_tn}0 in the wrong places. Response: “Follow each arrow.”",
                     stuck="Reteach the prerequisite: 10 ones make 1 ten. Swap 10 cubes for 1 rod.", tools=[PVT(_m, C5)]),
                dict(concrete=[f"Put digit cards for {_tn} on a chart.", "Slide each 1 place left. 0 in the ones."], visual=["Draw the arrows."],
                     say=f"“{_tm} is 10 times the size of {_tn}.”", tools=[PVT(_n, C5), PVT(_m, C5)]),
                best=_PB(_n, _m), tools=(PVT(_n, C5), PVT(_m, C5)), at=_i)
_X = "Reteach the prerequisite: 10 of these make 1 of those. Swap 10 cubes for 1 rod and 10 rods for 1 flat."
_M = "Reteach the prerequisite: 10 times the size. Slide digit cards 1 place left on a chart and put 0 in the ones."
_D = "Reteach the prerequisite: one-tenth the size. Slide digit cards 1 place right on a chart."
fill_teacher(L, {
    "prereq": [("“How many ones make 1 ten?”", None), ("“6 tens. Count in 10s.”", "Reteach the prerequisite: count in 10s. Show 6 rods and count 10, 20 ... 60."),
               ("“Say the places from the right: ones, tens ...”", "Reteach the prerequisite: the place names. Point to each column head and say it.")],
    "ido": [(None, _M), (None, "Reteach the prerequisite: count in 10s, 100s and 1,000s. Point up the Gattegno chart: 6, 60, 600, 6,000.")],
    "wedo": [(None, None), ("“How many hundreds? Each hundred is 10 tens.”", _X), ("“1 place left. How many times the size?”", _M),
             ("“One-tenth: 1 place right, 1 row down.”", _D), ("“Work out 6 × 10. Then × 10 again.”", _M)],
    "youdo": [(None, _M), (None, None), (None, None), (None, _X), (None, _D), (None, _M), (None, _M), (None, _M), (None, _M), (None, _M)],
    "exit": [("“Read it yourself. Each hundred is 10 tens.”", _X), ("“Read it yourself. One-tenth: 1 row down.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "10 times the size" problems
