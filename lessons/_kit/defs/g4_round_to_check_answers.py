"""G4 · Round to check answers.
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 4 teaching slides, worksheet, answers, true or false,
TA pre-teach and TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: number lines
from one multiple to the next with an arrow at the number (round to the nearer one), and plain data tables.
Money is Qatari riyals (QR). Year build yb31 (24 Nov): new design from the start (4-box spaced warm-up, notes with
intro / steps / tools, landscape boxes, multi-step problems with grid paper, CCSS test formats)."""
import svg
from lessons import BOX, yes_no, lines
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, choices, Wm, mc, tf_line, TF, because,
                        table_svg, done, NL, COL, rline)


def rl(lo, hi, val, w=400, fs=26):
    """a rounding number line from one multiple to the next, the number marked with an arrow."""
    return rline(lo, hi, val, w=w, fs=fs)


def two_lines(a, b):
    return svg.stack(rl(*a), rl(*b), gap=8)


WARM4 = [
    Wm(big("9 × 6 ="), "54", "9 × 6 = ___", "Multiply", "fluency", calc=True),
    Wm(f'Circle all the multiples of 3.{mc(["12", "14", "21", "25"], letters=False)}', "12 and 21",
       "Circle all the multiples of 3: 12, 14, 21, 25.", "Multiples", "last week"),
    Wm(big("4,616 + 2,375 ="), "6,991", "4,616 + 2,375 = ___", "Add", "last month", calc=True),
    Wm(f'What time is 15 minutes after 3:50?{big("{B}")}', "4:05", "What time is 15 minutes after 3:50?", "Time", "last term"),
]

