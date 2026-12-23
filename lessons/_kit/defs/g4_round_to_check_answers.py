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
    Wm(big("538 + 274 ="), "812", "538 + 274 = ___", "Add", "earlier grade", calc=True),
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
        dict(prompt="The actual answer is 12,091. Is it reasonable? Circle Yes or No.",
             svg=rl(12000, 13000, 12091, w=300, fs=30),
             work=yes_no() + fr("12,091 is close to {B}."), a="Yes. 12,091 is close to 12,000.",
             notes="ASK: “Is 12,091 close to our estimate of 12,000?” Point to the arrow: very close. SAY: “The actual answer is close to my estimate, so it is reasonable.”"),
        dict(prompt="Round to the nearest 100 this time. Which estimate is closer to 12,091?",
             work=frs("4,600 + 7,500 = {B}") + mc(["12,000", "12,100"]), a="12,100 (4,600 + 7,500). It is closer to 12,091.",
             notes="SAY: “4,616 to the nearest 100 is 4,600. 7,475 is 7,500.” 4,600 + 7,500 = 12,100. ASK: “Which is closer to 12,091?” 12,100. “Rounding to 100 is closer. Rounding to 1,000 is easier.”"),
    ],
    wedo=[
        dict(prompt="1. Estimate 2,937 + 1,870. Round to the nearest 1,000. 2. Find the actual answer. 3. Check that it is close.",
             work=True, a="3,000 + 2,000 = 5,000. 2,937 + 1,870 = 4,807. 4,807 is close to 5,000: reasonable.",
             notes="Partner A rounds and estimates: 3,000 + 2,000 = 5,000. Partner B adds in columns: 4,807. Together: “4,807 is close to 5,000, so it is reasonable.”"),
        dict(prompt="Mo says 31,207 + 6,529 = 96,497. Estimate. Circle Yes or No.",
             work=fr("31,000 + 7,000 = {B}") + yes_no(), a="31,000 + 7,000 = 38,000. No: 96,497 is far too big. (Actual 37,736.)",
             notes="ASK: “Round 31,207 to the nearest 1,000? 6,529 to the nearest 1,000?” 31,000 + 7,000 = 38,000. “Is 96,497 close to 38,000? No. Mo made a mistake.”"),
        dict(prompt="7,000 − 5,000 = 2,000. So 2,000 is a good estimate for 7,151 − 5,957. Circle True or False.",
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
        dict(stars=1, prompt="Round to the nearest 1,000. Circle the estimate for 6,489 + 3,320.",
             work=mc(["8,000", "9,000", "10,000", "11,000"]), a="b) 9,000 (6,000 + 3,000)"),
        dict(stars=2, prompt="Circle True or False. Round to the nearest 1,000.",
             work=tf_line("4,821 + 3,109 is about 8,000"), a="True. 5,000 + 3,000 = 8,000. (Actual 7,930.)"),
        dict(stars=2, prompt="Amna says 6,821 + 1,245 = 18,066. Estimate. Circle Yes or No.",
             work=fr("7,000 + 1,000 = {B}") + yes_no(), a="7,000 + 1,000 = 8,000. No: 18,066 is much too big. (Actual 8,066.)"),
        dict(stars=2, prompt="1. Find 2,348 + 3,519. 2. Estimate to check. Round to the nearest 1,000.",
             work=True, a="2,348 + 3,519 = 5,867. Estimate 2,000 + 4,000 = 6,000. Close: reasonable."),
        dict(stars=3, prompt="Class A has about 30 children. Class B has about 40. Both are rounded to the nearest 10. "
                             "A bus has 75 seats. Can all the children fit for sure? Circle Yes or No. Explain.",
             work=yes_no() + because("I know because", 2), a="No. Class A could have 34 and class B 44: 34 + 44 = 78, more than 75."),
        dict(stars=3, prompt="2,348 + 4,336 = 6,684. Dhiyab estimates 2,000 + 4,000. Wafa estimates 2,300 + 4,300. Circle whose estimate is closer.",
             work=fr("Dhiyab: {B}") + fr("Wafa: {B}") + f'<p class="frame">{pick("Dhiyab", "Wafa")}</p>',
             a="Dhiyab 6,000. Wafa 6,600. Wafa is closer: rounding to the nearest 100 is more accurate."),
    ],
    exit=[
        dict(wide=True, prompt="Estimate 6,789 + 2,870. Round to the nearest 1,000. The actual answer is 9,659. Is it reasonable?",
             work=fr("{B} + {B} = {B}") + yes_no(), a="7,000 + 3,000 = 10,000. Yes: 9,659 is close to 10,000."),
        dict(wide=True, prompt="Mo says 5,312 + 3,875 = 4,187. Estimate. Circle Yes or No.",
             work=fr("{B} + {B} = {B}") + yes_no(), a="5,000 + 4,000 = 9,000. No. (Actual 9,187.)"),
    ],
)
L["student_intro"] = "In this lesson we will round numbers to estimate. Then we check if the real answer is close."
finish_warm(L, WARM4, "Multiplication chart for boxes 1 and 2; base 10 for box 3; clock for box 4.")

