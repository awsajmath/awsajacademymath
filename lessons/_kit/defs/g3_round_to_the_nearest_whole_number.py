"""Grade 3 · Round to the nearest whole number (support block).
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). A decimal with 1 decimal place rounds to the whole number it is closer
to on a number line in tenths: find the 2 whole numbers on each side, see which one is closer, say the stem. Then the
tenths digit decides (0 to 4 tenths: round down, 5 to 9 tenths: round up); exactly halfway (.5) rounds up. “Round
down” keeps the whole number: 8.2 rounds to 8, never 7. Pictures are our own number lines in tenths with a dashed
halfway mark. Test formats: multiple choice, "circle all that apply", True / False with "Explain", QR money.
Year build yb68."""
from defs._yb68_m import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nline, rl, pick)

NL = lambda lo, mark: {"k": "numberline", "from": lo, "to": lo + 1, "step": 0.1, "decimals": 1, "labels": [lo, round(lo + 0.5, 1), lo + 1],
                       "marks": [mark]}
NL10 = {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}


def tenths_line(lo, boxes=True, w=680, fs=28):
    """a number line from lo to lo + 1 with the tenths labeled; the 2 whole numbers are empty boxes to fill in."""
    labs = [round(lo + k / 10, 1) for k in range(1, 10)]
    return nline(lo, lo + 1, 0.1, label_list=labs + ([lo, lo + 1] if boxes else []), boxes=(lo, lo + 1) if boxes else (), w=w, fs=fs)


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("Write 7 tenths as a decimal.") + big("{B}"), "0.7", "Write 7 tenths as a decimal.", "Tenths", "last week"),
    calc("3 × 40 =", "120", "Multiply by 10s", "last month"),
    calc("500 − 236 =", "264", "Subtract 3-digit numbers", "last term"),
]