L = dict(
    id="G4_Round_to_check_answers", warm_h=30, check_h=46,
    tools=["numberline", "column", "grid", "pvchart"],
    grade="Grade 4",
    title="Round to check answers",
    ican="I can round numbers to estimate an answer, then check that the real answer is close.",
    ccss="4.NBT.A.3, 4.NBT.B.4",
    wrm="WRM Year 5 · Autumn Block 2 · Step 4",
    prereq=[
        dict(q=f'Round 3,845 to the nearest 1,000.{vis(rl(3000, 4000, 3845, w=240, fs=34))}{big("{B}")}', a="4,000",
             slide="Round 3,845 to the nearest 1,000."),
        dict(q=f'Round 3,845 to the nearest 100.{vis(rl(3800, 3900, 3845, w=240, fs=34))}{big("{B}")}', a="3,800",
             slide="Round 3,845 to the nearest 100."),
        dict(q=f'Circle the answer. 5,000 + 7,000{mc(["1,200", "12,000", "120,000"])}', a="b) 12,000", slide="5,000 + 7,000 = 1,200, 12,000 or 120,000?"),
    ],
    intro=dict(
        vocab=[("round", "go to the nearest 10, 100 or 1,000"), ("estimate", "a close answer, not exact"),
               ("reasonable", "close to the estimate, so it makes sense")],
        svg=two_lines((4000, 5000, 4616), (7000, 8000, 7475)),
        rule="Round each number. Add or subtract the rounded numbers: that is the estimate. Is the real answer close to it?",
        stem="___ rounded to the nearest ___ is ___. The estimate is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Estimate 4,616 + 7,475. Round to the nearest 1,000.",
             svg=two_lines((4000, 5000, 4616), (7000, 8000, 7475)),
             work=frs("4,616 → {B}", "7,475 → {B}", "{B} + {B} = {B}"), a="4,616 → 5,000. 7,475 → 7,000. 5,000 + 7,000 = 12,000.",
             notes="DO: Point to each arrow. SAY: “4,616 is between 4,000 and 5,000. It is past halfway, so 5,000.” “7,475 is before halfway, so 7,000.” Write 5,000 + 7,000 = 12,000. “The estimate is 12,000.”"),
        dict(prompt="The actual answer is 12,091. Is it reasonable?",
             svg=rl(12000, 13000, 12091, w=300, fs=30),
             work=yes_no() + fr("12,091 is close to {B}."), a="Yes. 12,091 is close to 12,000.",
             notes="ASK: “Is 12,091 close to our estimate of 12,000?” Point to the arrow: very close. SAY: “The actual answer is close to my estimate, so it is reasonable.”"),
        dict(prompt="Round to the nearest 100 this time. Which estimate is closer to 12,091?",
             work=frs("4,600 + 7,500 = {B}") + mc(["12,000", "12,100"]), a="12,100 (4,600 + 7,500). It is closer to 12,091.",
             notes="SAY: “4,616 to the nearest 100 is 4,600. 7,475 is 7,500.” 4,600 + 7,500 = 12,100. ASK: “Which is closer to 12,091?” 12,100. “Rounding to 100 is closer. Rounding to 1,000 is easier.”"),
    ],
    wedo=[
        dict(prompt="1. Estimate 2,937 + 1,870. Round to the nearest 1,000. 2. Find the actual answer. 3. Is it close?",
             work=True, a="3,000 + 2,000 = 5,000. 2,937 + 1,870 = 4,807. 4,807 is close to 5,000: reasonable.",
             notes="Partner A rounds and estimates: 3,000 + 2,000 = 5,000. Partner B adds in columns: 4,807. Together: “4,807 is close to 5,000, so it is reasonable.”"),
        dict(prompt="Mo says 31,207 + 6,529 = 96,497. Estimate. Is Mo correct?",
             work=fr("30,000 + 7,000 = {B}") + yes_no(), a="30,000 + 7,000 = 37,000. No: 96,497 is far too big. (Actual 37,736.)",
             notes="ASK: “Round 31,207 to the nearest 10,000? 6,529 to the nearest 1,000?” 30,000 + 7,000 = 37,000. “Is 96,497 close to 37,000? No. Mo made a mistake.”"),
        dict(prompt="7,000 − 5,000 = 2,000. So 2,000 is a good estimate for 7,151 − 5,957. Is it true or false?",
             work=TF + fr("7,000 − {B} = {B}"), a="False. 5,957 rounds to 6,000. 7,000 − 6,000 = 1,000. (Actual 1,194.)",
             notes="ASK: “Round 5,957 to the nearest 1,000.” 6,000, not 5,000. “7,000 − 6,000 = 1,000. So 2,000 is not a good estimate: false.”"),
        dict(prompt="Estimate each shop's total. Round to the nearest 1,000. Which shop made the most money?",
             svg=table_svg(["", "Shop A", "Shop B", "Shop C"], [["Morning", "QR 4,000", "QR 6,231", "QR 2,002"],
                                                               ["Afternoon", "QR 11,613", "QR 9,199", "QR 14,508"]],
                           cw=[150, 140, 140, 140], fs=22),
             work=True, a="A: 4,000 + 12,000 = 16,000. B: 6,000 + 9,000 = 15,000. C: 2,000 + 15,000 = 17,000. Shop C.",
             notes="Partners round each amount, then add each column. A: 16,000. B: 15,000. C: 17,000. “Shop C made the most money.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Estimate 3,912 + 2,104. Round to the nearest 1,000.",
             work=frs("3,912 → {B}", "2,104 → {B}", "Estimate: {B}"), a="4,000 + 2,000 = 6,000"),
        dict(stars=1, prompt="Estimate 8,207 − 2,950. Round to the nearest 1,000.",
             work=frs("8,207 → {B}", "2,950 → {B}", "Estimate: {B}"), a="8,000 − 3,000 = 5,000"),
        dict(stars=1, prompt="Which is the best estimate for 6,789 + 2,870? Circle.",
             work=mc(["8,000", "9,000", "10,000", "11,000"]), a="c) 10,000 (7,000 + 3,000)"),
        dict(stars=2, prompt="Is it true or false? Round to the nearest 1,000.",
             work=tf_line("4,821 + 3,109 is about 8,000"), a="True. 5,000 + 3,000 = 8,000. (Actual 7,930.)"),
        dict(stars=2, prompt="Annie says 6,821 + 1,245 = 18,066. Estimate. Is Annie correct?",
             work=fr("7,000 + 1,000 = {B}") + yes_no(), a="7,000 + 1,000 = 8,000. No: 18,066 is much too big. (Actual 8,066.)"),
        dict(stars=2, prompt="1. Find 2,348 + 3,519. 2. Estimate to check. Round to the nearest 1,000.",
             work=True, a="2,348 + 3,519 = 5,867. Estimate 2,000 + 4,000 = 6,000. Close: reasonable."),
        dict(stars=3, prompt="Class A has about 30 children. Class B has about 40. Both are rounded to the nearest 10. "
                             "A bus has 75 seats. Can all the children fit for sure? Explain.",
             work=yes_no() + because("I know because", 2), a="No. Class A could have 34 and class B 44: 34 + 44 = 78, more than 75."),
        dict(stars=3, prompt="2,348 + 4,336 = 6,684. Dexter estimates 2,000 + 4,000. Whitney estimates 2,300 + 4,300. Whose estimate is closer?",
             work=fr("Dexter: {B}") + fr("Whitney: {B}") + f'<p class="frame">{pick("Dexter", "Whitney")}</p>',
             a="Dexter 6,000. Whitney 6,600. Whitney is closer: rounding to the nearest 100 is more accurate."),
    ],
    exit=[
        dict(wide=True, prompt="Estimate 6,789 + 2,870. Round to the nearest 1,000. The actual answer is 9,659. Is it reasonable?",
             work=fr("{B} + {B} = {B}") + yes_no(), a="7,000 + 3,000 = 10,000. Yes: 9,659 is close to 10,000."),
        dict(wide=True, prompt="Mo says 5,312 + 3,875 = 4,187. Estimate. Is Mo correct?",
             work=fr("{B} + {B} = {B}") + yes_no(), a="5,000 + 4,000 = 9,000. No. (Actual 9,187.)"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers to estimate. Then we check if the real answer is close."
finish_warm(L, WARM4, "Multiplication chart for boxes 1 and 2; grid paper for box 3; clock for box 4.")

# ---------- Guide D (Y5 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 4 · Round to check answers"
L["guide_url"] = "https://drive.google.com/file/d/1kKOSBHftuSwbId0P6UC_VDlDVqNrUhfk/view"
L["guide"] = guide(
    one="Round each number to a sensible 10, 100 or 1,000, add or subtract to get an estimate, then compare the actual answer with it: “___ rounded to the nearest ___ is ___. The estimate is ___.”",
    dnm="the estimate is not the answer. Round first, estimate, then check the real answer is close (reasonable).",
    model="A number line from one multiple to the next with the number marked: which multiple is nearer?",
    avoid="Writing = for a rounded total (say “about”). The words “significant figures”. Rounding to a random place.",
    strands=["multiply (fluency)", "multiples (last week)", "add (last month)", "time (last term)"],
    checks=["Round 3,845 to the nearest 1,000: 4,000.", "Round 3,845 to the nearest 100: 3,800.", "5,000 + 7,000 = 12,000 in your head."],
    gate="if a student cannot place a number between two multiples and pick the nearer one, stop. Reteach rounding on a number line (TA pre-teach: 440,000 between 400,000 and 500,000).",
    vocab=[("round", "go to the nearest 10, 100 or 1,000"), ("estimate", "a close answer, not exact"), ("reasonable", "close to the estimate, so it makes sense")],
    words=["“Which two multiples is it between? Which is nearer?”", "“What is a sensible number to round to?”",
           "“Round each number first. What is the estimate?”", "“Is the actual answer close to your estimate?”"],
    routine="Read it → round each number on a line → estimate → work out (or read) the actual answer → compare: close or not?",
    route=["Round 4,616 and 7,475 to the nearest 1,000: 5,000 + 7,000 = 12,000.", "Compare: 12,091 is close, so it is reasonable.",
           "Round to the nearest 100: 12,100 is closer. 100 is more accurate; 1,000 is easier."],
    ido_watch=["<b>Rounds the wrong way (3,845 → 3,000):</b> “Which multiple is nearer? Look at the line.”",
               "<b>Reports the estimate as the answer:</b> “That is about right. Now find the real answer and compare.”"],
    talk="Partner A rounds and estimates. Partner B works out the actual answer. Together: “The actual answer is close to my estimate, so it is reasonable.”",
    wedo_watch=["<b>5,957 rounded to 5,000:</b> “Is 5,957 nearer 5,000 or 6,000?”", "<b>Forgets to compare:</b> “Is your answer close to your estimate?”"],
    stuck="Use friendly numbers first (30 + 40) to build “round, then add”, then go back to the real numbers.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and grid paper on the tables.",
    skip="Protect: round each number, estimate, compare. Leave the ★★★ “for sure” and “closer estimate” reasoning until the core routine is secure.",
    exits=["7,000 + 3,000 = 10,000, and 9,659 is close: rounds, estimates, compares.", "5,000 + 4,000 = 9,000, so 4,187 is wrong: uses an estimate to catch an error."],
    show="Mo: 31,207 + 6,529 = 96,497. “Estimate it. Is it reasonable?” (30,000 + 7,000 = 37,000: far too big; actual 37,736.)",
    stems="“___ rounded to the nearest ___ is ___.” “The estimate is ___.” “The actual answer is close to my estimate, so it is reasonable.”",
    support="Number lines (blank and labeled), place value chart, grid paper for column work.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, estimate, reasonable.",
                      point="We round to make the numbers easy, so we can work out an estimate in our head. A close estimate tells us the real answer makes sense.",
                      ell="Pre-teach 3 words with the number line: round (point to the nearer multiple), estimate (“about”), reasonable (thumbs up: close).",
                      student="“4,616 rounded to the nearest 1,000 is 5,000. The estimate is 12,000.” Choral, partner, alone.",
                      tier2="Number line on the desk for every rounding. Round to 1,000 before 100.")

attach(L, {
    "prereq": [
        N("In this problem we round 3,845 to the nearest 1,000.", "3,845 is between 3,000 and 4,000. It is past halfway (3,500), so it is nearer 4,000.",
          ["Find the two thousands: 3,000 and 4,000.", "Halfway is 3,500.", "3,845 is past halfway.", "Write 4,000."],
          "Frame: “3,845 is nearer ___.”", "Number line with 3,500 marked in red.",
          "Writing 3,000 (looks at the 3). Response: “Is the arrow nearer 3,000 or 4,000?”", tools=[NL(3000, 4000, 100)],
          stuck="Gate: if rounding on a line is not secure, run the TA pre-teach first."),
        N("In this problem we round 3,845 to the nearest 100.", "3,845 is between 3,800 and 3,900. 45 is less than 50, so it is nearer 3,800.",
          ["Find the two hundreds: 3,800 and 3,900.", "Halfway is 3,850.", "3,845 is before halfway.", "Write 3,800."],
          "Frame: “3,845 is nearer ___.”", "Number line from 3,800 to 3,900, every 10 marked.",
          "Writing 3,900. Response: “Where is halfway? Is 3,845 past it?”", tools=[NL(3800, 3900, 10)]),
        N("In this problem we add thousands in our head.", "5 thousands + 7 thousands = 12 thousands.",
          ["5 + 7 = 12.", "12 thousands = 12,000."],
          "Frame: “5 thousand and 7 thousand is ___ thousand.”", "Place value counters: 5 and 7 thousands.",
          "Writing 1,200. Response: “How many thousands? Write 12 thousands.”", tools=[{"k": "pvchart", "n": 12000}]),
    ],
    "ido": [
        N("In this problem we estimate 4,616 + 7,475.", "Rounded numbers are easy to add in our head, so the estimate comes fast.",
          ["4,616 is past halfway: 5,000.", "7,475 is before halfway: 7,000.", "5,000 + 7,000 = 12,000."],
          "Point to each arrow. Frame: “4,616 rounded to the nearest 1,000 is 5,000.”", "Number lines on the desk; cover the second line at first.",
          "Rounding both down (4,000 + 7,000). Response: “Is 4,616 past halfway?”", say="“The estimate is 12,000.”",
          student="“4,616 rounded to the nearest 1,000 is 5,000.”", tools=[NL(4000, 5000, 100), NL(7000, 8000, 100)]),
        N("In this problem we check the actual answer.", "12,091 is very close to 12,000, so the answer is reasonable.",
          ["Estimate: 12,000.", "Actual: 12,091.", "Close? Yes.", "It is reasonable."],
          "Teach “reasonable” = makes sense. Thumbs up for close.", "Show both numbers on one line: 12,000 and 12,091.",
          "Saying it is wrong because it is not exactly 12,000. Response: “An estimate is about. Is it close?”",
          student="“The actual answer is close to my estimate, so it is reasonable.”", tools=[NL(12000, 13000, 100)]),
        N("In this problem we round to the nearest 100.", "Rounding to 100 changes the numbers less, so the estimate is closer: 12,100.",
          ["4,616 → 4,600.", "7,475 → 7,500.", "4,600 + 7,500 = 12,100.", "12,100 is closer to 12,091."],
          "Frame: “___ is closer to 12,091.”", "Forced choice: “12,000 or 12,100?”",
          "Thinking 1,000 is always better. Response: “1,000 is easier. 100 is closer.”", tools=[NL(12000, 12200, 10)]),
    ],
    "wedo": [
        N("In this problem we estimate, then find the actual answer.", "Estimate first: if the column answer is not close, check it again.",
          ["Round: 3,000 + 2,000 = 5,000.", "Add in columns: 2,937 + 1,870 = 4,807.", "4,807 is close to 5,000: reasonable."],
          "Partners say the 3 steps aloud before writing.", "Grid paper with Th H T O over the columns.",
          "Adding 2,937 + 1,870 = 3,707 (no exchange). Response: “Is 3,707 close to 5,000? Check again.”", tools=[COL("+", 2937, 1870)]),
        N("In this problem we check Mo's answer.", "An estimate catches a big mistake: 37,000 is far from 96,497.",
          ["31,207 → 30,000.", "6,529 → 7,000.", "30,000 + 7,000 = 37,000.", "96,497 is not close: Mo is wrong."],
          "Frame: “Mo is not correct because ___.”", "Number line 0 to 100,000: mark 37,000 and 96,497.",
          "Saying yes because the digits look right. Response: “Is 96,497 close to 37,000?”", tools=[COL("+", 31207, 6529)]),
        N("In this problem we check a true or false sentence.", "5,957 rounds to 6,000, not 5,000, so the estimate is 1,000: false.",
          ["Round 7,151: 7,000.", "Round 5,957: 6,000.", "7,000 − 6,000 = 1,000.", "2,000 is not a good estimate: False."],
          "Frame: “It is false because 5,957 rounds to ___.”", "Number line from 5,000 to 6,000 with 5,957 marked.",
          "Circling True (5,957 → 5,000). Response: “Is 5,957 nearer 5,000 or 6,000?”", tools=[NL(5000, 6000, 100)]),
        N("In this problem 3 shops count their money.", "Round each amount, add each shop's estimate, then compare the totals.",
          ["A: 4,000 + 12,000 = 16,000.", "B: 6,000 + 9,000 = 15,000.", "C: 2,000 + 15,000 = 17,000.", "Shop C made the most."],
          "Read the table with a finger: shop, then morning, then afternoon.", "Cover two shops; do one shop at a time.",
          "Rounding 11,613 to 11,000. Response: “Nearer 11,000 or 12,000?”", tools=[NL(11000, 12000, 100)]),
    ],
    "youdo": [
        N("In this problem we estimate a sum.", "★ Round each number to the nearest 1,000, then add.",
          "1. 3,912 → 4,000. 2. 2,104 → 2,000. 3. 4,000 + 2,000 = 6,000.",
          "Frame: “3,912 rounded to the nearest 1,000 is ___.”", "Number lines for each number.",
          "Writing 3,000 for 3,912. Response: “Past halfway?”", tell="“Round first. Then add the rounded numbers.”", tools=[NL(3000, 4000, 100)]),
        N("In this problem we estimate a difference.", "★ Round each number to the nearest 1,000, then subtract.",
          "1. 8,207 → 8,000. 2. 2,950 → 3,000. 3. 8,000 − 3,000 = 5,000.",
          "Frame: “The estimate is ___.”", "Number lines for each number.",
          "Rounding 2,950 to 2,000. Response: “2,950 is past 2,500.”", tell="“Round both numbers first.”", tools=[NL(2000, 3000, 100)]),
        N("In this problem we choose the best estimate.", "★ 6,789 → 7,000 and 2,870 → 3,000, so about 10,000.",
          "1. Round 6,789: 7,000. 2. Round 2,870: 3,000. 3. 7,000 + 3,000 = 10,000. 4. Circle c).",
          "Read each choice aloud.", "Number lines; forced choice between 9,000 and 10,000.",
          "Circling 8,000 (6,000 + 2,000). Response: “Round to the nearer thousand.”", tell="“Estimate first. Then find it in the list.”",
          tools=[NL(6000, 7000, 100), NL(2000, 3000, 100)]),
        N("In this problem we check if an estimate is true.", "★★ 4,821 → 5,000 and 3,109 → 3,000: 8,000, so it is true.",
          "1. Round 4,821: 5,000. 2. Round 3,109: 3,000. 3. 5,000 + 3,000 = 8,000. 4. Circle True.",
          "Teach “about” = close to.", "Number lines for each number.",
          "Circling False because 4,821 + 3,109 is not exactly 8,000. Response: “About means close.”", tell="“About means an estimate.”",
          tools=[NL(4000, 5000, 100)]),
        N("In this problem we check Annie's answer.", "★★ The estimate is 8,000, so 18,066 is not reasonable.",
          "1. 6,821 → 7,000. 2. 1,245 → 1,000. 3. 7,000 + 1,000 = 8,000. 4. 18,066 is not close: No.",
          "Frame: “Annie is not correct because ___.”", "Mark 8,000 and 18,066 on a number line.",
          "Saying yes. Response: “Is 18,066 close to 8,000?”", tell="“Estimate first. Then compare.”", tools=[COL("+", 6821, 1245)]),
        N("In this problem we add, then check with an estimate.", "★★ Column answer 5,867; estimate 6,000. They are close, so it makes sense.",
          "1. Add in columns: 5,867. 2. Round: 2,000 + 4,000 = 6,000. 3. 5,867 is close to 6,000.",
          "Say the 2 steps aloud first.", "Grid paper with Th H T O over the columns.",
          "Rounding 3,519 to 3,000. Response: “Nearer 3,000 or 4,000?”", tell="“Use the grid. Line up the columns.”",
          tools=[COL("+", 2348, 3519, "manual")]),
        N("In this problem children ride a bus.", "★★★ Rounded numbers hide the real numbers: 34 + 44 = 78 is more than 75.",
          "1. 30 could be 25 to 34. 2. 40 could be 35 to 44. 3. Biggest: 34 + 44 = 78. 4. 78 is more than 75: No.",
          "Teach “for sure” = always, every time.", "Number lines 25 to 35 and 35 to 45.",
          "Saying yes because 30 + 40 = 70. Response: “What is the biggest number that rounds to 30?”",
          tell="“Think: what could the real numbers be?”", tools=[NL(25, 45, 1)], reveals="Reasons about rounding. Skip if overloaded."),
        N("In this problem we compare two estimates.", "★★★ Rounding to 100 is closer: 6,600 is closer to 6,684 than 6,000.",
          "1. Dexter: 6,000. 2. Whitney: 6,600. 3. 6,684 is closer to 6,600. 4. Circle Whitney.",
          "Frame: “___ is closer because ___.”", "Mark 6,000, 6,600 and 6,684 on one number line.",
          "Choosing Dexter because the numbers are rounder. Response: “Which is closer to 6,684?”",
          tell="“Find both estimates first.”", tools=[NL(6000, 7000, 100)], reveals="Judges accuracy. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we estimate and check 9,659.", "7,000 + 3,000 = 10,000; 9,659 is close.",
          ["Round 6,789: 7,000.", "Round 2,870: 3,000.", "7,000 + 3,000 = 10,000.", "9,659 is close: Yes."],
          "Read it aloud once.", "Allow a number line.", "Writing 9,000 (rounds both down). Note it for tomorrow's warm-up.",
          reveals="Rounds, estimates and compares."),
        N("In this problem we check Mo's answer.", "5,000 + 4,000 = 9,000, so 4,187 is wrong.",
          ["Round 5,312: 5,000.", "Round 3,875: 4,000.", "5,000 + 4,000 = 9,000.", "4,187 is not close: No."],
          "Read it aloud once.", "Allow a number line.", "Saying yes. Note who does not compare.",
          reveals="Uses an estimate to catch a mistake."),
    ],
})
done(L)
