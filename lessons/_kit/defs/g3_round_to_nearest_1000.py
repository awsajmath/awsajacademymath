"""G3 · Round to the nearest 1,000.
Sources: WRM Y4 Autumn Block 1 Step 16 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Model first: a big rounding number line in 100s with the
halfway mark (…500) in red (rline, defs/_g3_rounding.py), then the Th | H | T | O chart: “look in the hundreds column”.
Wording: the thousand before / the next thousand (never “round up / round down”, WR warning)."""
import svg
from lessons import BOX, yes_no, choices, coins_svg
from defs._g3_rounding import rline
from defs._g3_place_value import pv4, write, fmt
from defs._g4_fractions_b import fbars, R
from defs._cc_b5 import guide, finish5, warm_note
from defs._wk14g3 import Q, learn_note2, frame, NLT, PVT, pvbig


def RF(n):
    return frame(f'between {BOX} and {BOX}') + frame(f'It rounds to {BOX}')


def RS(n):
    return frame(f'It rounds to {BOX}')


def RN(n):
    return frame(f'{fmt(n)} rounds to {BOX}')


def line(v, boxes=False, wide=True):
    lo = v // 1000 * 1000
    if boxes:
        return rline(lo, lo + 1000, 10, value=v, end_boxes=True, labels=[lo + 500], W=760 if wide else 480, fs=22 if wide else 28)
    if wide:
        return write(rline(lo, lo + 1000, 10, value=v, labels="all", W=760))
    return write(rline(lo, lo + 1000, 10, value=v, labels=[lo, lo + 500, lo + 1000], W=440, fs=30, show_half_word=False))


