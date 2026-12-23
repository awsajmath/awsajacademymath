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
    Wm(wq("Find 1/3 of 18.", None, "{B}"), "6", "1 third of 18 = ___", "Fractions", "last term"),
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
        dict(prompt="Find 78,500 ÷ 100. Use the chart: down 2 rows.", svg=gat((1, 10, 100, 1000, 10000), hl=[(10000, 7), (1000, 8), (100, 5)], ds=range(4, 10), fs=26),  # picture fixes (G5): tens and ones rows, so "down 2 rows" stays on the chart
             work=fr("78,500 ÷ 100 = {B}"), a="785"),
        dict(prompt="Complete.", work=frs("63 × {B} = 6,300", "9,000 ÷ {B} = 9"), a="100; 1,000"),
        dict(prompt="Start with 24. Do × 1,000, then ÷ 100. Find the output.", work=frs("24 × 1,000 = {B}", "{B} ÷ 100 = {B}"),
             a="24,000; 240. Overall it is × 10."),
        dict(prompt="Rami says: “× 10, then × 10 is × 20.” Circle True or False.", work=TF + fr("35 × 10 × 10 = {B}"),
             a="False. 35 × 10 × 10 = 3,500 = 35 × 100."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 47 × 1,000.", svg=shift(47, C6, 3, lab="× 1,000"), work="", a="47,000"),
        dict(stars=1, prompt="Complete.", work=frs("612 × 10 = {B}", "612 × 100 = {B}"), a="6,120; 61,200"),
        dict(stars=1, prompt="Find one-hundredth the size of 39,000.", work=fr("39,000 ÷ 100 = {B}"), calc=False, a="390"),
        dict(stars=2, prompt="Circle the number that is 1,000 times the size of 85.", work=mc(["850", "8,500", "85,000", "1,085"]), a="c) 85,000"),
        dict(stars=2, prompt="Circle all the ways to make 4,700 from 47.", work=choices(["× 100", "× 10 × 10", "× 20", "× 1,000 ÷ 10"]),
             a="× 100, × 10 × 10, × 1,000 ÷ 10"),
        dict(stars=2, prompt="Complete.", work=frs("{B} × 100 = 52,000", "{B} ÷ 10 = 306"), a="520; 3,060"),
        dict(stars=3, prompt="A school bus drives 1,200 km in 10 weeks. It drives the same each week. How far does it drive in 1 week? How far in 100 weeks?",
             work=frs("1 week: {B} km", "100 weeks: {B} km"), a="120 km; 12,000 km", multistep=True),
        dict(stars=3, prompt="Look at the pattern. Explain it.", work=big("6 × 10 = 60") + big("6 × 100 = 600") + big("6 × 1,000 = 6,000") +
             fr("Each time the 6 moves {B} more place left.") + lines(1),
             a="1. × 10 again makes it 10 times the size: the digit moves 1 more place, and a 0 holds each empty place."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("5,241 × 100 = {B}", "{B} is one-tenth the size of 52,410."), a="524,100; 5,241"),
        dict(wide=True, prompt="Is 46 × 10 × 10 the same as 46 × 20? Circle Yes or No.", work='<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>' + frs("46 × 10 × 10 = {B}", "46 × 20 = {B}"),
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
    route=["256 × 100 and × 1,000 on the chart.", "48,310 ÷ 10: 1 place right.", "We Do 1, partly worked: 314 × 100 is done; students find 314 × 1,000.", "Gattegno: 78,500 down 2 rows.",
           "Missing × and ÷.", "× 1,000 then ÷ 100.", "Rami: × 10 twice is not × 20."],
    ido_watch=["<b>Writes 2,560 for × 100:</b> “× 100 is 2 places.”", "<b>Writes 48,31:</b> “Move every digit. Read the places.”"],
    talk="Partner A says a number and × or ÷ 10, 100 or 1,000; partner B moves digit cards on the chart and reads the answer.",
    wedo_watch=["<b>Moves up for ÷:</b> “One-hundredth is smaller: down.”", "<b>Agrees with Rami:</b> “Work out 35 × 10 × 10 and 35 × 20.”"],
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
        N("In this problem we check Rami.", "× 10 then × 10: 2 places left = × 100. 35 × 10 × 10 = 3,500; 35 × 20 = 700.",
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


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def P10(x, op, ans, say=None):
    """x op ans: counters on a place value chart, each counter swapped for one worth 10 times as much (or a tenth)."""
    k = {"10": 1, "100": 2, "1,000": 3}[op[2:]]
    left = op[0] == "×"
    return _S([f"Show {x} on a place value chart with counters (or digit cards).",
               f"{op}: swap each counter for one worth {'10 times as much' if left else 'one-tenth as much'}, {k} time{'s' if k > 1 else ''}: it moves {k} column{'s' if k > 1 else ''} {'left' if left else 'right'}.",
               f"Fill empty places up to the ones with 0 cards. Read {ans}."],
              [f"Draw the chart. Write {x}. Draw an arrow from each digit {k} place{'s' if k > 1 else ''} {'left' if left else 'right'}.", f"Write {ans} under it."],
              say or f"“Each digit becomes {'10' if k == 1 else ('100' if k == 2 else '1,000')} times {'the size' if left else 'smaller'}: {x} {op} = {ans}.”",
              [PVT(int(x.replace(",", "")), C6), PVT(int(ans.replace(",", "")), C6)])


_add_support(L, {
    "prereq": [P10("34", "× 10", "340"), P10("500", "÷ 10", "50"),
               _S(["Show 300 with 3 hundred flats.", "Exchange each flat for 10 ten rods.", "Count the rods: 30."], ["Draw 3 squares of 100, each cut into 10 strips: 30 strips."],
                  "“Each hundred is 10 tens.”", [{"k": "bundles", "tens": 30, "ones": 0}, PVT(300, ["H", "T", "O"])])],
    "ido": [P10("256", "× 100", "25,600", "“× 100 is × 10 twice: 2 places left. × 1,000 is 3 places: 256,000.”"), P10("48,310", "÷ 10", "4,831")],
    "wedo": [_S(["Put counters on the Gattegno chart: 70,000, 8,000 and 500.", "Move each counter down 2 rows: 700, 80, 5.", "Read 785."],
                ["Place value chart: 78,500 with arrows 2 places right."], "“Down 2 rows is one-hundredth the size.”", [PVT(78500, C6), PVT(785, C6)]),
             _S(["Put 63 and 6,300 on one chart: the digits moved 2 places: × 100.", "Put 9,000 and 9: moved 3 places right: ÷ 1,000."], ["Draw arrows between the two numbers on a chart."],
                "“Count the places the digits moved.”", [PVT(6300, C6), PVT(9000, C6)]),
             _S(["Show 24 with digit cards.", "× 1,000: move 3 places left: 24,000.", "÷ 100: move 2 places right: 240."], ["Draw 3 arrows left, then 2 arrows right: 1 left overall."],
                "“3 left and 2 right is 1 left: × 10.”", [PVT(24000, C6), PVT(240, C6)]),
             _S(["Show 35 with counters. × 10: 1 place left (350). × 10 again: 3,500.", "Make 35 × 20 with counters: 700."], ["Gattegno chart: up 1 row, up 1 more row."],
                "“× 10 twice is × 100, not × 20.”", [PVT(3500, C6), PVT(700, C6)])],
    "youdo": [P10("47", "× 1,000", "47,000"),
              _S(["Show 612 with counters.", "× 10: 1 column left (6,120). × 100: 2 columns (61,200)."], ["Draw 2 charts with arrows."], "“× 100 moves 1 more place than × 10.”",
                 [PVT(6120, C6), PVT(61200, C6)]),
              P10("39,000", "÷ 100", "390"), P10("85", "× 1,000", "85,000"),
              _S(["Show 47 with digit cards.", "Try each card: × 100, × 10 × 10, × 1,000 ÷ 10 all end at 4,700.", "47 × 20 makes 940."], ["Draw arrows for each way: 2 places left overall."],
                 "“Ways that move the digits 2 places left make 4,700.”", [PVT(4700, C6), PVT(940, C6)]),
              _S(["Put 52,000 on a chart. Undo × 100: move 2 places right: 520.", "Put 306 on a chart. Undo ÷ 10: move 1 place left: 3,060."], ["Draw the inverse arrows."],
                 "“Undo × 100 with ÷ 100.”", [PVT(520, C6), PVT(3060, C6)]),
              _S(["Show 6 with a counter in the ones.", "× 10, × 100, × 1,000: the counter moves 1, 2, 3 places left.", "0 cards fill the empty places."],
                 ["Write 6, 60, 600, 6,000 under each other in a chart."], "“Each × 10 moves the 6 one more place left.”", [PVT(6000, C6)]),
              _S(["Share 1,200 counters (12 hundreds) into 10 weeks: 120 each.", "100 weeks: 120 moved 2 places left: 12,000."], ["Table: 10 weeks 1,200 km; 1 week 120 km; 100 weeks 12,000 km."],
                 "“÷ 10 for 1 week, then × 100 for 100 weeks.”", [{"k": "barmodel", "mode": "share", "total": 1200, "groups": 10, "each": "?", "answer": 120}, PVT(12000, C6)])],
    "exit": [P10("5,241", "× 100", "524,100"),
             _S(["Show 46 × 10 × 10 with counters: 4,600.", "Make 46 × 20: 920."], ["Write both answers side by side."], "“× 10 twice is × 100.”", [PVT(4600, C6), PVT(920, C6)])],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 12.", steps=["8 × 10 = 80.", "8 × 2 = 16.", "80 + 16 = 96."],
       point="8 groups of 12 is 8 groups of 10 and 8 groups of 2.", ell="Frame: “8 times 12 is ___.”", tier2="Multiplication chart: column 12, down to row 8.",
       watch="Writing 86 or 98. Response: “8 tens is 80. 8 twos is 16.”", tools=[{"k": "multchart", "col": 12, "hit": [8, 12]}, {"k": "array", "rows": 8, "cols": 12}],
       support=_S(["Make 8 rows of 12 counters.", "Split each row into 10 and 2."], ["Draw an 8 by 12 array split after 10 columns."], "“8 × 12 = 8 × 10 + 8 × 2.”", [{"k": "array", "rows": 8, "cols": 12}])),
    gd(intro="In this box we convert 3 hours to minutes.", steps=["1 hour = 60 minutes.", "3 × 60 = 180.", "Write 180."],
       point="Each hour is 60 minutes, so 3 hours is 3 groups of 60.", ell="Frame: “3 hours is ___ minutes.”", tier2="A clock: turn the minute hand around 3 times.",
       watch="Writing 300. Response: “An hour has 60 minutes, not 100.”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}],
       support=_S(["Turn the minute hand around 3 times.", "Count 60, 120, 180."], ["Bar of 3 parts, 60 each."], "“3 groups of 60 minutes.”",
                  [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "clock", "time": "1:00", "to": "4:00"}])),
    gd(intro="In this box we find 1 third of 18.", steps=["Share 18 into 3 equal groups.", "Each group: 6.", "Write 6."],
       point="1 third means 3 equal parts; take 1.", ell="Frame: “1 third of 18 is ___.”", tier2="18 counters in 3 groups.",
       watch="Writing 54 or 15. Response: “A third is smaller: share into 3.”", tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}],
       support=_S(["Take 18 counters.", "Share into 3 cups: 6 each."], ["Bar of 18 in 3 parts."], "“3 equal parts, take 1.”",
                  [{"k": "equalgroups", "groups": 3, "each": 6}, {"k": "fractionbar", "den": 3, "shaded": 1}])),
    gd(intro="In this box we count the lines of symmetry of a square.", steps=["Fold top to bottom.", "Fold side to side.", "Fold on both diagonals.", "Count: 4."],
       point="A line of symmetry folds a shape into matching halves; a square folds 4 ways.", ell="Frame: “A square has ___ lines of symmetry.”", tier2="A paper square to fold.",
       watch="Writing 2. Response: “Try folding corner to corner.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}],
       support=_S(["Fold a paper square 4 ways.", "Open it: count the folds."], ["Draw a square with its 4 lines."], "“Each fold makes matching halves.”",
                  [{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvslide pvchart arrowcards multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 12, "hit": [8, 12]}, {"k": "array", "rows": 8, "cols": 12}, {"k": "areamodel", "a": 8, "b": 12, "split": "place"}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "clock", "time": "1:00", "to": "4:00"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "min"}, "pairs": [[1, 60], [2, 120], [3, 180]]}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 6}, {"k": "barbuilder", "target": {"mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6, "k": "barmodel"}}],
        [{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
    ],
    "prereq": [
        [{"k": "pvslide", "n": "34", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 340, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "340"}],
        [{"k": "pvslide", "n": "500", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": 50, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "50"}],
        [{"k": "pvchart", "digits": 300, "show": "hidden", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "300"}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [300]}],
    ],
    "ido": [
        [{"k": "pvslide", "n": "256", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": 25600, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "25600"}],
        [{"k": "pvslide", "n": "48,310", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": 4831, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4831"}],
    ],
    "wedo": [
        [{"k": "pvslide", "n": "78,500", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": 785, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "785"}],
        [{"k": "pvchart", "digits": 6300, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "6300"}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6300]}],
        [{"k": "pvslide", "n": "24", "op": "×", "by": 1000, "steps": True}, {"k": "pvchart", "digits": 24000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "24000"}],
        [{"k": "pvslide", "n": "35", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 3500, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "3500"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 47000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "47000"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [47000]}],
        [{"k": "pvslide", "n": "612", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 61200, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "61200"}],
        [{"k": "pvslide", "n": "39,000", "op": "÷", "by": 100, "steps": True}, {"k": "pvchart", "digits": 390, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "390"}],
        [{"k": "pvchart", "digits": 85000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "85000"}, {"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "labels": "ends", "marks": [85000]}],
        [{"k": "pvslide", "n": "100", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 4700, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4700"}],
        [{"k": "pvslide", "n": "52,000", "op": "÷", "by": 10, "steps": True}, {"k": "pvchart", "digits": 52000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "52000"}],
        [{"k": "pvslide", "n": "6", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 6000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "6000"}],
        [{"k": "barbuilder", "story": "A school bus drives 1,200 km in 10 weeks. It drives the same each week. How far does it drive in 1 week? How far in 100 weeks?", "target": {"mode": "share", "total": 1200, "groups": 10, "each": "?", "answer": 120, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 1200, "groups": 10, "each": "?", "answer": 120}, {"k": "pvchart", "digits": 12000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "pvslide", "n": "5,241", "op": "×", "by": 100, "steps": True}, {"k": "pvchart", "digits": 5241, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "5241"}],
        [{"k": "pvslide", "n": "46", "op": "×", "by": 10, "steps": True}, {"k": "pvchart", "digits": 4600, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "4600"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 96, "rows": 12}, {"k": "array", "rows": 8, "cols": 12}),
        ({"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "clock", "time": "1:00", "to": "4:00"}),
        ({"k": "sharemat", "total": 18, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}),
        ({"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 34, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 340, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 500, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 50, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "base10", "a": 300, "op": "show"}, {"k": "bundles", "tens": 30, "ones": 0}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 256, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 25600, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 48310, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 4831, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 78500, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 785, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 6300, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6300]}),
        ({"k": "pvchart", "digits": 24000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 240, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 3500, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 700, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 47, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [47000]}),
        ({"k": "pvchart", "digits": 6120, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 61200, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 39000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 390, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 85, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 80000, "to": 90000, "step": 1000, "labels": "ends", "marks": [85000]}),
        ({"k": "pvchart", "digits": 4700, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 940, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 520, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3060, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 6000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvslide", "n": "6", "op": "×", "by": 10, "steps": True}),
        ({"k": "barmodel", "mode": "share", "total": 1200, "groups": 10, "each": "?", "answer": 120}, {"k": "pvchart", "digits": 12000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 5241, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 524100, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 4600, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 920, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402


def _bt(n, ans):
    k = len(str(ans)) - 1
    lo = ans // 10 ** k * 10 ** k
    pv = {"k": "pvchart", "digits": ans, "show": "hidden", "cols": C6}
    nl = {"k": "numberline", "from": lo, "to": lo + 10 ** k, "step": 10 ** (k - 1), "labels": "ends", "marks": [ans]}
    return [pv, {"k": "arrowcards", "n": str(ans)}, nl], (dict(pv, digits=n), nl)


# decision 7: a partly worked We Do 1 (the I Do 1 type): × 100 is done; students do × 1,000 (a new chart of the same kind for the last step)
_b, _t = _bt(314, 314000)
add_problem(L, "wedo", dict(prompt="Find 314 × 100. Then 314 × 1,000.", svg=shift(314, C6, 3, lab="× 1,000"), work=fr("314 × 100 = 31,400. 314 × 1,000 = {B}"),
                            a="314,000", notes="Partly worked: 314 × 100 = 31,400 is done. Students find 314 × 1,000: every digit moves 3 places left."),
            dict(intro="In this problem we finish the last step.", point="× 100 moved the digits 2 places left: 31,400. × 1,000 moves them 3 places left: 314,000.",
                 steps=["Read the done part: 314 × 100 = 31,400 (2 places left).", "× 1,000: every digit moves 3 places left.", "0s fill the hundreds, tens and ones: students write 314,000."],
                 say="“× 100 is done: 2 places. × 1,000: how many places? Which way?”", student="“314,000 is 1,000 times the size of 314.”",
                 ell="Frame: “The digits move ___ places ___.”", tier2="Digit cards 3, 1, 4 on a chart. Move them 3 places, then add 0 cards.",
                 watch="Writing 31,400 again or 3,140. Response: “× 1,000 is 3 places. Count them on the chart.”",
                 stuck="Reteach the prerequisite: × 10 moves every digit 1 place left. Show 314 × 10 = 3,140 with digit cards, then do it 2 more times.", tools=[PVT(314000, C6)]),
            P10("314", "× 1,000", "314,000", "“× 100 is 2 places left. × 1,000 is 3 places: 314,000.”"), best=_b, tools=_t, at=0)
# decision 7: 3 ★ problems of one type in a row (multiply by 10, 100 or 1,000); a new 58 × 100
_b, _t = _bt(58, 5800)
add_problem(L, "youdo", dict(stars=1, prompt="Complete.", work=fr("58 × 100 = {B}"), a="5,800"),
            dict(intro="In this problem we multiply by 100.", point="★ 2 places left: 5,800.", steps=["Write 58.", "Move 2 places left.", "0s fill the tens and ones."],
                 tell="“× 100: 2 places.”", ell="Frame: “58 × 100 = ___.”", tier2="Digit cards.", watch="Writing 580. Response: “× 100 is 2 places.”",
                 stuck="Reteach the prerequisite: × 10 moves every digit 1 place left. Show 58 × 10 = 580 with digit cards, then × 10 again.", tools=[PVT(5800, C6)]),
            P10("58", "× 100", "5,800"), best=_b, tools=_t, at=2)
set_stars(L["youdo"][3], 2)     # one-hundredth the size follows as ★★
_X = "Reteach the prerequisite: × 10 moves every digit 1 place left. Show 34 × 10 = 340 with digit cards on a chart."
_Y = "Reteach the prerequisite: ÷ 10 moves every digit 1 place right. Show 500 ÷ 10 = 50 with digit cards on a chart."
_T = "Reteach the prerequisite: 10 tens make 100. Swap a hundred flat for 10 ten rods."
_I = "Reteach the prerequisite: the inverse. × 100 is undone by ÷ 100. Move digit cards 2 places left, then 2 places right."
fill_teacher(L, {
    "prereq": [("“Which way do the digits move? How many places?”", None), ("“÷ 10: which way do the digits move?”", _Y), ("“How many tens in 1 hundred?”", _T)],
    "ido": [(None, _X), (None, _Y)],
    "wedo": [(None, None), ("“÷ makes it smaller: up or down? How many rows?”", _Y), ("“How many places did the digits move?”", _X),
             ("“× 1,000: how many places? Then ÷ 100: how many places back?”", _I), ("“Work out 35 × 10 × 10. Then 35 × 20.”", _X)],
    "youdo": [(None, _X), (None, _X), (None, _X), (None, _Y), (None, _X), (None, _X), (None, _I), (None, _X),
              (None, "Reteach the prerequisite: share into equal groups. Share 12 counters into 2 groups, then 1,200 into 10 groups.")],
    "exit": [("“Read it yourself. How many places? Which way?”", _X), ("“Read it yourself. Work out both.”", _X)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "multiply by 10, 100 or 1,000" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