L = dict(
    id="G3_Round_to_the_nearest_whole_number", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "decimalgrid"],
    grade="Grade 3",
    title="Round to the nearest whole number",
    ican="I can round a decimal to the nearest whole number.",
    ccss="",
    wrm="WRM Year 4 · Summer Block 1 · Step 7",
    prereq=[
        dict(q=wq("Round 32 to the nearest 10.") + big("{B}"),
             a="30", slide="Round 32 to the nearest 10."),
        dict(q=wq("Is 4.3 closer to 4 or 5? Circle it.") + f'<p class="frame">{pick("4", "5")}</p>', a="4", slide="Is 4.3 closer to 4 or 5?"),
        dict(q=wq("What is the tenths digit in 6.7?") + fr("The tenths digit is {B}"), a="7", slide="What is the tenths digit in 6.7?"),
    ],
    intro=dict(
        vocab=[("round", "find the closest whole number"), ("whole number", "a number with no tenths: 6, 7"),
               ("halfway", "the middle: 6.5 is halfway between 6 and 7")],
        svg=rl(6, 6.7),
        rule="6.7 is between 6 and 7. It is after halfway (6.5), so it is closer to 7. 6.7 rounds to 7. Halfway (.5) rounds up.",
        stem="___ is between ___ and ___. It is closer to ___, so it rounds to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Round 6.7 to the nearest whole number.", svg=rl(6, 6.7), work=fr("6.7 rounds to {B}"), a="7",
             notes="6.7 is between 6 and 7. It is after halfway, so it is closer to 7."),
        dict(wide=True, prompt="Round 3.2 to the nearest whole number.", svg=rl(3, 3.2), work=fr("3.2 rounds to {B}"), a="3",
             notes="3.2 is between 3 and 4. It is before halfway, so it is closer to 3. We keep the 3."),
        dict(wide=True, prompt="Round 9.5 to the nearest whole number.", svg=rl(9, 9.5), work=fr("9.5 rounds to {B}"), a="10",
             notes="9.5 is exactly halfway between 9 and 10. Halfway rounds up: 10."),
    ],
    wedo=[
        dict(wide=True, prompt="Round 4.3 to the nearest whole number.", svg=rl(4, 4.3), work=frs("4.3 is closer to {B}", "4.3 rounds to {B}"), a="4; 4"),
        dict(wide=True, prompt="Write the 2 whole numbers. Then round 7.4.", svg=tenths_line(7), work=fr("7.4 rounds to {B}"), a="7 and 8; 7"),
        dict(wide=True, prompt="Nasser says: “8.2 rounds to 7. 2 tenths is less than 5 tenths.” Circle True or False. Explain.",
             work=TF + fr("8.2 rounds to {B}"), a="False. 8.2 is between 8 and 9, closer to 8. It rounds to 8."),
        dict(prompt="Round 21.8 to the nearest whole number. Circle it.", work=mc(["21", "22", "21.9"]), a="b) 22"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Round 2.4 to the nearest whole number.", svg=rl(2, 2.4), work=fr("2.4 rounds to {B}"), a="2"),
        dict(wide=True, stars=1, prompt="Round 15.8 to the nearest whole number.", svg=rl(15, 15.8), work=fr("15.8 rounds to {B}"), a="16"),
        dict(wide=True, stars=1, prompt="Round to the nearest whole number.", work=frs("1.8 rounds to {B}", "4.2 rounds to {B}"), a="2; 4"),
        dict(stars=2, prompt="Circle all the numbers that round to 5.", work=choices(["4.6", "5.4", "5.5", "4.4"]), a="4.6 and 5.4"),
        dict(wide=True, stars=2, prompt="Round to the nearest whole number.", work=frs("0.9 rounds to {B}", "99.8 rounds to {B}"), a="1; 100"),
        dict(stars=2, prompt="A pen costs QR&nbsp;3.60. Round it to the nearest riyal.", work=fr("QR {B}"), a="QR 4"),
        dict(wide=True, stars=3, prompt="A number has 1 decimal place. It rounds to 32. Write 2 numbers it could be.", work=frs("{B}", "{B}"),
             a="Any 2 of 31.5, 31.6 … 32.4 (for example 31.8 and 32.3)"),
        dict(wide=True, stars=3, prompt="Reem says: “3.5 rounds to 3.” Circle True or False. Explain.", work=TF + fr("3.5 rounds to {B}"),
             a="False. 3.5 is exactly halfway. Halfway rounds up: 4."),
    ],
    exit=[
        dict(wide=True, prompt="Round to the nearest whole number.", work=frs("4.2 rounds to {B}", "13.7 rounds to {B}"), a="4; 14"),
        dict(wide=True, prompt="Round 3.5 to the nearest whole number. Explain.", work=frs("3.5 rounds to {B}", "It is halfway, so it rounds {B}"),
             a="4; up"),
    ],
)
L["student_intro"] = "In this lesson we will round a decimal to the nearest whole number. We use a number line."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a tenths number line for box 2, base 10 for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 7 · Round to the nearest whole number"
L["guide_url"] = "https://drive.google.com/file/d/1V04k3AGGgqAdJKd_BcCs_AllhTK1QO2E/view"
L["guide"] = guide(
    one="A decimal rounds to the whole number it is closest to on the number line: “___ is between ___ and ___. It is closer to ___, so it rounds to ___.” Halfway (.5) rounds up.",
    dnm="find the 2 whole numbers first and see which is closer. “Round down” keeps the whole number (8.2 rounds to 8, not 7). Exactly 5 tenths rounds up.",
    model="A number line from one whole number to the next in tenths, halfway dashed, the decimal marked with a red arrow.",
    avoid="A “chop off the decimal” rule with no number line; rounding to 1 decimal place.",
    strands=["multiplication facts (fluency)", "tenths (last week)", "multiply by 10s (last month)", "subtract 3-digit numbers (last term)"],
    checks=["32 rounds to 30.", "4.3 is closer to 4.", "The tenths digit in 6.7 is 7."],
    gate="if rounding to the nearest 10 is shaky, stop. Round 32 on a 30 to 40 line first, with 35 marked as halfway.",
    vocab=[("round", "find the closest whole number"), ("whole number", "a number with no tenths: 6, 7"),
           ("halfway", "the middle: 6.5 is halfway between 6 and 7")],
    words=["“Which 2 whole numbers is it between?”", "“Is it closer to the smaller or the larger whole number?”",
           "“How many tenths? So does it round up or down?”", "“What happens when it is exactly 5 tenths?”"],
    routine="Read the number, find the 2 whole numbers, mark it on the line, say which is closer, round, say why.",
    route=["Recap: 32 rounds to 30 (nearest 10).", "6.7 on a tenths line: between 6 and 7, closer to 7.", "3.2: closer to 3; we keep the 3.",
           "9.5: exactly halfway rounds up.", "Then the tenths digit: under 5 down, 5 or more up.", "Last: 99.8 to 100, and money."],
    ido_watch=["<b>Always rounds down (6.7 to 6):</b> “Check the tenths. 6.7 is closer to 7.”", "<b>9.5 to 9:</b> “Exactly 5 tenths always rounds up.”"],
    talk="Partner A says the 2 whole numbers. Partner B says which is closer and rounds. Swap.",
    wedo_watch=["<b>Agrees with Nasser (7):</b> “8.2 is between 8 and 9. Is 7 one of them?”", "<b>Circles 21.9:</b> “A whole number has no tenths.”"],
    stuck="Give forced choice first: “Closer to 4 or 5?”, with the number marked on the line, then ask “Why?”.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Keep a tenths number line on every table.",
    skip="Protect: mark on the line, decide the closer whole number, round, including .5 rounds up. Leave ★★★ 7 (all possible numbers) and 99.8 until 1 decimal place rounding is secure.",
    exits=["4 and 14.", "4: halfway rounds up."],
    show="Show 8.2 on a tenths line. “Nasser says it rounds to 7. Do you agree? Prove it on the line.”",
    stems="“___ is between ___ and ___.” “It is closer to ___, so it rounds to ___.” “There are ___ tenths: 5 or more, so I round up.” “___ is halfway, so it rounds up.”",
    support="Tenths number lines (whole numbers at each end, halfway dashed), a place value chart, base 10.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, whole number and halfway.",
                      point="6.7 is between 6 and 7. The halfway point is 6.5. 6.7 is after halfway, so it is closer to 7 and rounds to 7. Rounding finds the closest whole number.",
                      ell="Walk the number line on the floor from 6 to 7; stop at 6.7: “Which end is closer?” Students echo: “6.7 rounds to 7.”",
                      student="“6.7 is between 6 and 7. It is closer to 7, so it rounds to 7.” Choral, partner, alone.",
                      tier2="A number line on the floor or desk. Count the tenths steps to each end: 3 to 7, 7 to 6.",
                      watch="Students who say 6 because 6 is the first digit. Response: “Count the steps to each end. Which is fewer?”")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 10.", "32 is between 30 and 40. 35 is halfway. 32 is before 35, so it is closer to 30.",
          ["Find 30 and 40.", "32 is before 35.", "Round to 30."], "Frame: “32 rounds to ___.”", "Count the steps from 32 to 30 and to 40.",
          "Writing 40. Response: “Which end is closer?”", tools=[NL10]),
        N("In this problem we find the closer whole number.", "4.3 is 3 tenths from 4 and 7 tenths from 5, so it is closer to 4.", ["Count the tenths from 4: 3.", "Count the tenths to 5: 7.", "3 is fewer: 4."],
          "Frame: “4.3 is closer to ___.”", "Count the steps on a tenths line with a finger.", "Circling 5. Response: “Count the steps to each end.”", tools=[NL(4, 4.3)]),
        N("In this problem we find the tenths digit.", "The digit after the decimal point is the tenths digit: in 6.7 it is 7.", ["Find the decimal point.", "Read the next digit: 7."],
          "Frame: “6.7 has ___ tenths.”", "Place value chart: ones and tenths.", "Writing 67. Response: “Only the digit after the point.”",
          tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": [6, 7]}]),
    ],
    "ido": [
        N("In this problem we round 6.7.", "6.7 is between 6 and 7. It is after halfway (6.5), so it is closer to 7. 6.7 rounds to 7.",
          ["Find the 2 whole numbers: 6 and 7.", "6.7 is after 6.5.", "It rounds to 7."], "Frame: “It is closer to 7, so it rounds to 7.”",
          "Count the steps: 3 steps to 7, 7 steps to 6.", "Writing 6 (chops off). Response: “Which end is closer?”",
          say="“Which 2 whole numbers is it between?”", tools=[NL(6, 6.7)]),
        N("In this problem we round 3.2.", "3.2 is between 3 and 4, before halfway, so it is closer to 3. Rounding down keeps the 3.",
          ["Find 3 and 4.", "3.2 is before 3.5.", "It rounds to 3."], "Frame: “It is closer to 3, so it rounds to 3.”",
          "Count the steps to each end.", "Writing 2 (rounds down a whole). Response: “Is 2 on this line?”", tools=[NL(3, 3.2)]),
        N("In this problem we round halfway.", "9.5 is exactly halfway between 9 and 10. Halfway rounds up: 10.",
          ["Find 9 and 10.", "9.5 is on the dashed line.", "Halfway rounds up: 10."], "Frame: “9.5 is halfway, so it rounds up to 10.”",
          "Count the steps: 5 and 5. Same, so we round up.", "Writing 9. Response: “Exactly 5 tenths rounds up.”", tools=[NL(9, 9.5)]),
    ],
    "wedo": [
        N("In this problem we round 4.3.", "4.3 is before halfway (4.5): closer to 4. It rounds to 4.", ["Find 4 and 5.", "4.3 is before 4.5.", "It rounds to 4."],
          "Frame: “4.3 is closer to ___.”", "Count the steps to each end.", "Writing 5 (always rounds up). Response: “Is it after halfway?”", tools=[NL(4, 4.3)]),
        N("In this problem we fill in the whole numbers.", "The tenths go 7.1 to 7.9, so the ends are 7 and 8. 7.4 is before halfway: 7.",
          ["Read the tenths: 7.1 … 7.9.", "Write 7 and 8 at the ends.", "7.4 rounds to 7."], "Frame: “The line goes from ___ to ___.”",
          "Count on from 7.9: 1 more tenth is 8.", "Writing 7.10 at the end. Response: “10 tenths make 1 whole: 8.”", tools=[NL(7, 7.4)]),
        N("In this problem we check Nasser.", "8.2 is between 8 and 9, not 7 and 8. It is closer to 8. Rounding down keeps the 8.",
          ["Find 8 and 9.", "8.2 is closer to 8.", "Circle False."], "Frame: “Nasser is wrong. 8.2 rounds to 8.”",
          "Mark 8.2 on a line from 8 to 9.", "Circling True. Response: “Is 7 on the line from 8 to 9?”", tools=[NL(8, 8.2)]),
        N("In this problem we choose the answer.", "21.8 is between 21 and 22, after halfway: 22. 21.9 is not a whole number.",
          ["Find 21 and 22.", "8 tenths: round up.", "Circle b)."], "Frame: “21.8 rounds to ___.”",
          "Line from 21 to 22 in tenths.", "Circling 21.9. Response: “A whole number has no tenths.”", tools=[NL(21, 21.8)]),
    ],
    "youdo": [
        N("In this problem we round 2.4.", "2.4 is before 2.5: closer to 2.", ["Find 2 and 3.", "2.4 is before halfway.", "It rounds to 2."],
          "Frame: “2.4 is closer to ___.”", "Count the steps to each end.", "Writing 3. Response: “Is it after halfway?”",
          tell="“Find the 2 whole numbers first.”", tools=[NL(2, 2.4)]),
        N("In this problem we round 15.8.", "15.8 is after 15.5: closer to 16.", ["Find 15 and 16.", "15.8 is after halfway.", "It rounds to 16."],
          "Frame: “15.8 rounds to ___.”", "Count the steps: 2 to 16.", "Writing 15. Response: “Which end is closer?”",
          tell="“Look at the halfway line.”", tools=[NL(15, 15.8)]),
        N("In this problem we round with no line.", "1.8: 8 tenths, round up to 2. 4.2: 2 tenths, round down to 4.",
          ["Read the tenths digit.", "Under 5: keep the whole number.", "5 or more: the next whole number."], "Frame: “There are ___ tenths, so I round ___.”",
          "Sketch a line from 1 to 2 and from 4 to 5.", "Writing 1 for 1.8. Response: “8 tenths is more than halfway.”",
          tell="“Count the tenths. 5 or more rounds up.”", tools=[NL(1, 1.8)]),
        N("In this problem we circle all that round to 5.", "4.6 rounds up to 5. 5.4 rounds down to 5. 5.5 rounds to 6. 4.4 rounds to 4.",
          ["Round each number.", "Circle each one that rounds to 5."], "Frame: “___ rounds to 5.”",
          "Number line from 4 to 6 in tenths.", "Circling only 5.4. Response: “Numbers below 5 can round up to 5 too.”",
          tell="“Check every number. There can be more than 1.”", tools=[{"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6]}]),
        N("In this problem we cross a boundary.", "0.9 is closer to 1 than to 0. 99.8 is between 99 and 100, closer to 100.",
          ["0.9: between 0 and 1: round to 1.", "99.8: between 99 and 100: round to 100."], "Frame: “___ is between ___ and ___.”",
          "Line from 99 to 100 in tenths.", "Writing 99 or 90 for 99.8. Response: “What whole number comes after 99?”",
          tell="“The next whole number after 99 is 100.”", tools=[NL(99, 99.8)]),
        N("In this problem we round money.", "QR 3.60 is between QR 3 and QR 4. 6 tenths: closer to QR 4.", ["Find QR 3 and QR 4.", "3.6 is after 3.5.", "QR 4."],
          "Frame: “QR 3.60 rounds to QR ___.”", "Line from 3 to 4 in tenths.", "Writing QR 3. Response: “Is 3.6 after halfway?”",
          tell="“The nearest riyal is a whole number of riyals.”", tools=[NL(3, 3.6)]),
        N("In this problem we find numbers that round to 32.", "From 31.5 up to 32.4 all round to 32: 31.5 rounds up, 32.4 rounds down.",
          ["Halfway below 32 is 31.5.", "Halfway above 32 is 32.5 (that rounds to 33).", "Pick 2 numbers from 31.5 to 32.4."],
          "Frame: “___ rounds to 32.”", "Line from 31 to 33 in tenths; color the part that rounds to 32.", "Writing 32.5. Response: “32.5 is halfway: it rounds up to 33.”",
          tell="“Check your numbers on a line.”", tools=[{"k": "numberline", "from": 31, "to": 33, "step": 0.1, "decimals": 1, "labels": [31, 31.5, 32, 32.5, 33]}],
          reveals="Sees the range that rounds to a number."),
        N("In this problem we check Reem.", "3.5 is exactly halfway between 3 and 4. Halfway rounds up: 4.", ["3.5 is halfway.", "Halfway rounds up.", "Circle False."],
          "Frame: “3.5 is halfway, so it rounds up to 4.”", "Count the steps: 5 to 3 and 5 to 4.", "Circling True. Response: “What do we do at halfway?”",
          tell="“Halfway always rounds up.”", tools=[NL(3, 3.5)], reveals="Knows the halfway rule."),
    ],
    "exit": [
        N("In this problem we round 2 decimals.", "4.2 rounds to 4. 13.7 rounds to 14.", ["4.2: 2 tenths, down: 4.", "13.7: 7 tenths, up: 14."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 5 or 13. Note it.", reveals="Rounds both ways."),
        N("In this problem we round halfway.", "3.5 is halfway, so it rounds up to 4.", ["3.5 rounds to 4.", "Halfway rounds up."], "Read the question aloud.",
          "Read aloud.", "Writing 3. Note it.", reveals="Knows .5 rounds up."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, PV, DG, NL, MULT  # noqa: E402


def NLW(x):
    lo = int(x // 1)
    return NL(lo, lo + 1, 0.1, decimals=1, labels=[lo, lo + 0.5, lo + 1], marks=[x])


def rw(x, extra=None):
    """support card: round a number with 1 decimal place to the nearest whole number."""
    lo = int(x // 1)
    t = round((x - lo) * 10)
    to = lo + 1 if t >= 5 else lo
    where = "exactly halfway: halfway rounds up" if t == 5 else ("past halfway" if t > 5 else "before halfway")
    return S([f"Make a floor line from {lo} to {lo + 1} in tenths. Put a sticky note at {lo}.5.", f"Stand on {x}. It is {where}.", f"Walk to the nearer whole number: {to}."],
             [f"Draw the line. Mark {lo}, {lo}.5 and {lo + 1}.", f"Look at the tenths digit: {t}. {'5 or more rounds up.' if t >= 5 else 'Less than 5 rounds down.'}"],
             "“Find the 2 whole numbers. Which is nearer?”", [NLW(x)], extra)


def two(a, b):
    ra, rb = round(a + 1e-9), round(b + 1e-9)
    ra = int(a // 1) + (1 if round((a % 1) * 10) >= 5 else 0); rb = int(b // 1) + (1 if round((b % 1) * 10) >= 5 else 0)
    return S([f"Make a floor line for each number.", f"Stand on {a}: walk to the nearer whole number, {ra}.", f"Stand on {b}: walk to the nearer whole number, {rb}."],
             ["For each number write the 2 whole numbers on each side.", "Look at the tenths digit: 5 or more rounds up."], "“Look at the tenths digit.”", [NLW(a), NLW(b)])


done(L, warm=[
    wmul(9, 6),
    W("In this box we write 7 tenths as a decimal.", ["Tenths are the first place after the point.", "0 ones, 7 tenths.", "0.7."],
      "7 tenths is 0.7.", "Frame: “7 tenths is 0.___.”", "Shade 7 of 10 parts on a tenths strip.",
      "Writing 7.0 or 0.07. Response: “1 place after the point is tenths.”", [DG(7, grid=10)],
      S(["Fold a strip into 10 parts. Shade 7.", "7 tenths."], ["Draw an O t chart: 0, 7.", "Read: 0.7."], "“7 tenths is 0.7.”", [DG(7, grid=10)])),
    W("In this box we multiply 3 × 40.", ["3 × 4 = 12.", "40 is 4 tens: 3 × 4 tens = 12 tens.", "120."],
      "Use a fact you know: 3 × 4 tens = 12 tens.", "Frame: “3 × 4 tens is ___ tens.”", "Make 3 groups of 4 ten rods.",
      "Writing 12 or 1,200. Response: “3 × 4 TENS. How many is 12 tens?”", [MULT(4, 3), PV(120, ["H", "T", "O"])],
      S(["Make 3 groups of 4 ten rods.", "Count the rods: 12 tens = 120."], ["Draw 3 rows of 4 tens.", "12 tens is 120."], "“3 × 4 tens is 12 tens.”", [PV(120, ["H", "T", "O"])])),
    wsub(500, 236),
], sup={
    "prereq": [
        S(["Make a floor line from 30 to 40. Stand on 32.", "Walk to the nearer ten: 30."], ["Draw the line. Mark the halfway 35.", "32 is before halfway."], "“32 is nearer 30.”", [NL(30, 40, 1, labels=[30, 35, 40], marks=[32])]),
        rw(4.3),
        S(["Build 6.7 with 6 one counters and 7 tenth counters.", "Count the tenth counters: 7."], ["Write 6.7 in an O t chart.", "The 7 is in the tenths."], "“The tenths digit in 6.7 is 7.”", [PV("6.7", ["O", "t"])]),
    ],
    "ido": [rw(6.7), rw(3.2), rw(9.5)],
    "wedo": [rw(4.3), rw(7.4, "7.4 is between 7 and 8."), rw(8.2, "8.2 is between 8 and 9, not 7 and 8."), rw(21.8)],
    "youdo": [
        rw(2.4), rw(15.8), two(1.8, 4.2),
        S(["Make a floor line from 4 to 6. Put notes on 4.5 and 5.5.", "Stand on each number. Between the notes rounds to 5."], ["Draw the line. Shade from 4.5 up to 5.4.", "Circle the numbers in the shading."], "“From 4.5 up to 5.4 rounds to 5.”",
          [NL(4, 6, 0.1, decimals=1, labels=[4, 4.5, 5, 5.5, 6], marks=[4.6, 5.4, 5.5, 4.4])]),
        two(0.9, 99.8),
        S(["Make QR 3 and 60 dh with play money.", "Make a floor line from QR 3 to QR 4. 60 dh is past the halfway (50 dh)."], ["Draw the line in dirhams: 300 to 400. Mark 350 and 360.", "360 is past halfway: QR 4."], "“50 dh or more rounds up.”",
          [NL(3, 4, 0.1, decimals=1, labels=[3, 3.5, 4], marks=[3.6])]),
        S(["Make a floor line from 31 to 33. Put notes on 31.5 and 32.5.", "Any number from 31.5 up to 32.4 rounds to 32."], ["Draw the line. Shade from 31.5 to 32.4.", "Pick 2 marks in the shading."], "“From 31.5 up to 32.4 rounds to 32.”",
          [NL(31, 33, 0.1, decimals=1, labels=[31, 31.5, 32, 32.5, 33])]),
        rw(3.5, "Halfway rounds up: 4, not 3."),
    ],
    "exit": [two(4.2, 13.7), rw(3.5, "Halfway rounds up.")],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [3]}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "base10", "a": 500, "b": 236, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 500, "b": 236, "mode": "steps"}, {"k": "pvchart", "digits": 500}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}, {"k": "zoomline", "n": 32, "from": 30, "to": 40, "showHalf": True, "round": "1"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 32}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}, {"k": "zoomline", "n": 4.3, "from": 4, "to": 5, "showHalf": True, "round": "1"}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": [6, 7]}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.7, "show": "?", "answer": "6.7"}]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.7]}, {"k": "zoomline", "n": 6.7, "from": 6, "to": 7, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.2]}, {"k": "zoomline", "n": 3.2, "from": 3, "to": 4, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}, {"k": "zoomline", "n": 9.5, "from": 9, "to": 10, "showHalf": True, "round": "1"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}, {"k": "zoomline", "n": 4.3, "from": 4, "to": 5, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.4]}, {"k": "zoomline", "n": 7.4, "from": 7, "to": 8, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.2]}, {"k": "zoomline", "n": 8.2, "from": 8, "to": 9, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.8]}, {"k": "zoomline", "n": 21.8, "from": 21, "to": 22, "showHalf": True, "round": "1"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}, {"k": "zoomline", "n": 2.4, "from": 2, "to": 3, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}, {"k": "zoomline", "n": 15.8, "from": 15, "to": 16, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 1, "to": 2, "step": 0.1, "decimals": 1, "labels": [1, 1.5, 2], "marks": [1.8]}, {"k": "zoomline", "n": 1.8, "from": 1, "to": 2, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6]}, {"k": "zoomline", "n": 4.6, "from": 4, "to": 6, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 99, "to": 100, "step": 0.1, "decimals": 1, "labels": [99, 99.5, 100], "marks": [99.8]}, {"k": "zoomline", "n": 99.8, "from": 99, "to": 100, "showHalf": True, "round": "1"}, {"k": "decimalgrid", "grid": 10, "shaded": 9}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}, {"k": "zoomline", "n": 3.6, "from": 3, "to": 4, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 31, "to": 33, "step": 0.1, "decimals": 1, "labels": [31, 31.5, 32, 32.5, 33]}, {"k": "zoomline", "n": 32, "from": 31, "to": 33, "round": "1", "showHalf": True}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": "31.5"}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}, {"k": "zoomline", "n": 3.5, "from": 3, "to": 4, "showHalf": True, "round": "1"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.2]}, {"k": "zoomline", "n": 4.2, "from": 4, "to": 5, "showHalf": True, "round": "1"}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}, {"k": "zoomline", "n": 3.5, "from": 3, "to": 4, "showHalf": True, "round": "1"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "decimalgrid", "shaded": 7, "grid": 10}),
        ({"k": "base10", "a": 120, "op": "show", "cols": ["H", "T", "O"]}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 500, "b": 236, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 500}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}),
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}),
        ({"k": "pvchart", "digits": "6.7", "cols": ["O", "t"]}, {"k": "pvchart", "cols": ["O", "t"], "digits": [6, 7]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.7]}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "decimals": 1, "labels": [6, 6.5, 7], "marks": [6.7]}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.2]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.2]}),
        ({"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}, {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "decimals": 1, "labels": [9, 9.5, 10], "marks": [9.5]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.3]}),
        ({"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.4]}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": [7, 7.5, 8], "marks": [7.4]}),
        ({"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.2]}, {"k": "numberline", "from": 8, "to": 9, "step": 0.1, "decimals": 1, "labels": [8, 8.5, 9], "marks": [8.2]}),
        ({"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.8]}, {"k": "numberline", "from": 21, "to": 22, "step": 0.1, "decimals": 1, "labels": [21, 21.5, 22], "marks": [21.8]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": [2, 2.5, 3], "marks": [2.4]}),
        ({"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}, {"k": "numberline", "from": 15, "to": 16, "step": 0.1, "decimals": 1, "labels": [15, 15.5, 16], "marks": [15.8]}),
        ({"k": "numberline", "from": 1, "to": 2, "step": 0.1, "decimals": 1, "labels": [1, 1.5, 2], "marks": [1.8]}, {"k": "zoomline", "n": 1.8, "from": 1, "to": 2, "showHalf": True, "round": "1"}),
        ({"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6]}, {"k": "numberline", "from": 4, "to": 6, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5, 5.5, 6]}),
        ({"k": "numberline", "from": 99, "to": 100, "step": 0.1, "decimals": 1, "labels": [99, 99.5, 100], "marks": [99.8]}, {"k": "zoomline", "n": 99.8, "from": 99, "to": 100, "showHalf": True, "round": "1"}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.6]}),
        ({"k": "numberline", "from": 31, "to": 33, "step": 0.1, "decimals": 1, "labels": [31, 31.5, 32, 32.5, 33]}, {"k": "numberline", "from": 31, "to": 33, "step": 0.1, "decimals": 1, "labels": [31, 31.5, 32, 32.5, 33]}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": [4, 4.5, 5], "marks": [4.2]}, {"k": "zoomline", "n": 4.2, "from": 4, "to": 5, "showHalf": True, "round": "1"}),
        ({"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": [3, 3.5, 4], "marks": [3.5]}),
    ],
})