L = dict(
    id="G3_Round_to_the_nearest_1000", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "countingstick", "flat"],
    grade="Grade 3",
    title="Round to the nearest 1,000",
    ican="I can round a number to the nearest 1,000.",
    ccss="3.NBT.A.1, 4.NBT.A.3",
    wrm="WRM Year 4 · Autumn Block 1 · Step 16",
    student_intro="In this lesson we will round 4-digit numbers to the nearest 1,000.",
    warm4=[
        dict(q='<p class="big">8 × 4 =</p>', a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Count the shaded quarters.<div class="vis">{fbars([R(4, 7, nb=2, lab=None)], unit=150, h=50, label=False)}</div>'
               + frame(f'{BOX} quarters'), a="7 quarters (7/4)",
             slide="Count the shaded quarters: ___ quarters", strand="Fractions", when="last month", calc=False),
        dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 25, 10], grade="Grade 3")}</div>' + frame(f'QR {BOX}'),
             a="QR 1.10", slide="Find the total: 0.50, 0.25, 0.25, 0.10. QR ___", strand="Money", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(3, 45, r=70)}</div>' + frame(f'{BOX} : {BOX}'), a="3:45",
             slide="Write the time: ___ : ___", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count in 1,000s.' + frame(f'2,000, {BOX}, 4,000'), a="3,000",
             slide="Count in 1,000s: 2,000, ___, 4,000"),
        dict(q='Write the next thousand after 4,823.' + frame(BOX), a="5,000", slide="4,823 is between 4,000 and ___"),
        dict(q='Round 672 to the nearest 100.' + frame(BOX), a="700", slide="Round 672 to the nearest 100."),
    ],
    intro=dict(
        vocab=[("multiple of 1,000", "ends in 000"), ("between", "the two thousands either side"), ("closer", "fewer jumps away")],
        svg=rline(2000, 3000, 10, labels="all"),
        rule="Find the two thousands. Halfway is …500. Hundreds digit 0 to 4: the thousand before. 5 to 9: the next thousand.",
        stem="___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 1,000 is ___.",
    ),
    ido=[
        dict(prompt="Round 2,400 to the nearest 1,000.", svg=line(2400, wide=False),
             work=frame(f'between {BOX} and {BOX}') + RS(2400),
             a="2,400 is between 2,000 and 3,000. It is closer to 2,000. 2,400 rounds to 2,000."),
        dict(prompt="Round 4,351. Look in the hundreds column.", svg=pvbig(4, 3, 5, 1),
             work=frame(f'hundreds digit: {BOX}') + RS(4351), a="The hundreds digit is 3. 4,351 rounds to 4,000."),
    ],
    wedo=[
        dict(prompt="Round 5,550. Write the two thousands.", svg=line(5550, boxes=True, wide=False),
             work=frame(f'5,550 rounds to {BOX}'), a="5,550 is between 5,000 and 6,000. It rounds to 6,000."),
        dict(prompt="Round 1,602. Look in the hundreds column.", svg=pvbig(1, 6, 0, 2),
             work=frame(f'hundreds digit: {BOX}') + RS(1602), a="The hundreds digit is 6. 1,602 rounds to 2,000."),
        dict(prompt="Round 7,500 to the nearest 1,000.", work=choices(["7,000", "8,000"]) + RS(7500),
             a="8,000 (halfway goes to the next thousand)"),
        dict(prompt="Tiny says 6,432 rounded to the nearest 1,000 is 5,432. Is Tiny correct?", work=yes_no() + RS(6432),
             a="No. 5,432 does not end in 000. 6,432 is between 6,000 and 7,000: it rounds to 6,000."),
    ],
    youdo=[
        dict(stars=1, prompt="Round 2,700 to the nearest 1,000.", svg=line(2700, wide=False), work=RS(2700), a="3,000"),
        dict(stars=1, prompt="Round 8,200 to the nearest 1,000.", svg=line(8200, wide=False), work=RS(8200), a="8,000"),
        dict(stars=1, prompt="Round 7,450 to the nearest 1,000.", svg=line(7450, wide=False), work=RS(7450), a="7,000"),
        dict(stars=2, prompt="1. Write the number. 2. Round it to the nearest 1,000.", svg=pvbig(1, 5, 7, 3),
             work=frame(f'The number is {BOX}') + frame(f'It rounds to {BOX}'), a="1,573 · 2,000"),
        dict(stars=2, prompt="Round each number to the nearest 1,000.", work=RN(3500) + RN(749) + RN(2260), a="4,000 · 1,000 · 2,000"),
        dict(stars=2, prompt="Circle the numbers that round to 4,000.", work=choices(["3,300", "3,850", "4,230", "4,800"]),
             a="3,850 and 4,230"),
        dict(stars=3, prompt="Explain why 7,800 rounds to 8,000.", svg=line(7800, wide=False),
             work=frame(f'7,800 is {BOX} from 8,000.') + frame(f'7,800 is {BOX} from 7,000.'),
             a="200 from 8,000 and 800 from 7,000. It is closer to 8,000."),
        dict(stars=3, prompt="Round 755 to the nearest 10, 100 and 1,000.",
             work=frame(f'nearest 10: {BOX}') + frame(f'nearest 100: {BOX}') + frame(f'nearest 1,000: {BOX}'),
             a="760 · 800 · 1,000"),
    ],
    exit=[
        dict(prompt="Round 5,300 to the nearest 1,000.",
             work=frame(f'between {BOX} and {BOX}') + RS(5300),
             a="5,300 is between 5,000 and 6,000. It is closer to 5,000. 5,300 rounds to 5,000."),
        dict(prompt="Round 2,904 to the nearest 10, 100 and 1,000.",
             work=frame(f'10: {BOX}') + frame(f'100: {BOX}') + frame(f'1,000: {BOX}'),
             a="2,900 · 2,900 · 3,000"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 16 · Round to the nearest 1,000"
L["guide_url"] = "https://drive.google.com/file/d/12wgFieiBu6W1ag0zyx1fcJkcNsYTgrqj/view"
STRANDS = ["multiply facts", "fractions", "money", "time"]
L["guide"] = guide(
    one="A number rounds to the nearer multiple of 1,000: find the two thousands on a number line, or look in the hundreds column: “___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 1,000 is ___.”",
    dnm="the answer always ends in 000. For the nearest 1,000 look in the HUNDREDS column, not the thousands. Halfway (…500) goes to the next thousand.",
    model="A number line in 100s with the two thousands and the halfway mark (…500) in red; then the Th | H | T | O chart.",
    avoid="Starting with the digit rule (line first). “Round up / round down”: say “the thousand before” and “the next thousand” (WR: 6,432 → 5,432).",
    strands=STRANDS,
    checks=["Count in 1,000s: 3,000 and 5,000.", "4,823 is between 4,000 and 5,000.", "672 rounds to 700 (nearest 100)."],
    gate="if students cannot name the two thousands a number is between, stay here. Run the WR TA pre-teach (counting stick in 1,000s, before and after 4,823).",
    vocab=[("multiple of 1,000", "ends in 000"), ("between", "the two thousands either side"), ("closer", "fewer jumps away")],
    words=["“Which two thousands is it between?”", "“Halfway is 500 along. Before or after halfway?”",
           "“For the nearest 1,000, which column do we look in?”", "“Hundreds digit 0 to 4: the thousand before. 5 to 9: the next thousand.”"],
    routine="Read it, find the two thousands, place it on the line (or read the hundreds digit), say the stem, write it.",
    route=["2,400 on the line: count the jumps of 100 each way. Before halfway, so 2,000.",
           "4,351 in the chart: “look in the hundreds column”: 3, so 4,000.", "We Do: fade to the hundreds digit rule (1,602 → 2,000)."],
    ido_watch=["<b>Looks at the thousands digit:</b> “For the nearest 1,000, look in the hundreds.” Point to it.",
               "<b>Rounds to the nearest 100 by habit (2,400 → 2,400):</b> “Does it end in 000?”"],
    talk="Partner A names the two thousands and points to the closer one; partner B says the stem; swap.",
    wedo_watch=["<b>Tiny (6,432 → 5,432):</b> “Which two thousands? 6,000 and 7,000.”",
                "<b>7,500 → 7,000:</b> “Halfway goes to the next thousand.”"],
    stuck="Give the line with only the two thousands and halfway. Forced choice: “5,000 or 6,000?” before “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. Number lines in 100s and a Th | H | T | O chart on the tables.",
    skip="Protect: two thousands, the line, the closer one, then the hundreds digit. Leave the ★★★ problems until the method is secure.",
    exits=["5,300 → 5,000 with the full stem. Shows: the whole method.",
           "2,904 → 2,900 · 2,900 · 3,000. Shows: keeps 10, 100 and 1,000 apart."],
    show="“Round 3,960 to the nearest 1,000. Prove it on a line.” (4,000: 40 to 4,000, 960 to 3,000.)",
    stems="“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 1,000 is ___.” “The hundreds digit is ___, so ___.”",
    support="A 0 to 10,000 counting stick, number lines in 100s, a Th | H | T | O chart with counters.",
)
L["warm_guide"] = warm_note(STRANDS, "Give a multiplication chart for box 1, fraction strips for box 2, play coins for box 3 and a clock for box 4.")
L["learn_guide"] = learn_note2(
    ["multiple of 1,000", "between", "closer"], "Round to the nearer multiple of 1,000. Halfway (…500) goes to the next thousand. The answer ends in 000.",
    "“Which two thousands is it between? Which one is closer?”",
    "“___ is between ___ and ___. It is closer to ___. ___ rounded to the nearest 1,000 is ___.”",
    "Model on the line first, not a rule. Keep the line visible while students say the stem.",
    "Rounding to the nearest 100 by habit. Response: “Nearest 1,000: the answer ends in 000.”",
    ["round", "thousand", "between", "closer", "halfway"])

finish5(L, {
    "prereq": [
        Q("In this problem we count in 1,000s.", "Count on 1,000 each time.", ["Read 1,000, 2,000.", "Count on 1,000: 3,000.", "Count on again: 5,000."],
          "“Count in 1,000s with me.”", "“After 2,000 comes ___.”",
          "Choral count with a clap on each 1,000.", "Count along a counting stick in 1,000s.",
          "Writing 2,001 or 2,100. Response: “Count on 1 thousand, not 1 or 100.”",
          [{"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all"}], words=["thousand"],
          stuck="Gate: run the TA pre-teach (counting stick in 1,000s) before the lesson."),
        Q("In this problem we find the next thousand after 4,823.", "Name the two thousands either side.", ["Look at the thousands digit: 4.", "The thousand before is 4,000.", "The next thousand is 5,000."],
          "“Which thousand comes after 4,823?”", "“4,823 is between 4,000 and ___.”",
          "Point to 4,000 and 5,000 on a line.", "Show 4,823 on a counting stick in 1,000s.",
          "Writing 4,900. Response: “A thousand ends in 000.”", [NLT(4000, 5000, 4823)], words=["between", "thousand"]),
        Q("In this problem we round 672 to the nearest 100.", "Same idea as today, one place smaller.", ["Find the two hundreds: 600 and 700.", "Halfway is 650.", "672 is after halfway: 700."],
          "“Which two hundreds? Before or after 650?”", "“672 rounds to ___.”",
          "Point to the two hundreds, then the arrow.", "Use a 600 to 700 line in 10s.",
          "Writing 670 (nearest 10). Response: “Nearest 100: it ends in 00.”", [NLT(600, 700, 672, step=10)], words=["round", "hundred"]),
    ],
    "ido": [
        Q("In this problem we round 2,400 to the nearest 1,000.", "2,400 is 4 jumps from 2,000 and 6 jumps from 3,000.",
          ["Find the two thousands: 2,000 and 3,000.", "Find halfway: 2,500.", "2,400 is before halfway.", "Say: “2,400 rounds to 2,000.”"],
          "“Count the jumps of 100 back and on.”", "“2,400 is closer to 2,000.”",
          "Point to 2,000, 3,000, then the arrow; choral echo.", "Hop a finger along the jumps of 100.",
          "Answering 2,400. Response: “Nearest 1,000: the answer ends in 000.”", [NLT(2000, 3000, 2400)], words=["round", "closer"]),
        Q("In this problem we round 4,351 with a place value chart.", "For the nearest 1,000, look in the hundreds column.",
          ["Read the number: 4,351.", "Find the two thousands: 4,000 and 5,000.", "Look in the hundreds column: 3.", "0 to 4: the thousand before, 4,000."],
          "“When we round to the nearest 1,000, we look in the hundreds column.”", "“The hundreds digit is 3, so it rounds to 4,000.”",
          "Point to the hundreds heading, then say “hundreds”.", "Cover the tens and ones columns with a card.",
          "Looking at the thousands (4) or ones. Response: “Nearest 1,000: look in the hundreds.”",
          [PVT(4351), NLT(4000, 5000, 4351)], words=["hundreds", "column"]),
    ],
    "wedo": [
        Q("In this problem we round 5,550 to the nearest 1,000.", "5,550 is just past halfway: 6,000.",
          ["Write the two thousands: 5,000 and 6,000.", "Halfway is 5,500.", "5,550 is after halfway.", "Write 6,000."],
          "“Is 5,550 before or after the red line?”", "“5,550 rounds to ___.”",
          "Partners point to the red halfway line together.", "Forced choice: “5,000 or 6,000?”",
          "Writing 5,000 (only 50 past halfway). Response: “After halfway is closer to 6,000.”",
          [NLT(5000, 6000, 5550)], words=["halfway", "round"]),
        Q("In this problem we round 1,602 with a place value chart.", "Hundreds digit 6: the next thousand.",
          ["Read the number: 1,602.", "Look in the hundreds column: 6.", "5 to 9: the next thousand.", "Write 2,000."],
          "“Which column do we look in?”", "“The hundreds digit is 6, so it rounds to 2,000.”",
          "Choral: “hundreds column”.", "Cover the tens and ones columns with a card.",
          "Seeing no tens and stopping. Response: “Look in the hundreds: 6.”", [PVT(1602), NLT(1000, 2000, 1602)], words=["hundreds", "column"]),
        Q("In this problem we round 7,500 to the nearest 1,000.", "Halfway goes to the next thousand.",
          ["Find the two thousands: 7,000 and 8,000.", "7,500 is exactly halfway.", "Halfway goes to the next thousand: 8,000."],
          "“7,500 is on the red line. Where does halfway go?”", "“7,500 rounds to ___.”",
          "Point to the red line and say “halfway”.", "Hundreds digit 5: the next thousand.",
          "Writing 7,000. Response: “Halfway goes to the next thousand.”", [NLT(7000, 8000, 7500)], words=["halfway", "thousand"]),
        Q("In this problem we check Tiny. Tiny says 6,432 rounds to 5,432.", "The answer is a multiple of 1,000.",
          ["Does 5,432 end in 000? No.", "Find the two thousands: 6,000 and 7,000.", "Hundreds digit 4: the thousand before.", "Circle No. Write 6,000."],
          "“Does Tiny's answer end in 000?”", "“Tiny is not correct. 6,432 rounds to 6,000.”",
          "Thumbs up or down, then the frame.", "Show 6,432 on a 6,000 to 7,000 line.",
          "Agreeing with Tiny. Response: “Which two thousands? 6,000 and 7,000.”", [NLT(6000, 7000, 6432), PVT(6432)], words=["multiple", "thousand"]),
    ],
    "youdo": [
        Q("In this problem we round 2,700 to the nearest 1,000.", "★ After halfway: the next thousand.", ["Find 2,700 on the line.", "Is it before or after 2,500?", "Write 3,000."],
          "“Before or after halfway?”", "“2,700 rounds to ___.”", "Point to the closer end.", "Count the jumps each way.",
          "Writing 2,000. Response: “Count the jumps: 3 to 3,000.”", [NLT(2000, 3000, 2700)], words=["round", "closer"],
          tell="“Look at the red halfway line first.”"),
        Q("In this problem we round 8,200 to the nearest 1,000.", "★ Before halfway: the thousand before.", ["Find 8,200 on the line.", "Is it before or after 8,500?", "Write 8,000."],
          "“Which thousand is closer?”", "“8,200 rounds to ___.”", "Point to the closer end.", "Count the jumps each way.",
          "Writing 8,200. Response: “The answer ends in 000.”", [NLT(8000, 9000, 8200)], words=["round", "closer"],
          tell="“Your answer must end in 000.”"),
        Q("In this problem we round 7,450 to the nearest 1,000.", "★ Close to halfway, but before it.", ["Find 7,450 on the line.", "7,450 is before 7,500.", "Write 7,000."],
          "“Is 7,450 before or after 7,500?”", "“7,450 rounds to ___.”", "Point to 7,500, then the arrow.", "Hundreds digit 4: the thousand before.",
          "Writing 8,000 (it looks near halfway). Response: “Before halfway: the thousand before.”", [NLT(7000, 8000, 7450)], words=["halfway"],
          tell="“Check the hundreds digit: is it 4 or 5?”"),
        Q("In this problem we read the counters, then round the number.", "★★ Read the number first, then round.",
          ["Count each column: 1, 5, 7, 3.", "Write 1,573.", "Hundreds digit 5: the next thousand.", "Write 2,000."],
          "“Read the chart column by column.”", "“The number is ___. It rounds to ___.”", "Point to each column and name it.", "Build the number with counters first.",
          "Miscounting a column. Response: “Count each column again, then write the digit.”", [PVT(1573), NLT(1000, 2000, 1573)], words=["hundreds", "column"],
          tell="“Write the number first. Then look in the hundreds.”"),
        Q("In this problem we round 3,500, 749 and 2,260.", "★★ Find the two thousands for each number.",
          ["Find the two thousands for each number.", "Look in the hundreds column.", "Write 4,000, 1,000 and 2,000."],
          "“749: which two thousands?”", "“749 is between 0 and 1,000.”", "Read each number aloud first.", "Use a line in 100s for each.",
          "749 → 700 (nearest 100). Response: “Nearest 1,000: 0 or 1,000?”", [NLT(3000, 4000, 3500), NLT(0, 1000, 749), NLT(2000, 3000, 2260)],
          words=["round", "thousand"], tell="“749 is less than 1,000. It can still round to 1,000.”"),
        Q("In this problem we find the numbers that round to 4,000.", "★★ Round each number, then circle.",
          ["Round each number to the nearest 1,000.", "Which ones give 4,000?", "Circle 3,850 and 4,230."],
          "“Round each one. Is it 4,000?”", "“___ rounds to 4,000.”", "Read each number aloud.", "Place each on a 3,000 to 5,000 line.",
          "Circling only numbers with a 4 thousands digit. Response: “3,850 is closer to 4,000.”",
          [{"k": "numberline", "from": 3000, "to": 5000, "step": 100, "labels": [3000, 3500, 4000, 4500, 5000], "marks": [3300, 3850, 4230, 4800]}],
          words=["round", "thousand"], tell="“Numbers that start with 3 can round to 4,000.”"),
        Q("In this problem we explain why 7,800 rounds to 8,000.", "★★★ Compare the distances to each thousand.",
          ["Count back to 7,000: 800.", "Count on to 8,000: 200.", "200 is less, so 8,000 is closer."],
          "“How far to 7,000? How far to 8,000?”", "“7,800 is 200 from 8,000, so it is closer to 8,000.”",
          "Frame: “It is closer to ___ because ___.”", "Count the jumps of 100 on the line.",
          "Writing 800 from 8,000. Response: “Count the jumps on to 8,000: 2.”", [NLT(7000, 8000, 7800)], words=["closer"],
          tell="“Count the jumps of 100 each way.”", reveals="Explains rounding with distance."),
        Q("In this problem we round 755 to the nearest 10, 100 and 1,000.", "★★★ One number, three answers.",
          ["Nearest 10: look at the ones: 760.", "Nearest 100: look at the tens: 800.", "Nearest 1,000: look at the hundreds: 1,000."],
          "“Which place are we rounding to?”", "“755 rounded to the nearest 10 is ___.”", "Point to the place before each answer.", "Do one line at a time.",
          "Writing 800 every time. Response: “Nearest 10 ends in 0. Which tens?”", [NLT(750, 760, 755, step=1), NLT(700, 800, 755, step=10), NLT(0, 1000, 755)],
          words=["round", "nearest"], tell="“Read the place each time: 10, 100 or 1,000.”", reveals="Keeps the three places apart."),
    ],
    "exit": [
        Q("In this problem we round 5,300 to the nearest 1,000.", "The full method with the stem.",
          ["Find the two thousands.", "Which one is closer?", "Write the stem."],
          "“Use all three sentences.”", "“5,300 is between ___ and ___.”", "Read the frames aloud.", "Allow a 5,000 to 6,000 line.",
          "Writing 5,000 and 6,000 the wrong way round. Response: “Which is closer?”", [NLT(5000, 6000, 5300)], words=["between", "closer"],
          reveals="Uses the full method and stem: 5,000."),
        Q("In this problem we round 2,904 to the nearest 10, 100 and 1,000.", "Keep the three places apart.",
          ["Nearest 10: 2,900.", "Nearest 100: 2,900.", "Nearest 1,000: 3,000."],
          "“Which place each time?”", "“2,904 rounded to the nearest 1,000 is ___.”", "Read the three labels aloud.", "One answer at a time.",
          "Writing 2,910 for the nearest 10. Response: “Ones digit 4: the 10 before.”", [NLT(2900, 3000, 2904, step=10), NLT(2000, 3000, 2904)], words=["round", "nearest"],
          reveals="Keeps 10, 100 and 1,000 apart: 2,900, 2,900, 3,000."),
    ],
})
