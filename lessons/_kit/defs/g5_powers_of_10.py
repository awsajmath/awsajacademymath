"""Grade 5 · Powers of 10 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 4 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub), plus the Grade 5 NBT domain test ("Explain" the powers of 10 pattern; see
handoff/team/tests/gaps_by_lesson.md). × 10, × 100, × 1,000 move every digit 1, 2 or 3 places left; one-tenth,
one-hundredth, one-thousandth the size move them right (48,310 to 4,831); the Gattegno chart (up a row = 10 times the
size); × 1,000 then ÷ 100 is × 10; × 10 twice is × 100, not × 20. Whole numbers only (decimals come later). Simplified
for Grade 5 (SPED / ELL). Test formats practised: 4-option multiple choice, circle all that apply, True / False,
"Explain" with a sentence frame. Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, gat, shift,
                        PVT, lines, Q, bx)

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]
GT = (100, 1000, 10000)

WARM4 = [
    calc("8 × 12 =", "96", "Multiply", "fluency"),
    Wm(wq("Complete.", None, "3 hours = {B} minutes"), "180", "3 hours = ___ minutes", "Time", "last term"),
    Wm(wq("Find 1/3 of 18.", None, "{B}"), "6", "1/3 of 18 = ___", "Fractions", "last term"),
    Wm(wq("How many lines of symmetry does a square have?", None, "{B}"), "4", "A square has ___ lines of symmetry.", "Shapes", "last term"),
]

L = dict(
    id="G5_Powers_of_10", warm_h=30, check_h=46,
    tools=["pvchart", "multchart", "grid"],
    grade="Grade 5",
    title="Powers of 10",
    ican="I can multiply and divide by 10, 100 and 1,000 and explain how the digits move.",
    ccss="5.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 4",
    prereq=[
        calc("34 × 10 =", "340", "Multiply by 10", "check"),
        calc("500 ÷ 10 =", "50", "Divide by 10", "check"),
        Q("How many tens are in 300?", "30", "How many tens are in 300?", None, "{B} tens"),
    ],
    intro=dict(
        vocab=[("10 times the size", "× 10: every digit moves 1 place left"), ("one-tenth the size", "÷ 10: every digit moves 1 place right"),
               ("power of 10", "10, 100, 1,000: × 100 moves 2 places, × 1,000 moves 3 places")],
        svg=shift(256, C6, 2, lab="× 100"),
        rule="× 10, × 100, × 1,000: the digits move 1, 2, 3 places left. ÷ 10, ÷ 100, ÷ 1,000: they move right.",
        stem="___ is ___ times the size of ___, so ___ is one-___ the size of ___.",
    ),
    ido=[
        dict(prompt="Find 256 × 100. Then 256 × 1,000.", svg=shift(256, C6, 2, lab="× 100"), work=frs("256 × 100 = {B}", "256 × 1,000 = {B}"),
             a="25,600; 256,000", notes="× 100: every digit moves 2 places left; 0s hold the tens and ones. × 1,000: 3 places left."),
        dict(prompt="Find one-tenth the size of 48,310.", svg=shift(48310, C6, 1, down=True, lab="÷ 10"), work=fr("48,310 ÷ 10 = {B}"),
             a="4,831", notes="Every digit moves 1 place right. 4,831 is one-tenth the size of 48,310."),
    ],
    wedo=[
        dict(prompt="Find 78,500 ÷ 100. Use the chart: down 2 rows.", svg=gat(GT, hl=[(10000, 7), (1000, 8), (100, 5)], ds=range(4, 10), fs=26),
             work=fr("78,500 ÷ 100 = {B}"), a="785"),
        dict(prompt="Complete.", work=frs("63 × {B} = 6,300", "9,000 ÷ {B} = 9"), a="100; 1,000"),
        dict(prompt="Start with 24. Do × 1,000, then ÷ 100. What is the output?", work=frs("24 × 1,000 = {B}", "{B} ÷ 100 = {B}"),
             a="24,000; 240. Overall it is × 10."),
        dict(prompt="Jack says: “× 10, then × 10 is × 20.” Circle True or False.", work=TF + fr("35 × 10 × 10 = {B}"),
             a="False. 35 × 10 × 10 = 3,500 = 35 × 100."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 47 × 1,000.", svg=shift(47, C6, 3, lab="× 1,000"), work="", a="47,000"),
        dict(stars=1, prompt="Complete.", work=frs("612 × 10 = {B}", "612 × 100 = {B}"), a="6,120; 61,200"),
        dict(stars=1, prompt="Find one-hundredth the size of 39,000.", work=fr("39,000 ÷ 100 = {B}"), calc=False, a="390"),
        dict(stars=2, prompt="Which is 1,000 times the size of 85? Circle.", work=mc(["850", "8,500", "85,000", "1,085"]), a="c) 85,000"),
        dict(stars=2, prompt="Circle all the ways to make 4,700 from 47.", work=choices(["× 100", "× 10 × 10", "× 20", "× 1,000 ÷ 10"]),
             a="× 100, × 10 × 10, × 1,000 ÷ 10"),
        dict(stars=2, prompt="Complete.", work=frs("{B} × 100 = 52,000", "{B} ÷ 10 = 306"), a="520; 3,060"),
        dict(stars=3, prompt="A school bus drives 1,200 km in 10 weeks. It drives the same each week. How far is that in 1 week? In 100 weeks?",
             work=frs("1 week: {B} km", "100 weeks: {B} km"), a="120 km; 12,000 km", multistep=True),
        dict(stars=3, prompt="Look at the pattern. Explain it.", work=big("6 × 10 = 60") + big("6 × 100 = 600") + big("6 × 1,000 = 6,000") +
             fr("Each time the 6 moves {B} more place left.") + lines(1),
             a="1. × 10 again makes it 10 times the size: the digit moves 1 more place, and a 0 holds each empty place."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("5,241 × 100 = {B}", "{B} is one-tenth the size of 52,410."), a="524,100; 5,241"),
        dict(wide=True, prompt="Is 46 × 10 × 10 the same as 46 × 20? Circle. Explain.", work='<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>' + frs("46 × 10 × 10 = {B}", "46 × 20 = {B}"),
             a="No. 4,600 and 920. × 10 twice is × 100."),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 10, 100 and 1,000. The digits move left or right."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, 18 counters for box 3 and a square paper to fold for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 4 · Powers of 10"
L["guide_url"] = "https://drive.google.com/file/d/1zLTkU_UzYWdr0IUzJdKZlcmy5xyFNu2T/view"
L["guide"] = guide(
    one="× or ÷ by a power of 10 moves every digit along the places, one place for each × 10: “___ is 10 / 100 / 1,000 times the size of ___, so ___ is one-tenth / one-hundredth / one-thousandth the size of ___.”",
    dnm="× 10 twice is × 100, not × 20. × 1,000 then ÷ 100 is × 10 overall. Say “the digits move”, never “add a zero”.",
    model="A place value chart with arrows (the same digits move left or right); a Gattegno chart (up a row = 10 times the size).",
    avoid="“Add a zero” or “take off a zero”; decimals (next term); exponents (a later lesson).",
    strands=["multiply (fluency)", "time (last term)", "fractions (last term)", "shapes (last term)"],
    checks=["34 × 10 = 340.", "500 ÷ 10 = 50.", "30 tens in 300."],
    gate="if × 10 and ÷ 10 on the place value chart are not secure, reteach them with counters first.",
    vocab=[("10 times the size", "× 10"), ("one-tenth the size", "÷ 10"), ("power of 10", "10, 100, 1,000")],
    words=["“How many places do the digits move? Which way?”", "“Is the answer bigger or smaller? How do you know?”", "“× 10 and × 10 again: how many places?”"],
    routine="Read it, decide left or right, count the places, move every digit, fill empty places with 0, check the size.",
    route=["256 × 100 and × 1,000 on the chart.", "48,310 ÷ 10: 1 place right.", "Gattegno: 78,500 down 2 rows.",
           "Missing × and ÷.", "× 1,000 then ÷ 100.", "Jack: × 10 twice is not × 20."],
    ido_watch=["<b>Writes 2,560 for × 100:</b> “× 100 is 2 places.”", "<b>Writes 48,31:</b> “Move every digit. Read the places.”"],
    talk="Partner A says a number and × or ÷ 10, 100 or 1,000; partner B moves digit cards on the chart and reads the answer.",
    wedo_watch=["<b>Moves up for ÷:</b> “One-hundredth is smaller: down.”", "<b>Agrees with Jack:</b> “Work out 35 × 10 × 10 and 35 × 20.”"],
    stuck="Use digit cards on a place value chart. Move them, then fill empty places with 0 cards.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts, digit cards and a Gattegno chart on the tables.",
    skip="Protect: × and ÷ by 10, 100, 1,000 on the chart. Leave the bus story and the Explain until the moves are secure.",
    exits=["524,100; 5,241. Shows: × 100 is 2 places left, ÷ 10 is 1 place right.", "No: 4,600 and 920. Shows: × 10 twice is × 100."],
    show="Show 3,600 on the chart. “Make it 100 times the size. Now one-thousandth of that. What is it overall?” (360,000; 360; ÷ 10.)",
    stems="“___ is ___ times the size of ___.” “___ is one-___ the size of ___.” “The digits move ___ places ___.”",
    support="A place value chart, digit cards, 0 cards, a Gattegno chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 10 times the size, one-tenth the size, power of 10.",
                      point="Each place is 10 times the place to its right, so × 10 moves every digit 1 place left; × 100 moves 2 places because 10 × 10 = 100.",
                      ell="Gesture: hand moves left for × and right for ÷. Students copy and say “left” or “right”.",
                      student="“25,600 is 100 times the size of 256.” Choral, partner, on your own.",
                      tier2="Digit cards on a chart: move them, then add 0 cards.",
                      watch="Students who say “add 2 zeros”. Response: “Show the digits moving 2 places.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "Each digit moves 1 place left: 340.", ["Move 3 and 4 left.", "0 in the ones."], "Frame: “34 × 10 = ___.”",
          "Digit cards.", "Writing 3,410. Response: “Move the digits.”", stuck="Gate: reteach × and ÷ 10 with counters first.", tools=[PVT(340, ["H", "T", "O"])]),
        N("In this problem we divide by 10.", "Each digit moves 1 place right: 50.", ["Move 5 right.", "Read 50."], "Frame: “500 ÷ 10 = ___.”", "Digit cards.",
          "Writing 5. Response: “1 place, not 2.”", tools=[PVT(50, ["H", "T", "O"])]),
        N("In this problem we count tens.", "300 = 3 hundreds = 30 tens.", ["Cover the ones.", "Read the tens: 30."], "Frame: “There are ___ tens in 300.”",
          "Base 10.", "Writing 3. Response: “Each hundred is 10 tens.”", tools=[PVT(300, ["H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we multiply by 100 and 1,000.", "100 = 10 × 10, so the digits move 2 places left: 25,600. × 1,000 moves 3: 256,000.",
          ["Write 256 in the chart.", "× 100: move 2 places left.", "0s in the tens and ones: 25,600.", "× 1,000: 3 places: 256,000."],
          "Point to each arrow.", "Digit cards.", "Writing 2,560. Response: “How many places for × 100?”", say="“How many places? Which way?”", tools=[PVT(25600, C6)]),
        N("In this problem we find one-tenth.", "One-tenth the size: every digit moves 1 place right. 48,310 to 4,831.",
          ["Write 48,310.", "Move each digit 1 place right.", "Read 4,831."], "Frame: “___ is one-tenth the size of ___.”", "Digit cards.",
          "Writing 483,10. Response: “Read the new places.”", student="“4,831 is one-tenth the size of 48,310.”", tools=[PVT(4831, C6)]),
    ],
    "wedo": [
        N("In this problem we use the Gattegno chart.", "78,500 = 70,000 + 8,000 + 500. Down 2 rows is one-hundredth: 700 + 80 + 5 = 785.",
          ["Find 70,000, 8,000, 500.", "Move each down 2 rows.", "700, 80, 5: 785."], "Frame: “Down 2 rows is one-___.”", "Point and move counters.",
          "Moving up. Response: “÷ makes it smaller: down.”", tools=[PVT(785, C6)]),
        N("In this problem we find the missing power of 10.", "63 to 6,300: 2 places left: × 100. 9,000 to 9: 3 places right: ÷ 1,000.",
          ["Count the places the digits moved.", "1 place = 10, 2 = 100, 3 = 1,000."], "Frame: “The digits moved ___ places, so ___.”", "Chart.",
          "Writing 10. Response: “Count the places.”", tools=[PVT(6300, C6)]),
        N("In this problem we use 2 steps.", "24 × 1,000 = 24,000 (3 left); ÷ 100 = 240 (2 right). Overall 1 place left: × 10.",
          ["× 1,000: 3 places left.", "÷ 100: 2 places right.", "Overall: 1 place left."], "Frame: “Overall it is ×___.”", "Digit cards.",
          "Stopping after step 1. Response: “What is the next step?”", tools=[PVT(24000, C6)]),
        N("In this problem we check Jack.", "× 10 then × 10: 2 places left = × 100. 35 × 10 × 10 = 3,500; 35 × 20 = 700.",
          ["35 × 10 = 350.", "350 × 10 = 3,500.", "Circle False."], "Frame: “× 10 twice is ×___.”", "Gattegno: up 2 rows.",
          "Circling True. Response: “Is 3,500 the same as 700?”", tools=[PVT(3500, C6)]),
    ],
    "youdo": [
        N("In this problem we multiply by 1,000.", "3 places left: 47,000.", ["Write 47.", "Move 3 places left.", "0s fill the rest."], "Frame: “47 × 1,000 = ___.”",
          "Digit cards.", "Writing 4,700. Response: “× 1,000 is 3 places.”", tell="“Count 3 places.”", tools=[PVT(47000, C6)]),
        N("In this problem we multiply by 10 and 100.", "612 × 10 = 6,120 (1 place); × 100 = 61,200 (2 places).", ["1 place left.", "2 places left."],
          "Frame: “The digits move ___ places.”", "Chart.", "Writing 61,20. Response: “Read the places.”", tell="“× 100: 2 places.”", tools=[PVT(61200, C6)]),
        N("In this problem we find one-hundredth.", "2 places right: 39,000 to 390.", ["Write 39,000.", "Move 2 places right.", "390."], "Frame: “___ is one-hundredth the size of 39,000.”",
          "Digit cards.", "Writing 3,900. Response: “÷ 100 is 2 places.”", tell="“One-hundredth: 2 places right.”", tools=[PVT(390, C6)]),
        N("In this problem we choose 1,000 times the size.", "3 places left: 85,000.", ["3 places left.", "Circle c)."], "Read the choices aloud.", "Digit cards.",
          "Circling 1,085. Response: “Times the size, not more.”", tell="“1,000 times: 3 places.”", tools=[PVT(85000, C6)]),
        N("In this problem we find all the ways.", "47 to 4,700 is 2 places left: × 100. × 10 × 10 is also 2 places. × 1,000 ÷ 10 is 3 left, 1 right. × 20 gives 940.",
          ["Work out each one.", "Is it 4,700?", "Circle all."], "Frame: “This makes ___.”", "Digit cards.", "Circling × 20. Response: “47 × 20 = 940.”",
          tell="“There is more than 1.”", tools=[PVT(4700, C6)]),
        N("In this problem we work backwards.", "? × 100 = 52,000: move 2 places right: 520. ? ÷ 10 = 306: move 1 place left: 3,060.",
          ["Use the inverse.", "Move the digits back.", "Check."], "Frame: “The inverse of × 100 is ___.”", "Digit cards.",
          "Writing 5,200,000. Response: “Use the inverse.”", tell="“Undo it.”", tools=[PVT(52000, C6)]),
        N("In this problem the bus drives each week.", "1,200 ÷ 10 = 120 km in 1 week. 120 × 100 = 12,000 km in 100 weeks.",
          ["1 week: 1,200 ÷ 10.", "100 weeks: 120 × 100.", "Write both."], "Pre-teach “the same each week”. Frame: “In 1 week it drives ___ km.”",
          "A table: weeks and km.", "Writing 1,200 × 100. Response: “Find 1 week first.”", tell="“2 steps: 1 week first.”",
          reveals="Powers of 10 in a 2-step story. Skip if overloaded.", tools=[PVT(12000, C6)]),
        N("In this problem we explain a pattern.", "Each step is × 10 more: the 6 moves 1 more place left and a 0 holds each empty place. 6, 60, 600, 6,000.",
          ["Look at where the 6 is.", "Count the places it moves.", "Write the reason."], "Frame: “Each time the 6 moves ___ more place left.”",
          "Chart: write each answer under the last.", "Saying “add a zero”. Response: “Where does the 6 go?”", tell="“Use the words place and left.”",
          tools=[PVT(6000, C6)]),
    ],
    "exit": [
        N("In this problem we use × 100 and one-tenth.", "5,241 × 100 = 524,100; one-tenth of 52,410 is 5,241.", ["2 places left.", "1 place right."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 52,410. Note it.", reveals="× 100 and ÷ 10 as moves."),
        N("In this problem we compare × 10 × 10 and × 20.", "4,600 and 920: not the same. × 10 twice is × 100.", ["Work out both.", "Circle No."], "Read aloud.",
          "Read aloud.", "Circling Yes. Note it.", reveals="× 10 twice multiplies to × 100."),
    ],
})

# the "Explain the pattern" test item stays on the sheet; the 2-step story may go to Extra Practice
L["youdo"][6], L["youdo"][7] = L["youdo"][7], L["youdo"][6]