# ---------- Guide D (Y5 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 4 · Round to check answers"
L["guide_url"] = "https://drive.google.com/file/d/1kKOSBHftuSwbId0P6UC_VDlDVqNrUhfk/view"
L["guide"] = guide(
    one="Round each number to a sensible 10, 100 or 1,000, add or subtract to get an estimate, then compare the actual answer with it: “___ rounded to the nearest ___ is ___. The estimate is ___.”",
    dnm="the estimate is not the answer. Round first, estimate, then check the real answer is close (reasonable).",
    model="A number line from one multiple to the next with the number marked: which multiple is nearer?",
    avoid="Writing = for a rounded total (say “about”). The words “significant figures”. Rounding to a random place.",
    strands=["multiply (fluency)", "multiples (last week)", "add (earlier grade)", "time (last term)"],
    checks=["Round 3,845 to the nearest 1,000: 4,000.", "Round 3,845 to the nearest 100: 3,800.", "5,000 + 7,000 = 12,000 in your head."],
    gate="if a student cannot place a number between two multiples and pick the nearer one, stop. Reteach rounding on a number line (instructional assistant pre-teach: 440,000 between 400,000 and 500,000).",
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
    show="Mo: 31,207 + 6,529 = 96,497. “Estimate it. Is it reasonable?” (31,000 + 7,000 = 38,000: far too big; actual 37,736.)",
    stems="“___ rounded to the nearest ___ is ___.” “The estimate is ___.” “The actual answer is close to my estimate, so it is reasonable.”",
    support="Number lines (blank and labeled), place value chart, grid paper for column work.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: round, estimate, reasonable.",
                      point="We round to make the numbers easy, so we can work out an estimate in our head. A close estimate tells us the real answer makes sense.",
                      ell="Pre-teach 3 words with the number line: round (point to the nearer multiple), estimate (“about”), reasonable (thumbs up: close).",
                      student="“4,616 rounded to the nearest 1,000 is 5,000. The estimate is 12,000.” Choral, partner, alone.",
                      tier2="Number line on the desk for every rounding. Round to 1,000 before 100.")

