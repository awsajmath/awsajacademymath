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
    Wm(wq("How many minutes from 7:15 to 7:50?", None, "{B} minutes"), "35", "7:15 to 7:50 is ___ minutes",
       "Time", "last term"),
    Wm(wq("Find the perimeter of the square.", square(6), "{B} cm"), "24", "A square with 6 cm sides. Perimeter = ___ cm", "Perimeter", "last term"),
    Wm(wq("How many right angles does a square have?", None, "{B}"), "4", "A square has ___ right angles.", "Angles", "last term"),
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
        Q("How many ones make 1 ten?", "10", "How many ones make 1 ten?", None, "{B} ones"),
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
        dict(prompt="Find 10 times the size of 513. Then 100 times the size.", svg=shift(513, C5, 1, lab="× 10"),
             work=frs("513 × 10 = {B}", "513 × 100 = {B}"), a="5,130; 51,300",
             notes="The same digits move 1 place left: 5,130. 2 places left is 100 times the size: 51,300. The 0 holds the ones place."),
        dict(prompt="Find the number 1 row up. Then 3 rows up.", svg=gat(GT, hl=[(1, 6)], ds=range(4, 9), fs=28), work=frs("1 row up: {B}", "3 rows up: {B}"),
             a="60; 6,000", notes="On the Gattegno chart, 1 row up is 10 times the size: 6 to 60. 3 rows up is 1,000 times: 6,000."),
    ],
    wedo=[
        dict(prompt="Complete.", work=frs("There are {B} tens in 200.", "There are {B} tens in 1,000."), a="20; 100"),
        dict(prompt="Complete.", svg=shift(43, C5, 1, lab="× 10", b_=430), work=fr("430 is {B} times the size of 43."), a="10"),
        dict(prompt="Find one-tenth the size of 430.", svg=gat(GT, hl=[(100, 4), (10, 3)], ds=range(2, 6), fs=28), work=fr("one-tenth of 430 = {B}"), a="43"),
        dict(prompt="Jack says: “× 10, then × 10 is × 20.” Circle True or False.", work=TF + fr("6 × 10 × 10 = {B}"),
             a="False. 6 × 10 × 10 = 600 = 6 × 100. × 10 twice is × 100."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 10 times the size of 274.", svg=shift(274, C5, 1, lab="× 10"), work="", a="2,740"),
        dict(stars=1, prompt="Complete.", work=frs("There are {B} hundreds in 2,000.", "There are {B} hundreds in 5,200."), a="20; 52"),
        dict(stars=1, prompt="Find one-tenth the size of 7,200.", work=fr("one-tenth of 7,200 = {B}"), a="720"),
        dict(stars=2, prompt="Which number is 100 times the size of 35? Circle.", work=mc(["350", "3,500", "35,000", "135"]), a="b) 3,500"),
        dict(stars=2, prompt="Look at the 5 in 3,452. Which number has a 5 worth 10 times as much? Circle.",
             work=mc(["2,561", "4,325", "5,123", "1,205"]), a="a) 2,561 (the 5 is worth 500; in 3,452 it is worth 50)"),
        dict(stars=2, prompt="Circle all the numbers that are 10 times the size of a number in the box: 8, 15, 120.",
             work=choices(["80", "150", "1,200", "18"]), a="80, 150 and 1,200"),
        dict(stars=3, prompt="A box holds 100 pencils. The school buys 30 boxes. How many pencils?", work=fr("{B} pencils"),
             a="3,000 pencils"),
        dict(stars=3, prompt="Explain why 4 × 10 × 10 is not 4 × 20.", work=frs("4 × 10 × 10 = {B}", "4 × 20 = {B}") + lines(1),
             a="400 and 80. × 10 twice moves the digits 2 places: × 100."),
    ],
    exit=[
        dict(wide=True, prompt="How many tens are there in 2,000?", work=fr("{B} tens"), a="200"),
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
    gate="if “10 of these make 1 of those” is not secure, make 27 and 270 with counters first (TA pre-teach).",
    vocab=[("10 times the size", "× 10"), ("one-tenth the size", "÷ 10"), ("power of 10", "10, 100, 1,000 ...")],
    words=["“How many tens are in 100? In 1,000?”", "“Move the digits 1 place left. How many times the size?”", "“Which way do we move for one-tenth?”"],
    routine="Read it, move the digits (or the counter), say “10 times the size” or “one-tenth the size”, check.",
    route=["10 ones = 1 ten, 10 tens = 1 hundred.", "513 to 5,130 to 51,300: the same digits move.", "Gattegno: up 1 row, up 3 rows.",
           "Tens in 200 and 1,000.", "One-tenth of 430.", "× 10 then × 10 is × 100."],
    ido_watch=["<b>Says “add a zero”:</b> “Show the digits moving 1 place left.”", "<b>Moves down for × 10:</b> “10 times the size is bigger: up.”"],
    talk="Partner A points to a number on the Gattegno chart, partner B moves up or down and says “___ is 10 times the size of ___”.",
    wedo_watch=["<b>Says 2 tens in 200:</b> “2 hundreds. Each hundred is 10 tens.”", "<b>Agrees with Jack:</b> “Show 6 × 10 × 10 on the chart.”"],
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
        N("In this problem we check Jack.", "× 10 moves 1 place, × 10 again moves 1 more: 2 places is × 100. 6 × 10 × 10 = 600, not 120.",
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
          "Pre-teach “box holds”. Frame: “There are ___ pencils.”", "Base 10: 1 flat = 100.", "Writing 130. Response: “30 groups of 100.”",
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
