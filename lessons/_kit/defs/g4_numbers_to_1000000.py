"""Grade 4 · Numbers to 1,000,000 (G4 W01).
Sources: WRM Year 5 Autumn Block 1 (Place value) Step 4 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The new hundred thousands place (HTh); the thousands repeat the hundreds, tens, ones pattern
(the grouped Thousands | Ones chart); read 6-digit numbers in groups of three at the comma; add counters and see which
digit changes (406,320 + 30,000); Khadija forgets the 0 placeholder (403,210 is not 43,210); the value of a digit. Words
come in the next step. Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option multiple choice, circle
all that apply, True / False, compare with &lt; &gt;, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl,
                        PVT, lines, Q, bx)
from defs._yb64 import sqgrid

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("56 ÷ 7 =", "8", "Divide", "fluency"),
    Wm(wq("Complete.", None, "1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last term"),
    Wm(wq("Count the squares. Find the area.", sqgrid(3, 4, cell=40), "{B} squares"), "12",
       "A 4 by 3 rectangle. Area = ___ squares", "Area", "last term"),
    Wm(wq("How many sides does a hexagon have?", None, "{B} sides"), "6", "A hexagon has ___ sides.", "Shapes", "last term"),
]

L = dict(
    id="G4_Numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "partwhole", "grid"],
    grade="Grade 4",
    title="Numbers to 1,000,000",
    ican="I can read and show numbers to 1,000,000 and say the value of each digit.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 5 · Autumn Block 1 · Step 4",
    prereq=[
        Q("What number is shown?", "42,305", "What number is shown? ___", pvc(42305, ["TTh", "Th", "H", "T", "O"]), bx("42,305")),
        Q("What comes after ten thousands? Circle.", "hundred thousands", "What place comes after ten thousands?", None, None),
        calc("60,000 + 20 =", "60,020", "Place value", "check"),
    ],
    intro=dict(
        vocab=[("hundred thousands", "10 ten thousands: the place left of the ten thousands"), ("million", "1,000 thousands: 1,000,000"),
               ("placeholder", "a 0 that holds an empty place: 403,210")],
        svg=pvc(406320, C6, group=True, vals=True),
        rule="The thousands repeat hundreds, tens, ones. Read the part before the comma, say “thousand”, then read the rest.",
        stem="The value of the ___ in ___ is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pvc(406320, C6, group=True), work=fr(bx("406,320")), a="406,320",
             notes="Thousands part: 4 hundreds, 0 tens, 6 ones: 406 thousand. Ones part: 320. The tens of thousands are empty: write 0."),
        dict(prompt="Add 3 counters to the ten thousands. What is the number now?", svg=pvc(406320, C6, group=True, ring=1),
             work=fr(bx("436,320")), a="436,320", notes="3 counters in the ten thousands = + 30,000. Only that digit changes: 0 becomes 3."),
    ],
    wedo=[
        dict(prompt="Khadija says: “The number is 43,210.” Circle True or False.", svg=pvc(403210, C6), work=TF + fr(bx("403,210")),
             a="False: 403,210. The ten thousands place is empty, so write 0."),
        dict(prompt="What is the value of the 7 in each number?", work=frs(f"472,692: {bx(7)}", f"47,964: {bx(7)}", f"23,671: {bx(7)}"),
             a="70,000; 7,000; 70"),
        dict(prompt="Find the number with an 8 in the thousands place. Circle.", work=choices(["834,492", "6,207", "328,704", "180,000"]),
             a="328,704"),
        dict(prompt="Complete.", svg=pwl("124,306", ["100,000", None, "4,000", "300", "6"]), work=fr("124,306 = 100,000 + {B} + 4,000 + 300 + 6"),
             a="20,000"),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pvc(215403, C6, group=True), work=fr(bx("215,403")), a="215,403"),
        dict(stars=1, prompt="What is the value of the 4 in 124,306?", work=mc(["4", "400", "4,000", "40,000"]), a="c) 4,000"),
        dict(stars=1, prompt="Write 690,018 in the chart.", svg=pvc(None, C6, mode="write"), work="", a="6 9 0 0 1 8"),
        dict(stars=2, prompt="Circle all the numbers with a 5 in the hundred thousands place.", work=choices(["512,064", "152,064", "500,300", "50,300"]),
             a="512,064 and 500,300"),
        dict(stars=2, prompt="Write &lt; or &gt;.", work=fr("99,999 {B} 100,000"), a="&lt;"),
        dict(stars=2, prompt="Add 2 counters to the hundred thousands. What is the number now?", svg=pvc(304521, C6, group=True),
             work=fr(bx("504,521")), a="504,521"),
        dict(stars=3, prompt="True or False? In 578,620 the 8 has a greater value than the 7.", work=TF + frs(f"8 is worth {bx(5)}", f"7 is worth {bx(6)}"),
             a="False. The 8 is worth 8,000. The 7 is worth 70,000."),
        dict(stars=3, prompt="Explain why every 6-digit number is greater than 99,999.", work=fr("The smallest 6-digit number is {B}.") + lines(1),
             a="100,000. It is 1 more than 99,999, so every 6-digit number is greater than 99,999."),
    ],
    exit=[
        dict(wide=True, prompt="What is the value of the 4 in 245,812?", svg=pvc(245812, C6, mode="digits"), work=fr(bx("40,000")), a="40,000"),
        dict(wide=True, prompt="Write the numeral for three hundred thousand, forty-two.", svg=pvc(None, C6, mode="write"), work="",
             a="300,042"),
    ],
)
L["prereq"][1]["q"] += choices(["hundred thousands", "millions"])
L["student_intro"] = "In this lesson we will read and show numbers to 1,000,000. We find the value of each digit."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, let students touch and count squares for box 3 and a shape card for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 1 · Step 4 · Numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1OGs2WRN4wDF6kHFXpPAx-nEJTmt6BWPm/view"
L["guide"] = guide(
    one="The thousands places (Th, TTh, HTh) repeat the ones, tens, hundreds pattern, so a 6-digit number goes up to 1,000,000; we read it in groups of three and name each digit's value: “The value of the ___ in ___ is ___.”",
    dnm="the places go O, T, H, Th, TTh, HTh (not “thousands, millions”). Keep the 0 placeholder: 403,210 is not 43,210.",
    model="A grouped place value chart (Thousands: H T O | Ones: H T O) with counters; commas in groups of three.",
    avoid="Writing numbers in words (next step); “more digits is bigger” without a place value reason.",
    strands=["divide (fluency)", "time (last term)", "area (last term)", "shapes (last term)"],
    checks=["42,305 from a chart.", "Hundred thousands come after ten thousands.", "60,000 + 20 = 60,020."],
    gate="if 5-digit numbers are not secure, reteach Numbers to 100,000 on the TTh chart first.",
    vocab=[("hundred thousands", "10 ten thousands"), ("million", "1,000 thousands"), ("placeholder", "a 0 that holds an empty place")],
    words=["“What number is shown? Read it in groups of three.”", "“Where does the comma go? Why there?”", "“Which place changed when we added counters?”"],
    routine="Build it, read it in groups of three, say a digit's value, write the numeral, explain the 0.",
    route=["Add the hundred thousands place.", "Read 406,320 from the grouped chart.", "+ 3 ten thousand counters: 436,320.",
           "Khadija forgets the 0: 403,210.", "The value of the 7 in 3 numbers.", "Break apart 124,306."],
    ido_watch=["<b>Reads 46,320:</b> “Which place is empty? Write 0.”", "<b>Changes the wrong digit:</b> “Which place did we add to?”"],
    talk="Partner A builds a number with counters, partner B reads it in groups of three; then swap.",
    wedo_watch=["<b>Agrees with Khadija:</b> “Is the 4 worth 400,000 or 40,000?”", "<b>Says 7 for every value:</b> “Which place? So it is worth ___.”"],
    stuck="Cover the ones part with a card. Read the thousands part. Then the ones part.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: build, read in threes, value of a digit. Leave the True or False and the Explain until reading is secure.",
    exits=["40,000. Shows: value of a digit by place.", "300,042. Shows: read in threes with 0 placeholders."],
    show="Show the chart for 502,130 beside 52,130. “Which place is empty? Why does the 0 matter?”",
    stems="“The value of the ___ in ___ is ___.” “The thousands repeat hundreds, tens, ones.” “The 0 holds the empty place.”",
    support="A grouped place value chart, counters, a card to cover a part, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: hundred thousands, million, placeholder.",
                      point="10 ten thousands make 1 hundred thousand. The thousands group has its own hundreds, tens and ones, like the ones group.",
                      ell="Point to the 2 groups: “thousands” and “ones”. Students echo. Show the comma between them.",
                      student="“The value of the 4 in 406,320 is 400,000.” Choral, partner, on your own.",
                      tier2="Build the number with counters. Cover one group at a time.",
                      watch="Students who jump from thousands to millions. Response: “The thousands have hundreds, tens and ones too.”")

attach(L, {
    "prereq": [
        N("In this problem we read a 5-digit number.", "4 ten thousands, 2 thousands, 3 hundreds, 0 tens, 5 ones: 42,305.", ["Count each place.", "Write it with a comma."],
          "Frame: “There are ___ ten thousands ...”", "Counters on a chart.", "Writing 4,235. Response: “The tens are empty: write 0.”",
          stuck="Gate: if this is not secure, reteach Numbers to 100,000 first.", tools=[PVT(42305, ["TTh", "Th", "H", "T", "O"])]),
        N("In this problem we name the next place.", "Each place is 10 times the place to its right: 10 ten thousands = 1 hundred thousand.",
          ["Say the places from the right.", "Circle the next one."], "Say the places together.", "A place strip O to HTh.",
          "Circling millions. Response: “Thousands have hundreds too.”", tools=[PVT(100000, C6)]),
        N("In this problem we join 2 parts.", "6 ten thousands and 2 tens: 60,020. The 0s hold the empty places.", ["Write 60,000.", "Put 20 in the tens and ones."],
          "Frame: “60,000 + 20 = ___.”", "A chart to write the digits in.", "Writing 6,020 or 60,0020. Response: “Each part in its place.”", tools=[PVT(60020, C6)]),
    ],
    "ido": [
        N("In this problem we read a 6-digit number.", "Thousands part: 4 hundreds, 0 tens, 6 ones = 406 thousand. Ones part: 320. So 406,320.",
          ["Read the thousands part: 406.", "Say “thousand”.", "Read the ones part: 320.", "Write 406,320."], "Point to each group as you say it.",
          "Cover the ones part with a card.", "Writing 46,320. Response: “An empty place still needs 0.”", say="“How many in the thousands group?”",
          tools=[PVT(406320, C6)]),
        N("In this problem we add counters.", "3 counters in the ten thousands is 30,000 more. Only that digit changes: 406,320 becomes 436,320.",
          ["Add 3 counters to the ten thousands.", "0 becomes 3.", "Read 436,320."], "Frame: “The ___ place changed.”", "Move real counters.",
          "Writing 409,320. Response: “Which place did we add to?”", student="“The ten thousands changed.”", tools=[PVT(406320, C6)]),
    ],
    "wedo": [
        N("In this problem we check Khadija.", "4 counters in the hundred thousands, none in the ten thousands: 403,210. Khadija left out the 0.",
          ["Count each place.", "The ten thousands is empty: 0.", "Circle False.", "Write 403,210."], "Frame: “Khadija forgot the ___.”",
          "Point to the empty place.", "Circling True. Response: “Is the 4 worth 40,000 or 400,000?”", tools=[PVT(403210, C6)]),
        N("In this problem we find the value of the 7.", "472,692: ten thousands, 70,000. 47,964: thousands, 7,000. 23,671: tens, 70.",
          ["Find the 7.", "Count its place from the right.", "Write its value."], "Frame: “The 7 is in the ___ place.”", "Write each number in a chart.",
          "Writing 7. Response: “7 what?”", tools=[PVT(472692, C6)]),
        N("In this problem we find an 8 in the thousands.", "The thousands is 4th from the right. 328,704 has 8 there.", ["Count 4 places from the right.", "Is it 8?", "Circle it."],
          "Frame: “The 8 is in the ___ place.”", "Write each in a chart.", "Circling 834,492. Response: “That 8 is in the hundred thousands.”",
          tools=[PVT(328704, C6)]),
        N("In this problem we break apart 124,306.", "1 hundred thousand, 2 ten thousands, 4 thousands, 3 hundreds, 0 tens, 6 ones. The missing part is 20,000.",
          ["Read each place.", "The 2 is in the ten thousands.", "Write 20,000."], "Frame: “The 2 is worth ___.”", "Part-whole model.",
          "Writing 2,000. Response: “Count the places.”", tools=[{"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}]),
    ],
    "youdo": [
        N("In this problem we read a 6-digit number.", "Thousands part 215, ones part 403: 215,403.", ["Count each place.", "Read in 2 groups.", "Write it."],
          "Frame: “___ thousand, ___.”", "Cover one group.", "Writing 215,43. Response: “The tens are empty: 0.”", tell="“Count every place, even empty ones.”",
          tools=[PVT(215403, C6)]),
        N("In this problem we choose a value.", "The 4 is in the thousands place: 4,000.", ["Find the 4.", "Count its place.", "Circle c)."], "Read the choices aloud.",
          "Write 124,306 in a chart.", "Circling d). Response: “Count the places from the right.”", tell="“Find the place first.”", tools=[PVT(124306, C6)]),
        N("In this problem we write a number in a chart.", "690,018: HTh 6, TTh 9, Th 0, H 0, T 1, O 8.", ["Read in 2 groups: 690 and 018.", "One digit in each box.", "Write 0 in empty places."],
          "Frame: “The ___ goes in the ___ place.”", "Counters first.", "Leaving boxes empty. Response: “Every place needs a digit.”", tell="“6 boxes, 6 digits.”",
          tools=[PVT(690018, C6)]),
        N("In this problem we find 5 hundred thousands.", "Hundred thousands is 6th from the right. 512,064 and 500,300 have a 5 there.",
          ["Count 6 places from the right.", "Is it 5?", "Circle all that are."], "Frame: “The 5 is worth ___.”", "Write each in a chart.",
          "Circling 50,300. Response: “It has 5 digits. Is there a hundred thousands?”", tell="“There may be more than 1.”", tools=[PVT(512064, C6)]),
        N("In this problem we compare.", "99,999 has no hundred thousands; 100,000 has 1. So 99,999 &lt; 100,000.", ["Count the digits.", "Compare the biggest place.", "Write &lt;."],
          "Frame: “___ is less than ___.”", "Both in charts.", "Writing &gt; because of many 9s. Response: “Which has a hundred thousand?”",
          tell="“Look at the biggest place.”", tools=[PVT(100000, C6)]),
        N("In this problem we add 2 hundred thousands.", "3 hundred thousands + 2 = 5 hundred thousands: 504,521. Only that digit changes.",
          ["Add 2 counters.", "3 becomes 5.", "Read 504,521."], "Frame: “The ___ place changed.”", "Move counters.", "Writing 304,721. Response: “Which place?”",
          tell="“Only 1 place changes.”", tools=[PVT(304521, C6)]),
        N("In this problem we compare 2 digits.", "8 is a bigger digit, but it is in the thousands: 8,000. The 7 is in the ten thousands: 70,000. So False.",
          ["Find the 8: 8,000.", "Find the 7: 70,000.", "Compare.", "Circle False."], "Frame: “The 7 is worth more because ___.”",
          "Chart with values under it.", "Circling True because 8 &gt; 7. Response: “Look at the places.”", tell="“Compare values, not digits.”",
          reveals="Value comes from place, not the digit. Skip if overloaded.", tools=[PVT(578620, C6)]),
        N("In this problem we explain.", "The smallest 6-digit number is 100,000, 1 more than 99,999. Every 6-digit number has a hundred thousands digit.",
          ["Find the smallest 6-digit number.", "Compare with 99,999.", "Write the reason."], "Frame: “The smallest 6-digit number is ___.”",
          "Count on from 99,999 on a chart.", "Writing “more digits is bigger” only. Response: “Why? Which place?”", tell="“Use a place word.”"),
    ],
    "exit": [
        N("In this problem we find a value.", "The 4 is in the ten thousands: 40,000.", ["Find the place.", "Write the value."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 4,000. Note it.", reveals="Value of a digit by place."),
        N("In this problem we write a numeral.", "300 thousand, 42: 300,042. The ten thousands, thousands and hundreds hold 0.", ["Write 300.", "Comma.", "Write 042."],
          "Read aloud.", "Read aloud.", "Writing 30,042 or 300,42. Note it.", reveals="Read in threes and 0 placeholders."),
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

C5 = ["TTh", "Th", "H", "T", "O"]
NL = lambda a, b, st, m, j=None: {"k": "numberline", "from": a, "to": b, "step": st, "marks": m, **({"jumps": j} if j else {})}
_sup(L, {
    "prereq": [
        S(["Put 4, 2, 3, 0 and 5 counters in the TTh, Th, H, T, O columns.", "Count each column. The tens column is empty: 0."],
          ["Write 40,000 + 2,000 + 300 + 5.", "Write 42,305."], "“An empty place still gets a 0.”", [PVT(42305, C5)]),
        S(["Put 10 ten thousand counters in a row.", "Exchange them for 1 counter in the next column left."],
          ["Draw a place strip: O, T, H, Th, TTh, HTh.", "Each box is 10 times the box on its right."],
          "“10 ten thousands make 1 hundred thousand.”", [PVT(100000, C6, show="number")]),
        S(["Put 6 counters in the ten thousands and 2 in the tens.", "Read the chart. Write 0 in the empty places."],
          ["Draw a part-whole model: 60,000 and 20 make 60,020."], "“The 2 goes in the tens. The 0s hold the other places.”",
          [PVT(60020, C5), {"k": "partwhole", "whole": 60020, "parts": [60000, 20]}]),
    ],
    "ido": [
        S(["Build 406,320 on a grouped chart with counters.", "Cover the ones group. Read “406 thousand”.", "Uncover. Read “320”."],
          ["Write 400,000 + 6,000 + 300 + 20.", "Write 406,320 with the comma between the groups."],
          "“Each group reads like a 3-digit number. The comma says “thousand”.”", [PVT(406320, C6)]),
        S(["Build 406,320.", "Add 3 counters to the ten thousands.", "Read 436,320."],
          ["Draw a number line 400,000 to 450,000.", "Jump 30,000 from 406,320 to 436,320."], "“3 ten thousands are 30,000 more.”",
          [PVT(406320, C6), NL(400000, 450000, 10000, [406320, 436320], [[406320, 436320, "+ 30,000"]])]),
    ],
    "wedo": [
        S(["Build 403,210 with counters.", "Build Khadija's 43,210 next to it.", "Compare the 4: hundred thousands or ten thousands?"],
          ["Write both in charts. Ring the empty ten thousands in 403,210."], "“Without the 0, the 4 slides to a smaller place.”",
          [PVT(403210, C6), {"k": "compare", "a": 403210, "b": 43210}]),
        S(["Write each number on a place value mat.", "Put a counter on the 7.", "Name the place. Say the value."],
          ["Draw 3 charts. Ring the 7. Write 70,000, 7,000, 70."], "“The 7 is worth more when it is further left.”",
          [PVT(472692, C6), PVT(47964, C6), PVT(23671, C6)]),
        S(["Write each number on a mat.", "Put a counter on the thousands column (4th from the right).", "Which one shows 8?"],
          ["Draw 4 charts. Shade the thousands. Circle the 8."], "“The thousands is the 4th place from the right.”",
          [PVT(834492, C6), PVT(6207, C6), PVT(328704, C6), PVT(180000, C6)]),
        S(["Build 124,306 with counters.", "Move each column of counters into its own part."],
          ["Draw the part-whole model with 5 parts.", "The 2 ten thousands are 20,000."], "“Each part is one place's value.”",
          [{"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}]),
    ],
    "youdo": [
        S(["Put 2, 1, 5, 4, 0, 3 counters in the columns.", "Read the thousands group, then the ones group."],
          ["Write 200,000 + 10,000 + 5,000 + 400 + 3."], "“215 thousand, 403.”", [PVT(215403, C6)]),
        S(["Write 124,306 on a mat.", "Point to the 4. Count places from the right: ones, tens, hundreds, thousands."],
          ["Write the value under each digit. The 4 is 4,000."], "“4 thousands are worth 4,000.”", [PVT(124306, C6)]),
        S(["Read 690,018 in 2 groups: 690 thousand, 18.", "Put 6, 9, 0, 0, 1, 8 counters in the columns."],
          ["Write one digit in each box. Write 0 where there are no counters."], "“Every place needs a digit, even 0.”", [PVT(690018, C6)]),
        S(["Write each number on a mat.", "Put a counter on the hundred thousands column.", "Is it a 5?"],
          ["Draw 4 charts. Shade the 6th place from the right."], "“50,300 has no hundred thousands place filled.”",
          [PVT(512064, C6), PVT(152064, C6), PVT(500300, C6), PVT(50300, C6)]),
        S(["Build 99,999 with counters. Add 1 more.", "Exchange all the way: 1 hundred thousand."],
          ["Draw a number line 99,990 to 100,010.", "99,999 is just before 100,000."], "“99,999 + 1 = 100,000, so 99,999 is less.”",
          [{"k": "compare", "a": 99999, "b": 100000}, NL(99990, 100010, 1, [99999, 100000])]),
        S(["Build 304,521.", "Add 2 counters to the hundred thousands.", "Read 504,521."],
          ["Number line 300,000 to 600,000. Jump 200,000."], "“2 hundred thousands are 200,000 more.”",
          [PVT(304521, C6), NL(300000, 600000, 100000, [304521, 504521], [[304521, 504521, "+ 200,000"]])]),
        S(["Build 578,620.", "Put a red ring on the 7 and the 8.", "Write each value under it."],
          ["Write 70,000 and 8,000. Compare them."], "“Compare the values, not the digits.”",
          [PVT(578620, C6), {"k": "compare", "a": 70000, "b": 8000}]),
        S(["Build 99,999. Add 1 counter to the ones.", "Exchange 10 for 1 again and again.", "You get 1 hundred thousand."],
          ["Number line 99,998 to 100,002: 100,000 is right after 99,999."], "“The smallest 6-digit number is 100,000.”",
          [PVT(99999, C6), NL(99998, 100002, 1, [99999, 100000])], ptools=[PVT(99999, C6), {"k": "compare", "a": 100000, "b": 99999}]),
    ],
    "exit": [
        S(["Write 245,812 on a mat.", "Point to the 4. Name its place."], ["Write the value under each digit."], "“The 4 is in the ten thousands.”",
          [PVT(245812, C6)], ptools=[PVT(245812, C6)]),
        S(["Put 3 counters in the hundred thousands, 4 in the tens, 2 in the ones.", "Write 0 in the empty places."],
          ["Write 300,000 + 40 + 2 = 300,042."], "“300 thousand, then 042.”", [PVT(300042, C6)], ptools=[PVT(300042, C6)]),
    ],
})
L["wedo"][1]["guide"] = gd(**{**L["wedo"][1]["guide"].kw, "tools": [PVT(472692, C6), PVT(47964, C6), PVT(23671, C6)]})
L["wedo"][2]["guide"] = gd(**{**L["wedo"][2]["guide"].kw, "tools": [PVT(834492, C6), PVT(6207, C6), PVT(328704, C6), PVT(180000, C6)]})
L["youdo"][3]["guide"] = gd(**{**L["youdo"][3]["guide"].kw, "tools": [PVT(512064, C6), PVT(152064, C6), PVT(500300, C6), PVT(50300, C6)]})
L["youdo"][4]["guide"] = gd(**{**L["youdo"][4]["guide"].kw, "tools": [{"k": "compare", "a": 99999, "b": 100000}, PVT(99999, C6)]})
L["youdo"][6]["guide"] = gd(**{**L["youdo"][6]["guide"].kw, "tools": [PVT(578620, C6)]})

L["warm4_guides"] = [
    _gd0(intro="In this box we divide 56 by 7.", steps=["Think: 7 times what is 56?", "7 × 8 = 56.", "Write 8."],
         point="Division undoes multiplication: 56 shared into 7 equal groups is 8 in each group.", ell="Frame: “56 ÷ 7 = ___ because 7 × ___ = 56.”",
         tier2="Find 56 in the 7 column of a multiplication chart.", watch="Writing 9 or 7. Response: “Check: 7 × your answer.”",
         tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}],
         support=dict(concrete=["Share 56 counters into 7 cups, 1 at a time.", "Count 1 cup: 8."], visual=["Draw 7 circles. Put dots in turn until 56."],
                      say="“7 equal groups of 8 make 56.”", tools=[{"k": "barmodel", "mode": "share", "total": 56, "groups": 7, "each": "?", "answer": 8}])),
    _gd0(intro="In this box we remember 1 hour.", steps=["The long hand goes once around.", "Count the minutes in 5s: 12 fives.", "Write 60."],
         point="1 hour is the long hand going all the way around: 12 jumps of 5 minutes is 60 minutes.", ell="Frame: “1 hour = ___ minutes.”",
         tier2="Count 5s around a clock with a finger.", watch="Writing 100 or 12. Response: “Count the minutes around the clock.”",
         tools=[{"k": "clock", "time": "3:00", "to": "4:00"}],
         support=dict(concrete=["Turn the long hand of a toy clock from 12 back to 12.", "Count in 5s each time it passes a number."],
                      visual=["Draw a clock. Write 5, 10, 15 ... 60 round the outside."], say="“Once around is 60 minutes.”",
                      tools=[{"k": "clock", "time": "3:00", "to": "4:00"}])),
    _gd0(intro="In this box we find the area.", steps=["Count the rows: 3.", "Count the squares in a row: 4.", "3 × 4 = 12 squares."],
         point="Area is how many squares cover the shape. Rows of equal squares make an array: 3 rows of 4.", ell="Frame: “The area is ___ squares.”",
         tier2="Touch and count each square.", watch="Counting the sides (14). Response: “Count the squares inside.”",
         tools=[{"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
         support=dict(concrete=["Cover a 4 by 3 rectangle with square tiles.", "Count the tiles."], visual=["Draw the grid. Number the squares 1 to 12."],
                      say="“3 rows of 4 squares cover it: 12 squares.”", tools=[{"k": "grid", "cols": 4, "rows": 3}])),
    _gd0(intro="In this box we name the sides of a hexagon.", steps=["Draw a hexagon.", "Number each side.", "Write 6."],
         point="Hexa means 6: a hexagon has 6 straight sides and 6 vertices.", ell="Frame: “A hexagon has ___ sides.”",
         tier2="Hold a hexagon pattern block. Count the sides with a finger.", watch="Counting a side twice. Response: “Mark each side as you count.”",
         tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
         support=dict(concrete=["Hold a hexagon pattern block.", "Put a sticker on each side as you count."], visual=["Draw a hexagon. Number the sides 1 to 6."],
                      say="“A hexagon has 6 sides.”", tools=[{"k": "patternblocks", "pieces": ["hexagon"]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}],
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "grid", "cols": 4, "rows": 3}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5}, {"k": "patternblocks", "pieces": ["hexagon"]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 42305, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 42305, "split": True}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [42305]}],
        [{"k": "pvchart", "digits": 100000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 100000, "split": True}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [100000]}],
        [{"k": "pvchart", "digits": 60020, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 60020, "split": True}, {"k": "partwhole", "whole": 60020, "parts": [60000, 20]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 406320, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 406320, "split": True}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [406320]}],
        [{"k": "pvchart", "digits": 406320, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 406320, "split": True}, {"k": "numberline", "from": 400000, "to": 450000, "step": 10000, "marks": [406320, 436320], "jumps": [[406320, 436320, "+ 30,000"]]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 403210, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 403210, "split": True}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [403210]}],
        [{"k": "pvchart", "digits": 472692, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 472692, "split": True}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [472692]}],
        [{"k": "pvchart", "digits": 834492, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 834492, "split": True}, {"k": "numberline", "from": 800000, "to": 900000, "step": 10000, "labels": "ends", "marks": [834492]}],
        [{"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}, {"k": "barmodel", "mode": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 215403, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 215403, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [215403]}],
        [{"k": "pvchart", "digits": 124306, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 124306, "split": True}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [124306]}],
        [{"k": "pvchart", "digits": 690018, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 690018, "split": True}, {"k": "numberline", "from": 600000, "to": 700000, "step": 10000, "labels": "ends", "marks": [690018]}],
        [{"k": "pvchart", "digits": 512064, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 512064, "split": True}, {"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "ends", "marks": [512064]}],
        [{"k": "compare", "a": 99999, "b": 100000}, {"k": "arrowcards", "n": 99999, "split": True}, {"k": "numberline", "from": 99990, "to": 100010, "step": 1, "marks": [99999, 100000]}],
        [{"k": "pvchart", "digits": 304521, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 304521, "split": True}, {"k": "numberline", "from": 300000, "to": 600000, "step": 100000, "marks": [304521, 504521], "jumps": [[304521, 504521, "+ 200,000"]]}],
        [{"k": "pvchart", "digits": 578620, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 578620, "split": True}, {"k": "numberline", "from": 500000, "to": 600000, "step": 10000, "labels": "ends", "marks": [578620]}],
        [{"k": "pvchart", "digits": 99999, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 99999, "split": True}, {"k": "numberline", "from": 99998, "to": 100002, "step": 1, "marks": [99999, 100000]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 245812, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 245812, "split": True}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [245812]}],
        [{"k": "pvchart", "digits": 300042, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 300042, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [300042]}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 56, "groups": 7, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}], {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 42305, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [42305]}),
        ({"k": "pvchart", "digits": 100000, "show": "number", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 100000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 60020, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 60020, "parts": [60000, 20]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 406320, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 500000, "step": 10000, "labels": "ends", "marks": [406320]}),
        ({"k": "pvchart", "digits": 406320, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 450000, "step": 10000, "marks": [406320, 436320], "jumps": [[406320, 436320, "+ 30,000"]]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 403210, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 403210, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 472692, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 472692, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 834492, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 834492, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}, {"k": "partwhole", "whole": 124306, "parts": [100000, 20000, 4000, 300, 6]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 215403, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [215403]}),
        ({"k": "pvchart", "digits": 124306, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [124306]}),
        ({"k": "pvchart", "digits": 690018, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 600000, "to": 700000, "step": 10000, "labels": "ends", "marks": [690018]}),
        ({"k": "pvchart", "digits": 512064, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 512064, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}),
        ({"k": "pvchart", "digits": 99999, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 99990, "to": 100010, "step": 1, "marks": [99999, 100000]}),
        ({"k": "pvchart", "digits": 304521, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 300000, "to": 600000, "step": 100000, "marks": [304521, 504521], "jumps": [[304521, 504521, "+ 200,000"]]}),
        ({"k": "pvchart", "digits": 578620, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "compare", "a": 70000, "b": 8000}),
        ({"k": "pvchart", "digits": 99999, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 99998, "to": 100002, "step": 1, "marks": [99999, 100000]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 245812, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [245812]}),
        ({"k": "pvchart", "digits": 300042, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [300042]}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _read(n, say=None):
    """a "What number is shown?" support card (plain dict for add_problem) for a 6-digit number"""
    th, on = divmod(n, 1000)
    return dict(concrete=["Put counters in the grouped chart: the thousands group, then the ones group.", f"Count the thousands group: {th}. Say “thousand”.", f"Count the ones group: {on:03d}."],
                visual=["Cover the ones group with a card. Read the thousands group.", f"Uncover it. Write {n:,}."],
                say=say or "“Read the thousands group, say thousand, then read the ones group.”", tools=[PVT(n, C6)])


# decision 7: a partly worked We Do 1 (the I Do 1 type): both groups are read; students write the number
add_problem(L, "wedo", dict(prompt="What number is shown?", svg=pvc(325140, C6, group=True),
                            work=fr("Thousands: 325. Ones: 140. The number is " + bx("325,140") + "."), a="325,140",
                            notes="Partly worked: the thousands group (325) and the ones group (140) are read. Students write the number with the comma."),
            dict(intro="In this problem we finish the last step.", point="Both groups are read: 325 thousand and 140. Students write 325,140. The comma goes between the 2 groups.",
                 steps=["Read the line: thousands 325, ones 140.", "Write 325, then a comma, then 140.", "Read it: 325 thousand, 140."],
                 say="“The thousands group is 325. The ones group is 140. Write the number. Where does the comma go?”", student="“The number is 325,140.”",
                 ell="Frame: “___ thousand, ___.”", tier2="Cover the ones group with a card. Read the thousands group first.",
                 watch="Writing 325140 or 32,5140. Response: “The comma goes between the 2 groups.”",
                 stuck="Reteach the prerequisite: read a 5-digit number from counters. Build 25,140 on a TTh Th H T O chart.", tools=[PVT(325140, C6)]),
            _read(325140, "“325 thousand, 140.”"),
            best=[PVT(325140, C6), {"k": "arrowcards", "n": 325140, "split": True}], tools=(PVT(325140, C6), PVT(325140, C6)), at=0)
# decision 7: 3 ★ problems of one type in a row (What number is shown?): 215,403 and new 132,051 and 241,320; then the value of the 4 and the chart
for _n, _at in ((132051, 1), (241320, 2)):
    _ds = f"{_n:,}"; _th, _on = divmod(_n, 1000)
    add_problem(L, "youdo", dict(stars=1, prompt="What number is shown?", svg=pvc(_n, C6, group=True), work=fr(bx(_ds)), a=_ds),
                dict(intro="In this problem we read a 6-digit number.", point=f"Thousands part {_th}, ones part {_on:03d}: {_ds}." + (" The hundreds are empty: 0." if _on < 100 else ""),
                     steps=["Count each place.", "Read in 2 groups.", "Write it."], ell="Frame: “___ thousand, ___.”", tier2="Cover one group.",
                     watch=("Writing 132,51. Response: “The hundreds are empty: 0.”" if _on < 100 else f"Writing {_n}. Response: “The comma goes between the 2 groups.”"),
                     tell="“Count every place, even empty ones.”",
                     stuck="Reteach the prerequisite: read a 5-digit number from counters. Build 42,305 on a TTh Th H T O chart.", tools=[PVT(_n, C6)]),
                _read(_n), best=[PVT(_n, C6), {"k": "arrowcards", "n": _n, "split": True}], tools=(PVT(_n, C6), PVT(_n, C6)), at=_at)
_R = "Reteach the prerequisite: read a 5-digit number from counters. Build 42,305 on a TTh Th H T O chart and count each column."
_V = "Reteach the prerequisite: the value of a digit in a 5-digit number. In 42,305, the 4 is 4 ten thousands: 40,000."
_Z = "Reteach the prerequisite: the 0 placeholder. Build 403,210 and 43,210 side by side. Point to the empty place."
fill_teacher(L, {
    "prereq": [("“Count each column. Is a place empty?”", None), ("“Say the places from the right with me.”", "Reteach the prerequisite: 10 in one place make 1 in the next. Swap 10 ten counters for 1 hundred counter."),
               ("“60,000. Then 20. Where does each part go?”", _Z)],
    "ido": [(None, _R), ("“Which place did we add to? Only that digit changes.”", _V)],
    "wedo": [(None, None), ("“Is Khadija right? Is a place empty?”", _Z), ("“Find the 7. Which place is it in?”", _V),
             ("“Count 4 places from the right. Is it an 8?”", _V), ("“Which place is the 2 in? What is it worth?”", _V)],
    "youdo": [(None, _R), (None, None), (None, None), (None, _V), (None, _Z), (None, _V),
              (None, "Reteach the prerequisite: compare by the biggest place. Put 99,999 and 100,000 in charts, ones under ones."),
              (None, "Reteach the prerequisite: add 1 counter to one place. Build 304,521 and add 1 hundred thousand counter."),
              (None, _V), (None, "Reteach the prerequisite: count on 1 from 99,999 on a chart: 100,000.")],
    "exit": [("“Read it yourself. Which place is the 4 in?”", _V), ("“Read it yourself. Read it in 2 groups.”", _Z)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What number is shown?" problems