NOTES = {
    "prereq": [
        N("In this problem we round 3,845 to the nearest 1,000.", "3,845 is between 3,000 and 4,000. It is past halfway (3,500), so it is nearer 4,000.",
          ["Find the two thousands: 3,000 and 4,000.", "Halfway is 3,500.", "3,845 is past halfway.", "Write 4,000."],
          "Frame: “3,845 is nearer ___.”", "Number line with 3,500 marked in red.",
          "Writing 3,000 (looks at the 3). Response: “Is the arrow nearer 3,000 or 4,000?”", tools=[NL(3000, 4000, 100)],
          stuck="Gate: if rounding on a line is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we round 3,845 to the nearest 100.", "3,845 is between 3,800 and 3,900. 45 is less than 50, so it is nearer 3,800.",
          ["Find the two hundreds: 3,800 and 3,900.", "Halfway is 3,850.", "3,845 is before halfway.", "Write 3,800."],
          "Frame: “3,845 is nearer ___.”", "Number line from 3,800 to 3,900, every 10 marked.",
          "Writing 3,900. Response: “Where is halfway? Is 3,845 past it?”", tools=[NL(3800, 3900, 10)]),
        N("In this problem we add thousands in our head.", "5 thousands + 7 thousands = 12 thousands.",
          ["5 + 7 = 12.", "12 thousands = 12,000."],
          "Frame: “5 thousand and 7 thousand is ___ thousand.”", "Place value counters: 5 and 7 thousands.",
          "Writing 1,200. Response: “How many thousands? Write 12 thousands.”", tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "12,000"}]),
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
        N("In this problem we check Mo's answer.", "An estimate catches a big mistake: 38,000 is far from 96,497.",
          ["31,207 → 31,000.", "6,529 → 7,000.", "31,000 + 7,000 = 38,000.", "96,497 is not close: Mo is wrong."],
          "Frame: “Mo is not correct because ___.”", "Number line 0 to 100,000: mark 38,000 and 96,497.",
          "Saying yes because the digits look right. Response: “Is 96,497 close to 38,000?”", tools=[COL("+", 31207, 6529)]),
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
        N("In this problem we choose the estimate to the nearest 1,000.", "★ 6,489 → 6,000 and 3,320 → 3,000, so about 9,000.",
          "1. Round 6,489: 6,000. 2. Round 3,320: 3,000. 3. 6,000 + 3,000 = 9,000. 4. Circle b).",
          "Read each choice aloud.", "Number lines; forced choice between 9,000 and 10,000.",
          "Circling 10,000 (6,489 → 7,000). Response: “Is 6,489 past halfway, 6,500?”", tell="“Estimate first. Then find it in the list.”",
          tools=[NL(6000, 7000, 100), NL(3000, 4000, 100)]),
        N("In this problem we check if an estimate is true.", "★★ 4,821 → 5,000 and 3,109 → 3,000: 8,000, so it is true.",
          "1. Round 4,821: 5,000. 2. Round 3,109: 3,000. 3. 5,000 + 3,000 = 8,000. 4. Circle True.",
          "Teach “about” = close to.", "Number lines for each number.",
          "Circling False because 4,821 + 3,109 is not exactly 8,000. Response: “About means close.”", tell="“About means an estimate.”",
          tools=[NL(4000, 5000, 100)]),
        N("In this problem we check Amna's answer.", "★★ The estimate is 8,000, so 18,066 is not reasonable.",
          "1. 6,821 → 7,000. 2. 1,245 → 1,000. 3. 7,000 + 1,000 = 8,000. 4. 18,066 is not close: No.",
          "Frame: “Amna is not correct because ___.”", "Mark 8,000 and 18,066 on a number line.",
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
          "1. Dhiyab: 6,000. 2. Wafa: 6,600. 3. 6,684 is closer to 6,600. 4. Circle Wafa.",
          "Frame: “___ is closer because ___.”", "Mark 6,000, 6,600 and 6,684 on one number line.",
          "Choosing Dhiyab because the numbers are rounder. Response: “Which is closer to 6,684?”",
          tell="“Find both estimates first.”", tools=[NL(6000, 7000, 100)], reveals="Judges accuracy. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we estimate and check 9,659.", "7,000 + 3,000 = 10,000; 9,659 is close.",
          ["Round 6,789: 7,000.", "Round 2,870: 3,000.", "7,000 + 3,000 = 10,000.", "9,659 is close: Yes."],
          "Read it aloud once.", "Allow a number line.", "Writing 9,000 (rounds both down). Note it for tomorrow's warm-up.", tools=[NL(6000, 7000, 100), NL(2000, 3000, 100)],
          reveals="Rounds, estimates and compares."),
        N("In this problem we check Mo's answer.", "5,000 + 4,000 = 9,000, so 4,187 is wrong.",
          ["Round 5,312: 5,000.", "Round 3,875: 4,000.", "5,000 + 4,000 = 9,000.", "4,187 is not close: No."],
          "Read it aloud once.", "Allow a number line.", "Saying yes. Note who does not compare.", tools=[NL(5000, 6000, 100), NL(3000, 4000, 100)],
          reveals="Uses an estimate to catch a mistake."),
    ],
}

# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def NM(a, b, step, *marks):
    """a number line from a to b with the problem's numbers (and halfway) marked."""
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": "ends", "marks": list(marks)}


PV5 = lambda n: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": n}
SUP = {
    "prereq": [
        S(["Make a paper strip 3,000 to 4,000; fold it in half: 3,500.", "Put a counter at 3,845: past the fold.", "Slide it to the nearer end: 4,000."],
          ["Number line 3,000 to 4,000. Mark 3,500 and 3,845."], "“Past halfway: round up to 4,000.”", [NM(3000, 4000, 100, 3500, 3845)]),
        S(["Make a paper strip 3,800 to 3,900; fold it: 3,850.", "Put a counter at 3,845: before the fold.", "Slide it to the nearer end: 3,800."],
          ["Number line 3,800 to 3,900. Mark 3,850 and 3,845."], "“Before halfway: round down to 3,800.”", [NM(3800, 3900, 10, 3850, 3845)]),
        S(["Put 5 thousand counters and 7 thousand counters together.", "Count: 12 thousands. Exchange 10 for 1 ten thousand: 12,000."],
          ["Chart: 1 | 2 | 0 | 0 | 0."], "“5 + 7 = 12, so 5 thousand + 7 thousand = 12 thousand.”", [PV5("12,000")]),
    ],
    "ido": [
        S(["Put a counter at 4,616 on a 4,000 to 5,000 strip, and at 7,475 on a 7,000 to 8,000 strip.", "Slide each to the nearer end: 5,000 and 7,000.", "Add the ends: 12,000."],
          ["Two number lines with halfway marked.", "Write the rounded numbers, then add."], "“Round each number. Then add the easy numbers.”",
          [NM(4000, 5000, 100, 4500, 4616), NM(7000, 8000, 100, 7500, 7475)]),
        S(["Mark 12,000 (estimate) and 12,091 (actual) on one strip.", "They are very close together."], ["Number line 12,000 to 13,000: the 2 marks almost touch."],
          "“Close to the estimate: reasonable.”", [NM(12000, 13000, 100, 12000, 12091)]),
        S(["Round each number on 100s strips: 4,600 and 7,500.", "Add: 12,100.", "Mark 12,000, 12,091 and 12,100 on one strip."],
          ["Number line 12,000 to 12,200. 12,091 is next to 12,100."], "“Rounding to 100 changes the numbers less, so it is closer.”",
          [NM(12000, 12200, 10, 12000, 12091, 12100)]),
    ],
    "wedo": [
        S(["Round on strips: 3,000 and 2,000. Estimate 5,000.", "Build 2,937 + 1,870 with base 10 and exchange: 4,807.", "Mark 4,807 and 5,000: close."],
          ["Column method on grid paper.", "Number line 4,000 to 6,000 with 4,807 and 5,000."], "“Estimate first. Then check the real answer is close.”",
          [COL("+", 2937, 1870), NM(4000, 6000, 100, 4807, 5000)]),
        S(["Round: 31,000 and 7,000. Estimate 38,000.", "Mark 38,000 and 96,497 on a 0 to 100,000 strip: far apart."],
          ["Number line 0 to 100,000 in 10,000s. Mark both."], "“96,497 is far from 38,000. Mo made a mistake.”",
          [NM(0, 100000, 10000, 38000, 96497), COL("+", 31207, 6529)]),
        S(["Put a counter at 5,957 on a 5,000 to 6,000 strip: almost at 6,000.", "7,000 − 6,000 = 1,000, not 2,000."],
          ["Number line 5,000 to 6,000. Mark 5,500 and 5,957."], "“5,957 rounds to 6,000.”", [NM(5000, 6000, 100, 5500, 5957)]),
        S(["Use thousand counters for each rounded amount: A 4 and 12, B 6 and 9, C 2 and 15.", "Count each shop's thousands: 16, 15, 17."],
          ["Bar graph of the 3 estimates: 16,000, 15,000, 17,000."], "“Round each amount, then add each shop.”",
          [{"k": "barchart", "cats": ["Shop A", "Shop B", "Shop C"], "vals": [16000, 15000, 17000], "step": 2000, "title": "Estimated totals (QR)"},
           NM(11000, 12000, 100, 11500, 11613)]),
    ],
    "youdo": [
        S(["Put counters at 3,912 and 2,104 on thousands strips.", "Slide each to the nearer end: 4,000 and 2,000. Add: 6,000."], ["Two number lines with halfway marked."],
          "“Round, then add.”", [NM(3000, 4000, 100, 3500, 3912), NM(2000, 3000, 100, 2500, 2104)]),
        S(["Put counters at 8,207 and 2,950 on thousands strips.", "Nearer ends: 8,000 and 3,000. Subtract: 5,000."], ["Two number lines with halfway marked."],
          "“Round, then subtract.”", [NM(8000, 9000, 100, 8500, 8207), NM(2000, 3000, 100, 2500, 2950)]),
        S(["Put counters at 6,489 and 3,320 on thousands strips.", "Nearer ends: 6,000 and 3,000. Add: 9,000."], ["Two number lines with halfway marked."],
          "“6,489 is just before halfway: 6,000.”", [NM(6000, 7000, 100, 6500, 6489), NM(3000, 4000, 100, 3500, 3320)]),
        S(["Round on strips: 5,000 and 3,000.", "5,000 + 3,000 = 8,000: about 8,000 is true."], ["Two number lines with halfway marked."],
          "“About means close, not exact.”", [NM(4000, 5000, 100, 4500, 4821), NM(3000, 4000, 100, 3500, 3109)]),
        S(["Round on strips: 7,000 and 1,000. Estimate 8,000.", "Mark 8,000 and 18,066 on a 0 to 20,000 strip: far apart."], ["Number line 0 to 20,000 in 1,000s."],
          "“18,066 is not close to 8,000.”", [NM(0, 20000, 1000, 8000, 18066), COL("+", 6821, 1245)]),
        S(["Build 2,348 + 3,519 with base 10: 5,867.", "Round: 2,000 + 4,000 = 6,000.", "Mark both: close."], ["Column method on grid paper. Number line 5,000 to 7,000."],
          "“The estimate checks the column answer.”", [COL("+", 2348, 3519), NM(5000, 7000, 100, 5867, 6000)]),
        S(["Make 34 cubes and 44 cubes: both still round to 30 and 40.", "Join them: 78 cubes. More than 75 seats."],
          ["Number lines 25 to 35 and 35 to 45: the biggest numbers are 34 and 44."], "“Rounded numbers hide the real numbers. Check the biggest.”",
          [{"k": "numberline", "from": 25, "to": 45, "step": 1, "labels": [25, 30, 35, 40, 45], "marks": [34, 44]},
           {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 44], "unit": "children", "answer": 78}]),
        S(["Mark 6,000, 6,600 and 6,684 on a 6,000 to 7,000 strip.", "6,600 is much nearer 6,684."], ["Number line 6,000 to 7,000 with the 3 marks."],
          "“Rounding to 100 is closer.”", [NM(6000, 7000, 100, 6000, 6600, 6684)]),
    ],
    "exit": [
        S(["Round on strips: 7,000 and 3,000. Estimate 10,000.", "Mark 9,659 and 10,000: close."], ["Number line 9,000 to 11,000 with both marked."],
          "“Close to the estimate: reasonable.”", [NM(6000, 7000, 100, 6500, 6789), NM(9000, 11000, 100, 9659, 10000)]),
        S(["Round on strips: 5,000 and 4,000. Estimate 9,000.", "Mark 4,187 and 9,000: far apart."], ["Number line 0 to 10,000 in 1,000s."],
          "“4,187 is far from 9,000. Mo is wrong.”", [NM(3000, 4000, 100, 3500, 3875), NM(0, 10000, 1000, 4187, 9000)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)
done(L)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Find column 9 on the chart.", "Go down to row 6.", "Write 54."],
       point="9 × 6 is 9 groups of 6. 10 groups of 6 are 60; take away 6: 54.", ell="Frame: “9 times 6 is 54.”",
       tier2="Use 10 × 6 = 60, then take away 6.", watch="Writing 56 or 45. Response: “Count 9 groups of 6.”",
       tools=[{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
       support=S(["Make 10 rows of 6 counters: 60.", "Take 1 row away: 54."], ["Draw a 9 by 6 array. Split after 5 rows: 30 + 24."],
                 "“9 sixes is 10 sixes take away 6.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the multiples of 3.", steps=["Count in 3s: 3, 6, 9, 12, 15, 18, 21, 24.", "12 and 21 are in the count.", "Circle 12 and 21."],
       point="A multiple of 3 is in the 3 times table: it makes equal groups of 3 with none left.", ell="Frame: “12 is a multiple of 3 because 4 × 3 = 12.”",
       tier2="Shade the 3s on a 100 square.", watch="Circling 14 or 25. Response: “Count in 3s. Do you say 14?”",
       tools=[{"k": "hundred", "multiples": 3, "window": [1, 30]}],
       support=S(["Make 12 counters into groups of 3: none left.", "Try 14: 2 left over."], ["Shade the 3s on a 100 square up to 30."],
                 "“Groups of 3 with none left: a multiple of 3.”", [{"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}])),
    gd(intro="In this box we add 538 + 274.", steps=["Ones: 8 + 4 = 12. Exchange 10 ones for 1 ten.", "Tens: 3 + 7 + 1 = 11. Exchange 10 tens for 1 hundred.", "Hundreds: 5 + 2 + 1 = 8. Write 812."],
       point="When a place has 10 or more, we exchange 10 of them for 1 in the next place.", ell="Frame: “538 + 274 = 812.”",
       tier2="Build both numbers with base 10 and exchange.", watch="Writing 7,112 (no exchange). Response: “One digit in each place.”",
       tools=[COL("+", 538, 274)],
       support=S(["Build 538 and 274 with base 10.", "Ones: 12. Exchange 10 ones for 1 ten.", "Tens: 11. Exchange 10 tens for 1 hundred. Count: 812."],
                 ["Column method: ones under ones. Write the exchanged 1s small under the line."], "“10 in a place: exchange.”", [COL("+", 538, 274)])),
    gd(intro="In this box we find the time 15 minutes after 3:50.", steps=["3:50 + 10 minutes is 4:00.", "5 more minutes: 4:05.", "Write 4:05."],
       point="Jump to the next o'clock first: 10 minutes. Then the 5 minutes left: 4:05.", ell="Frame: “15 minutes after 3:50 is 4:05.”",
       tier2="Move the minute hand on a clock in 5s.", watch="Writing 3:65. Response: “60 minutes make 1 hour.”",
       tools=[{"k": "clock", "time": "3:50", "to": "4:05"}],
       support=S(["Set a clock to 3:50.", "Turn the minute hand 10 minutes: 4:00. Then 5 more: 4:05."], ["Time line 3:50, 4:00, 4:05. Jumps: 10 and 5."],
                 "“Jump to the o'clock, then on.”", [{"k": "clock", "time": "3:50", "to": "4:05"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "multchart", "col": 3}, {"k": "countingstick", "step": 3}],
        [{"k": "column", "op": "+", "a": "538", "b": "274", "mode": "steps"}, {"k": "base10", "a": 538, "b": 274, "op": "+"}, {"k": "pvchart", "digits": "538"}],
        [{"k": "clock", "time": "3:50", "to": "4:05"}, {"k": "timeline", "start": "3:50", "end": "4:05", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": [3000, 4000]}, {"k": "pvchart", "digits": 3500}],
        [{"k": "numberline", "from": 3800, "to": 3900, "step": 10, "labels": [3800, 3900]}, {"k": "pvchart", "digits": 3850}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "12,000"}, {"k": "numberline", "from": 5000, "to": 12000, "open": True, "jumps": [[5000, 12000, "+7000"]]}, {"k": "column", "op": "+", "a": "5,000", "b": "7,000"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 5000]}, {"k": "pvchart", "digits": 4500}, {"k": "column", "op": "+", "a": "4,616", "b": "7,475"}],
        [{"k": "numberline", "from": 12000, "to": 13000, "step": 100, "labels": [12000, 13000]}, {"k": "pvchart", "digits": 12091}, {"k": "estimateline", "from": 12000, "to": 13000, "n": "?", "at": 12091, "half": True, "ticks": "all"}],
        [{"k": "numberline", "from": 12000, "to": 12200, "step": 10, "labels": [12000, 12200]}, {"k": "pvchart", "digits": 12000}, {"k": "estimateline", "from": 12000, "to": 12200, "n": "?", "at": 12100, "half": True, "ticks": "all"}],
    ],
    "wedo": [
        [{"k": "column", "op": "+", "a": "2937", "b": "1870", "mode": "steps"}, {"k": "pvchart", "digits": 4807}, {"k": "numberline", "from": 4000, "to": 6000, "step": 100, "labels": "ends", "marks": [4807, 5000]}],
        [{"k": "column", "op": "+", "a": "31207", "b": "6529", "mode": "steps"}, {"k": "pvchart", "digits": 96497}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "ends", "marks": [38000, 96497]}],
        [{"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": [5000, 6000]}, {"k": "pvchart", "digits": "7,000"}, {"k": "column", "op": "-", "a": "7,000", "b": "5,000"}],
        [{"k": "numberline", "from": 11000, "to": 12000, "step": 100, "labels": [11000, 12000]}, {"k": "pvchart", "digits": 11500}, {"k": "estimateline", "from": 11000, "to": 12000, "n": "?", "at": 11613, "half": True, "ticks": "all"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": [3000, 4000]}, {"k": "pvchart", "digits": 3500}, {"k": "column", "op": "+", "a": "3,912", "b": "2,104"}],
        [{"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": [2000, 3000]}, {"k": "pvchart", "digits": 8500}, {"k": "column", "op": "-", "a": "8,207", "b": "2,950"}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 7000]}, {"k": "pvchart", "digits": "6,489"}, {"k": "column", "op": "+", "a": "6,489", "b": "3,320"}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 5000]}, {"k": "pvchart", "digits": 4500}],
        [{"k": "column", "op": "+", "a": "6821", "b": "1245", "mode": "steps"}, {"k": "pvchart", "digits": 18066}, {"k": "numberline", "from": 0, "to": 20000, "step": 1000, "labels": "ends", "marks": [8000, 18066]}],
        [{"k": "column", "op": "+", "a": "2348", "b": "3519", "mode": "manual"}, {"k": "pvchart", "digits": 5867}, {"k": "numberline", "from": 5000, "to": 7000, "step": 100, "labels": "ends", "marks": [5867, 6000]}],
        [{"k": "numberline", "from": 25, "to": 45, "step": 1, "labels": [25, 45]}, {"k": "pvchart", "digits": 34}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 44], "unit": "children", "answer": 78}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 7000]}, {"k": "pvchart", "digits": 6000}, {"k": "column", "op": "+", "a": "2,348", "b": "4,336"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 7000]}, {"k": "pvchart", "digits": 6500}, {"k": "column", "op": "+", "a": "6,789", "b": "2,870"}],
        [{"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": [5000, 6000]}, {"k": "pvchart", "digits": "5,312"}, {"k": "column", "op": "+", "a": "5,312", "b": "3,875"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ([{"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], {"k": "hundred", "multiples": 3, "window": [1, 30]}),
        ([{"k": "base10", "a": 538, "b": 274, "op": "+"}, {"k": "pvchart", "digits": "538"}], {"k": "numberline", "from": 538, "to": 812, "open": True, "jumps": [[538, 812, "+274"]]}),
        ({"k": "clock", "time": "3:50", "to": "4:05"}, [{"k": "timeline", "start": "3:50", "end": "4:05", "ticks": 5}, {"k": "clock", "time": "3:50", "to": "4:05"}]),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 3500}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3845]}),
        ({"k": "pvchart", "digits": 3850}, {"k": "numberline", "from": 3800, "to": 3900, "step": 10, "labels": "ends", "marks": [3850, 3845]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "12,000"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "12,000"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 4500}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4500, 4616]}),
        ({"k": "numberline", "from": 12000, "to": 13000, "step": 100, "labels": "ends", "marks": [12000, 12091]}, {"k": "numberline", "from": 12000, "to": 13000, "step": 100, "labels": "ends", "marks": [12000, 12091]}),
        ({"k": "numberline", "from": 12000, "to": 12200, "step": 10, "labels": "ends", "marks": [12000, 12091, 12100]}, {"k": "numberline", "from": 12000, "to": 12200, "step": 10, "labels": "ends", "marks": [12000, 12091, 12100]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 2937, "b": 1870, "op": "+"}, {"k": "pvchart", "digits": 4807}], {"k": "numberline", "from": 4000, "to": 6000, "step": 100, "labels": "ends", "marks": [4807, 5000]}),
        ({"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "ends", "marks": [38000, 96497]}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "ends", "marks": [38000, 96497]}),
        ({"k": "pvchart", "digits": "7,000"}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5500, 5957]}),
        ({"k": "pvchart", "digits": 11500}, {"k": "barchart", "cats": ["Shop A", "Shop B", "Shop C"], "vals": [16000, 15000, 17000], "step": 2000, "title": "Estimated totals (QR)"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 3500}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3912]}),
        ({"k": "pvchart", "digits": 8500}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8500, 8207]}),
        ({"k": "pvchart", "digits": "6,489"}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6500, 6489]}),
        ({"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4500, 4821]}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4500, 4821]}),
        ({"k": "numberline", "from": 0, "to": 20000, "step": 1000, "labels": "ends", "marks": [8000, 18066]}, {"k": "numberline", "from": 0, "to": 20000, "step": 1000, "labels": "ends", "marks": [8000, 18066]}),
        ([{"k": "base10", "a": 2348, "b": 3519, "op": "+"}, {"k": "pvchart", "digits": 5867}], {"k": "numberline", "from": 5000, "to": 7000, "step": 100, "labels": "ends", "marks": [5867, 6000]}),
        ({"k": "numberline", "from": 25, "to": 45, "step": 1, "labels": [25, 30, 35, 40, 45], "marks": [34, 44]}, {"k": "numberline", "from": 25, "to": 45, "step": 1, "labels": [25, 30, 35, 40, 45], "marks": [34, 44]}),
        ({"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6000, 6600, 6684]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6000, 6600, 6684]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6500, 6789]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6500, 6789]}),
        ({"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3875]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3500, 3875]}),
    ],
})
# ---- end best tools ----
