"""Grade 1 · Numbers to 20.
Sources: WRM Y2 Autumn Block 1 (Place value) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Count, read, write and make every number to 20 as a numeral and a
word; a teen number is 1 ten and some ones (20 is 2 tens). Pictures are our own: number tracks, ten frames, base 10,
a 20-bead rekenrek, bundles of 10 straws, plain dirham coins. Test formats: column (vertical) + and −, multiple
choice, "circle all that apply", True / False with "Explain", a 2-step word problem with a working grid. Year build yb74."""
import svg
from defs._yb74 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, T, INK, RED
from defs._k_w09 import tfn, b10, trk, bundles
from defs._yb18 import dice
from defs._yb26 import colsum

TF20 = lambda n: {"k": "tenframe", "count": min(n, 10), "frames": 2, "count2": max(0, n - 10)}
REK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
TRK = lambda a, b, hide: {"k": "numbertrack", "from": a, "to": b, "hide": hide}
BUN = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}


def rek20(n, r=17, gap=3):
    """a 20-bead rekenrek: 2 rows of 10 (5 red, 5 white). The first n beads are pushed to the left (top row first)."""
    d = 2 * r + gap
    gapmid = 3 * d
    W = 20 * d + gapmid + 40
    H = 2 * d + 40
    b = (f'<rect x="4" y="4" width="14" height="{H - 8}" rx="4" fill="#b98a4a" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
         f'<rect x="{W - 18}" y="4" width="14" height="{H - 8}" rx="4" fill="#b98a4a" stroke="{INK}" stroke-width="1.6" data-cell="0"/>')
    for row in range(2):
        y = 22 + row * (d + 8) + r
        b += f'<line x1="18" y1="{y}" x2="{W - 18}" y2="{y}" stroke="#777" stroke-width="2.4"/>'
        left = max(0, min(10, n - row * 10))
        for i in range(10):
            col = RED if i < 5 else "white"
            if i < left:
                cx = 22 + r + i * d
            else:
                cx = W - 22 - r - (9 - i) * d
            b += f'<circle cx="{cx}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
    return svg._svg(W, H, b)


def mo_says(text, w=520, fs=26):
    """a plain speech bubble with a name."""
    lines = text.split("|")
    h = 26 + len(lines) * (fs + 8)
    b = f'<rect x="4" y="4" width="{w}" height="{h}" rx="22" fill="#eef6fd" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    for i, ln in enumerate(lines):
        b += T(4 + w / 2, 4 + 18 + fs + i * (fs + 8), ln, fs)
    return svg._svg(w + 8, h + 8, b)


WARM4 = [
    calc("4 + 3 =", "7", "Addition facts", "fluency"),
    Wm(wq("Count the counters.", nc(tfn(8, cell=80, per=1)), "{B}"), "8", "Count the counters on the ten frame.", "Counting", "last week"),
    Wm(wq("Write 1 more than 9.", trk([7, 8, 9, None], cell=74, h=64, fs=32)), "10", "7, 8, 9, ___", "1 more", "last month"),
    Wm(wq("Circle the greater number.", None, "6 &nbsp; &nbsp; 9"), "9", "Which is greater: 6 or 9?",
       "Compare numbers", "last term"),
]

L = dict(
    id="G1_Numbers_to_20", warm_h=30, check_h=46,
    tools=["tenframe", "rekenrek", "numbertrack", "bundles", "column"],
    grade="Grade 1",
    title="Numbers to 20",
    ican="I can read, write and make numbers to 20.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 1",
    prereq=[
        dict(q=wq("Write the missing numbers.", trk([5, 6, None, 8, None, 10], cell=70, h=62, fs=30)), a="7, 9", slide="5, 6, ___, 8, ___, 10"),
        dict(q=wq("Write the number after 14.", trk([13, 14, None], cell=74, h=64, fs=32)), a="15", slide="What number comes after 14?"),
        dict(q=wq("Read the word. Write the number.", None, "seven = {B}"), a="7", slide="seven = ___"),
    ],
    intro=dict(
        vocab=[("ten", "a group of 10"), ("ones", "the extra single ones"), ("numeral", "a number written with digits: 16")],
        svg=nc(tfn(16, cell=80, per=1)),
        rule="A teen number is 1 ten and some ones. 16 is 1 ten and 6 ones: sixteen.",
        stem="There is 1 ten and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="Complete the number track.", svg=trk([11, 12, None, 14, None, 16, 17, None, 19], cell=68, h=62, fs=30),
             a="13, 15, 18", notes="Count on by 1 from 11. 12, 13. 14, 15. 17, 18. Each number is 1 more."),
        dict(prompt="Write the number in numerals and in words.", svg=dice(6, s=70), work=frs("numeral {B}", "word {B}"), a="6, six",
             notes="Count the dots: 6. 6 in words is six. Six in numerals is 6."),
        dict(prompt="Count. Use the full ten frame first.", svg=nc(tfn(18, cell=80, per=1)), work=big("10 + {B} = {B}"),
             a="10 + 8 = 18", notes="The top frame is full: 10. Count on: 11, 12 ... 18. 1 ten and 8 ones is 18, eighteen."),
    ],
    wedo=[
        dict(prompt="Count the tens and the ones.", svg=nc(b10(17, s=48)), work=big("10 + {B} = {B}"), a="10 + 7 = 17"),
        dict(wide=True, prompt="What number is on the rekenrek? Circle the word.", svg=rek20(19), work=mc(["ninety", "nineteen", "nine"]), a="b) nineteen (19)"),
        dict(prompt="Omar has 1 bundle of 10 straws. Omar has 7 more straws. Maha says: “That is ten seven.” Circle True or False. Explain.",
             svg=nc(bundles(1, 7, s=1.8)), work=TF + fr("The number is {B}."), a="False. 1 ten and 7 ones is seventeen: 17."),
        dict(prompt="Add. Write the answer in the column.", svg=colsum(10, 4, "+"), a="14 (1 ten and 4 ones)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the number track.", svg=trk([None, 10, 11, None, None, 14, None], cell=74, h=64, fs=32),
             a="9, 12, 13, 15"),
        dict(stars=1, prompt="Count. Write the number. Use the full ten frame first.", svg=nc(tfn(13, cell=80, per=1)), work=big("{B}"), a="13"),
        dict(stars=1, prompt="Subtract. Write the answer in the column.", svg=colsum(16, 6, "−"), a="10 (take away the 6 ones: 1 ten is left)"),
        dict(stars=2, prompt="Count the tens and the ones.", svg=nc(b10(15, s=48)), work=big("10 + {B} = {B}"), a="10 + 5 = 15"),
        dict(stars=2, prompt="Circle all the ways to show 14.", work=choices(["1 ten and 4 ones", "fourteen", "41", "10 + 4"]),
             a="1 ten and 4 ones, fourteen, 10 + 4"),
        dict(stars=2, prompt="Rami has 1 full ten frame. Rami has 2 more counters. What is Rami's number?",
             work=fr("Rami's number is {B}."), a="12"),
        dict(stars=3, prompt="Jaber makes a number with 2 tens. Jaber says: “That is 2.” Circle True or False. Explain.", svg=nc(b10(20, s=48)),
             work=TF + fr("The number is {B}."), a="False. Each rod is 1 ten. 2 tens is 20."),
        dict(stars=3, prompt="Fatima has 10 riyals. Fatima gets 5 riyals. Then Fatima gets 3 riyals. How many riyals does Fatima have now?",
             work=fr("{B} riyals"), a="18 riyals (10 + 5 = 15; 15 + 3 = 18)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Count. Use the full ten frame first.", svg=nc(tfn(11, cell=80, per=1)), work=big("10 + {B} = {B}"),
             a="10 + 1 = 11"),
        dict(wide=True, prompt="Write the numbers in numerals.", work=frs("fifteen = {B}", "eighteen = {B}"), a="15; 18"),
    ],
)
L["student_intro"] = "In this lesson we will read, write and make numbers to 20. A teen number is 1 ten and some ones."
finish_warm(L, WARM4, "Give fingers for box 1, a ten frame with counters for box 2, a number track for box 3 and 2 cube towers for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 1 · Numbers to 20"
L["guide_url"] = "https://drive.google.com/file/d/1jCsSLB7BOyrVLx0fFLoodgvXZOFNUSB6/view"
L["guide"] = guide(
    one="Every number from 11 to 19 is 1 ten and some more ones, and 20 is 2 tens; children read, write and make each number as a numeral and a word: “There is 1 ten and ___ ones. The number is ___.”",
    dnm="build the full ten FIRST, then count on the extra ones. We hear six-teen, but we write the ten first: 16. Never accept “ten six”.",
    model="Two ten frames (a full ten and the extra ones), base 10 (1 ten rod and ones), the 20-bead rekenrek and bundles of 10 straws.",
    avoid="Tens and ones columns and the place value chart (later steps); numbers past 20.",
    strands=["addition facts (fluency)", "counting (last week)", "1 more (last month)", "compare numbers (last term)"],
    checks=["5, 6, 7, 8, 9, 10.", "After 14 comes 15.", "seven = 7."],
    gate="if a child cannot count to 20 and back, stay there. Play a counting game on a 0 to 20 number track first.",
    vocab=[("ten", "a group of 10"), ("ones", "the extra single ones"), ("numeral", "a number written with digits: 16")],
    words=["“What number comes next? How do you know?”", "“How many tens? How many extra ones?”", "“Show me this number on the rekenrek.”",
           "“Say the number word. Now write the numeral.”"],
    routine="See it, touch it, say it, write it: build the number, touch the full ten, count on the ones, say the stem, write the numeral, then the word.",
    route=["Fill a number track from 11 to 19.", "Read the teens: 11, 12, 13 and 15 are the tricky words.", "Match a dot picture to its numeral and word.",
           "Show a teen as 1 ten and ones on ten frames.", "Make teens on base 10 and the rekenrek.", "Read Lulwa's “ten seven” mistake and fix it."],
    ido_watch=["<b>Counts every counter from 1:</b> “The top frame is full. Start at 10 and count on.”",
               "<b>Writes 61 for sixteen:</b> “We write the ten first: 1, then 6 ones.”"],
    talk="Partner A builds a teen on the rekenrek. Partner B says “There is 1 ten and ___ ones. The number is ___.” Then swap.",
    wedo_watch=["<b>Agrees with Maha:</b> “1 ten and 7 ones. We say seventeen.”", "<b>Circles ninety:</b> “Ninety is 9 tens. Count the beads.”"],
    stuck="Fill a ten frame to 10 first, then count on the extra ones aloud.",
    indep="Check every child's first ★ problem within 2 minutes. Ten frames, base 10 and a 0 to 20 track on every table. Read each problem aloud.",
    skip="Protect: count to 20, a teen as 1 ten and ones, numeral and word. Leave Jaber's 2 tens (★★★) and the dirham problem until teens are secure.",
    exits=["1 full ten frame and 1: 1 ten and 1 one, 11.", "fifteen = 15, eighteen = 18."],
    show="Show Jaber's 2 ten rods: “Jaber says this is 2. What is the mistake?” (Each rod is a ten: 20.)",
    stems="“There is 1 ten and ___ ones.” “The number is ___.” “___ in words is ___.” “It is seventeen, not ten seven.”",
    support="Ten frames and counters, base 10, a 20-bead rekenrek, bundles of straws, a 0 to 20 number track, numeral and word cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten, ones and numeral.",
                      point="16 is 1 full ten frame and 6 more. The full frame shows the ten at once, so we count on from 10: that is why we write 1 then 6.",
                      ell="Point to the full frame: “ten”. Point to the 6: “ones”. Point to 16: “numeral”. Students echo each word.",
                      student="“There is 1 ten and 6 ones. The number is 16.” Choral, partner, alone.",
                      tier2="Build 16 with real counters on 2 ten frames. Touch the full frame and say “10”, then count on.",
                      watch="Children who count every counter from 1. Response: “The frame is full. Start at 10.”")

attach(L, {
    "prereq": [
        N("In this problem we fill in missing numbers.", "Each number is 1 more than the one before: 6, 7, 8 and 8, 9, 10.",
          ["Say the numbers aloud.", "Stop at a box.", "Say the next number. Write it."], "Frame: “After 6 comes ___.”",
          "Point to each square on a number track.", "Writing 8 in the first box. Response: “Say it aloud: 5, 6, ___.”", tools=[TRK(5, 10, [7, 9])]),
        N("In this problem we find the number after 14.", "The number after is 1 more: 14 and 1 more is 15.", ["Find 14.", "Count 1 more: 15."],
          "Frame: “The number after 14 is ___.”", "Point along a 0 to 20 track.", "Writing 13. Response: “After means 1 more.”", tools=[TRK(10, 20, [15])]),
        N("In this problem we read a number word.", "The word seven names the number 7.", ["Read “seven”.", "Show 7 fingers.", "Write 7."],
          "Read the word together. Frame: “Seven in numerals is ___.”", "Numeral and word cards 1 to 10 to match.", "Writing 6. Response: “Show seven fingers.”",
          tools=[{"k": "fingers", "n": 7}]),
    ],
    "ido": [
        N("In this problem we count on to fill the track.", "Each square is 1 more than the last, so the teens go 11, 12, 13 ... 19.",
          ["Read from 11.", "Stop at each box.", "Say the next number.", "Write it."], "Read the teens together: “eleven, twelve, thirteen ...”",
          "Point to each square as you say it.", "Skipping a number. Response: “Touch each square.”", say="“What comes next? How did you know?”",
          tools=[TRK(11, 19, [13, 15, 18])]),
        N("In this problem we write a number 2 ways.", "6 dots is 6. A numeral uses digits (6); a word uses letters (six). Both name the same number.",
          ["Count the dots.", "Write the numeral: 6.", "Write the word: six."], "Frame: “6 in words is ___.”", "Word card “six” to copy.",
          "Writing sixe. Response: “Look at the word card.”", tools=[{"k": "dice", "n": 1, "value": 6}]),
        N("In this problem we see a teen number as 1 ten and ones.", "The full frame is 10. We count on the 8 ones: 11 ... 18. 1 ten and 8 ones is 18.",
          ["Touch the full frame: 10.", "Count on the ones: 11 ... 18.", "Say the stem."], "Frame: “There is 1 ten and ___ ones. The number is ___.”",
          "Real counters on 2 ten frames.", "Counting from 1 and losing count. Response: “Start at 10.”", tools=[TF20(18)]),
    ],
    "wedo": [
        N("In this problem we count base 10.", "The rod is 1 ten. 7 single cubes are 7 ones. 1 ten and 7 ones is 17.", ["Touch the rod: 10.", "Count on the cubes: 11 ... 17.", "Write 17."],
          "Frame: “There is 1 ten and ___ ones.”", "Lay 10 single cubes next to the rod: the same length.", "Counting the rod as 1. Response: “The rod is a ten.”",
          tools=[BUN(1, 7)]),
        N("In this problem we read a rekenrek.", "The top row is all across: 10. The bottom row has 9: 19, nineteen.", ["Top row: 10.", "Bottom row: 9.", "19 is nineteen."],
          "Say all 3 words. Which one matches 19?", "Use a real rekenrek: push the beads across.", "Circling ninety. Response: “Ninety is 9 tens.”", tools=[REK(19)]),
        N("In this problem we check what Maha says.", "1 bundle is 1 ten. 7 straws are 7 ones. We say seventeen, not ten seven.", ["Count the bundle: 10.", "Count on: 17.", "Circle False."],
          "Frame: “It is seventeen, not ten seven.”", "Real straws: 1 bundle and 7 more.", "Circling True. Response: “What do we call 1 ten and 7 ones?”",
          tools=[BUN(1, 7)]),
        N("In this problem we add in a column.", "10 + 4: 1 ten and 4 ones is 14. Add the ones (0 + 4 = 4), then the tens (1).", ["Add the ones: 4.", "Write the tens: 1.", "14."],
          "Frame: “10 and 4 more is ___.”", "Ten frames: 1 full frame and 4.", "Writing 50. Response: “Add the ones first.”", tools=[COL("+", 10, 4)]),
    ],
    "youdo": [
        N("In this problem we fill a track.", "Count on by 1: 9, 10, 11, 12, 13, 14, 15.", ["Say the numbers aloud.", "Write each missing number."],
          "Frame: “After ___ comes ___.”", "A 0 to 20 track to point along.", "Writing 8 in the first box. Response: “What comes before 10?”",
          tell="“Say each number aloud.”", tools=[TRK(9, 15, [9, 12, 13, 15])]),
        N("In this problem we count a teen.", "1 full frame is 10. 3 more: 11, 12, 13.", ["Touch the full frame: 10.", "Count on: 11, 12, 13."],
          "Frame: “The number is ___.”", "Real counters on ten frames.", "Writing 31. Response: “The ten comes first.”", tell="“Start at 10.”", tools=[TF20(13)]),
        N("In this problem we subtract in a column.", "16 is 1 ten and 6 ones. Take away the 6 ones: 1 ten is left, 10.", ["Ones: 6 − 6 = 0.", "Tens: 1.", "10."],
          "Frame: “16 take away 6 is ___.”", "Base 10: 1 rod and 6 cubes, take the cubes away.", "Writing 1. Response: “What is left? A ten.”",
          tell="“Do the ones first.”", tools=[COL("-", 16, 6)]),
        N("In this problem we count base 10.", "The rod is 10. 5 ones more is 15.", ["Rod: 10.", "Count on: 15."], "Frame: “There is 1 ten and ___ ones.”",
          "Cubes to match the picture.", "Counting the rod as 1. Response: “A rod is a ten.”", tell="“The rod is 10.”", tools=[BUN(1, 5)]),
        N("In this problem we circle all the ways to show 14.", "1 ten and 4 ones, fourteen and 10 + 4 all name 14. 41 is 4 tens and 1 one.",
          ["Read each one.", "Is it 14?", "Circle every one that is."], "Read each choice aloud together.", "Build 14 on ten frames to check each one.",
          "Circling 41. Response: “41 has 4 tens. Is that 14?”", tell="“There is more than 1 answer.”", tools=[TF20(14)]),
        N("In this problem we find Rami's number.", "1 full ten frame is 10. 2 more counters: 12.", ["Full frame: 10.", "2 more: 11, 12."], "Frame: “Rami's number is ___.”",
          "Draw the 2 frames and the counters.", "Writing 2. Response: “Do not forget the full ten.”", tell="“A full ten frame is 10.”", tools=[TF20(12)]),
        N("In this problem we check Jaber's number.", "Each rod is 1 ten. 2 tens: 10, 20. Jaber counted the rods as ones.", ["Count in 10s: 10, 20.", "Circle False.", "Write 20."],
          "Frame: “Each rod is ___. The number is ___.”", "Lay 10 cubes by each rod.", "Agreeing with Jaber. Response: “Is a rod 1 or 10?”",
          tell="“A rod is worth 10.”", tools=[BUN(2, 0)], reveals="Knows 20 is 2 tens."),
        N("In this problem we add riyals in 2 steps.", "10 + 5 = 15, then 15 + 3 = 18. Start from the 10 and count on.", ["10 + 5 = 15.", "15 + 3 = 18.", "18 riyals."],
          "Point to “then”: 2 steps. Frame: “Fatima has ___ riyals.”", "Plain notes: one QR 10, one QR 5, then 3 single riyals.", "Stopping at 15. Response: “Then Fatima gets 3 more.”",
          tell="“2 steps: add, then add again.”", tools=[{"k": "coins", "bills": [10, 5, 1, 1, 1], "coins": []}], reveals="Plans a 2-step problem."),
    ],
    "exit": [
        N("In this problem we show a teen as 1 ten and ones.", "Full frame 10, 1 more: 11.", ["Full frame: 10.", "Count on: 11."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 1 or 2. Note it.", reveals="A teen as 1 ten and ones.", tools=[TF20(11)]),
        N("In this problem we write numerals.", "fifteen is 15, eighteen is 18.", ["Read each word.", "Write the numeral."], "Read the words aloud.",
          "Read aloud.", "Writing 51 or 81. Note it.", reveals="Reads teen words and writes the ten first."),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


SUPPORT = {
    "prereq": [
        S(["Lay number cards 5 to 10 in a row.", "Turn over 7 and 9.", "Count along: 5, 6 ... say the hidden card.", "Turn it to check."],
          ["Draw 6 squares in a row.", "Write 5, 6, 8, 10 in them.", "Say each number as you point. Write the gaps."],
          "“Each number is 1 more. After 6 comes 7.”", [TRK(5, 10, [7, 9]), {"k": "numcards", "from": 5, "to": 10, "hide": [7, 9]}]),
        S(["Make a tower of 14 cubes.", "Add 1 more cube.", "Count the tower: 15."], ["Draw a number track 13, 14, ___.", "Draw a jump of 1 from 14.", "Write 15."],
          "“After means 1 more. 14 and 1 more is 15.”", [TRK(10, 20, [15]), {"k": "numberline", "from": 10, "to": 20, "jumps": [[14, 15, "+1"]]}]),
        S(["Read the word card “seven”.", "Count 7 cubes, one for each number.", "Match the card 7 to the cubes."], ["Draw 7 dots: 5 in a row, then 2.", "Write 7 under the dots."],
          "“Seven is the name. 7 is how we write it.”", [{"k": "fingers", "n": 7}, {"k": "tenframe", "count": 7}]),
    ],
    "ido": [
        S(["Build a cube tower for 11.", "Add 1 cube: say 12.", "Keep adding 1 cube to 19.", "Stop on 13, 15, 18 and write them."],
          ["Draw the track 11 to 19.", "Draw a small jump of 1 over each square.", "Write the missing numbers."],
          "“Each jump is 1 more. The teens grow by 1 each time.”", [TRK(11, 19, [13, 15, 18]), {"k": "numberline", "from": 10, "to": 20, "marks": [13, 15, 18]}]),
        S(["Put 6 counters on the dice dots.", "Count them: 6.", "Hold up the card 6 and the word card six."], ["Draw 6 dots in 2 rows of 3.", "Write 6 under them.", "Copy the word six from the card."],
          "“6 and six name the same amount: these 6 dots.”", [{"k": "dice", "n": 1, "value": 6}, {"k": "dotcards", "n": 6}]),
        S(["Fill a ten frame with 10 counters.", "Put 8 counters on a second frame.", "Touch the full frame: say 10.", "Count on 8: 11 ... 18."],
          ["Draw 2 ten frames.", "Fill the first frame. Draw 8 dots in the second.", "Write 10 + 8 = 18 under them."],
          "“The full frame is 10. We count on from 10, so we do not count it again.”", [TF20(18), REK(18)]),
    ],
    "wedo": [
        S(["Take 1 ten rod and 7 one cubes.", "Lay 10 cubes next to the rod: same length.", "Say 10, then count on 11 ... 17."],
          ["Draw a long stick for the ten.", "Draw 7 small squares for the ones.", "Write 10 + 7 = 17."],
          "“The rod is 10 ones stuck together. 1 ten and 7 ones is 17.”", [BUN(1, 7), {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}]),
        S(["Use a real rekenrek.", "Push 10 beads on the top row.", "Push 9 beads on the bottom row.", "Say 10, then count on to 19."],
          ["Draw 2 ten frames.", "Fill 1 frame and 9 squares.", "Write 19 and the word nineteen."],
          "“Nineteen is 1 ten and 9 ones. Ninety is 9 tens.”", [REK(19), TF20(19)]),
        S(["Make 1 bundle of 10 straws.", "Put 7 straws next to it.", "Count: 10, then 11 ... 17.", "Say “seventeen”, not ten seven."],
          ["Draw a bundle with a band.", "Draw 7 single straws.", "Write 17 = 1 ten and 7 ones."],
          "“1 ten and 7 ones has a name: seventeen.”", [BUN(1, 7), TF20(17)]),
        S(["Show 10 as 1 full ten frame.", "Add 4 counters on a new frame.", "Count on from 10: 14."], ["Draw a tens and ones chart.", "Draw 1 stick under tens, 4 dots under ones.", "Write 14."],
          "“There are 0 ones and 4 ones: 4 ones. 1 ten stays 1 ten.”", [COL("+", 10, 4), TF20(14)]),
    ],
    "youdo": [
        S(["Lay number cards 9 to 15 in order.", "Turn over 9, 12, 13 and 15.", "Count along and say each hidden card."],
          ["Draw a number line 8 to 16.", "Draw jumps of 1.", "Write the missing numbers."], "“Each step is 1 more.”",
          [TRK(9, 15, [9, 12, 13, 15]), {"k": "numcards", "from": 9, "to": 15, "hide": [9, 12, 13, 15]}]),
        S(["Fill a ten frame.", "Put 3 counters on a second frame.", "Say 10, then 11, 12, 13."], ["Draw the full frame as a box with 10.", "Draw 3 dots.", "Write 13."],
          "“The full frame is 10, so count on: 11, 12, 13.”", [TF20(13), REK(13)]),
        S(["Make 16 with 1 rod and 6 cubes.", "Take away the 6 cubes.", "What is left? 1 rod: 10."], ["Draw 1 stick and 6 dots.", "Cross out the 6 dots.", "Write 10."],
          "“We take away the 6 ones. The ten is still there.”", [COL("-", 16, 6), BUN(1, 6)]),
        S(["Take 1 rod and 5 cubes.", "Lay the rod: say 10.", "Count on the cubes: 11 ... 15."], ["Draw 1 stick and 5 small squares.", "Write 10 + 5 = 15."],
          "“The rod is 10. 5 more ones make 15.”", [BUN(1, 5), TF20(15)]),
        S(["Build 14: 1 full frame and 4 counters.", "Read each card. Hold it by the frames.", "Keep the cards that match."], ["Draw 1 stick and 4 dots.", "Draw 4 sticks and 1 dot for 41.", "Compare the 2 pictures."],
          "“41 has 4 tens. 14 has 1 ten. They are not the same.”", [TF20(14), BUN(1, 4)]),
        S(["Fill 1 ten frame.", "Put 2 counters on the next frame.", "Count on: 11, 12."], ["Draw 2 ten frames.", "Fill one. Draw 2 dots in the other.", "Write 12."],
          "“1 full frame is 10. 2 more makes 12.”", [TF20(12), REK(12)]),
        S(["Take 2 ten rods.", "Lay 10 cubes by each rod.", "Count in 10s: 10, 20."], ["Draw 2 sticks.", "Write 10 under each stick.", "Write 20."],
          "“Each rod is worth 10, not 1. 2 tens is 20.”", [BUN(2, 0), TF20(20)]),
        S(["Use notes: one QR 10 and one QR 5.", "Count: 10, 15 riyals.", "Add 3 notes of QR 1: 16, 17, 18."], ["Draw a number line 10 to 20.", "Jump 5 from 10 to 15.", "Jump 3 from 15 to 18."],
          "“2 steps: add 5, then add 3. Fatima has 18 riyals.”",
          [{"k": "coins", "bills": [10, 5, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 10, "to": 20, "jumps": [[10, 15, "+5"], [15, 18, "+3"]]}]),
    ],
    "exit": [
        S(["Fill a ten frame.", "Put 1 counter on the next frame.", "Say 10, then 11."], ["Draw a full frame and 1 dot.", "Write 10 + 1 = 11."],
          "“1 ten and 1 one is 11, eleven.”", [TF20(11)]),
        S(["Read the word card fifteen.", "Build it: 1 rod and 5 cubes.", "Do the same for eighteen."], ["Draw 1 stick and 5 dots: 15.", "Draw 1 stick and 8 dots: 18."],
          "“Teen words say the ones first, but we write the ten first.”", [BUN(1, 5), BUN(1, 8)]),
    ],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we add 4 and 3.", steps=["Start at 4.", "Count on 3: 5, 6, 7.", "Write 7."],
          point="Adding is putting 2 parts together. We count on from 4 because the 4 is already there.",
          ell="Frame: “4 and 3 more is ___.”", tier2="Show 4 fingers, then 3 more, and count all.", watch="Writing 6 (counting 4 again). Response: “Start after 4: 5, 6, 7.”",
          tools=[{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 7, "+3"]]}],
          support=S(["Make a row of 4 red cubes.", "Add 3 blue cubes.", "Count all: 7."], ["Draw 4 dots and 3 dots.", "Draw a ring around all 7."],
                    "“4 and 3 more makes 7 altogether.”", [{"k": "counters", "n": 7}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}])),
    _gd_s(intro="In this box we count counters on a ten frame.", steps=["Count the top row: 5.", "Count on the bottom row: 6, 7, 8.", "Write 8."],
          point="The top row is 5, so we count on from 5. The last number we say tells how many.",
          ell="Frame: “There are ___ counters.”", tier2="Touch each counter as you count.", watch="Counting the empty squares. Response: “Count only the counters.”",
          tools=[{"k": "tenframe", "count": 8}],
          support=S(["Put 8 counters on a ten frame.", "Touch and count each one.", "Say the last number: 8."], ["Draw a ten frame.", "Draw 5 dots on top, 3 below.", "Write 5 and 3 is 8."],
                    "“A full row is 5. 5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}])),
    _gd_s(intro="In this box we find 1 more than 9.", steps=["Read 7, 8, 9.", "Say the next number.", "Write 10."],
          point="1 more is the next number when we count. After 9 comes 10: a full ten frame.",
          ell="Frame: “1 more than 9 is ___.”", tier2="Point along a number track.", watch="Writing 8. Response: “1 more is bigger. Count on.”",
          tools=[{"k": "numbertrack", "from": 7, "to": 10, "hide": [10]}],
          support=S(["Make a tower of 9 cubes.", "Add 1 cube.", "Count: 10."], ["Draw 9 dots on a ten frame.", "Draw 1 more dot.", "The frame is full: 10."],
                    "“9 and 1 more fills the frame. That is 10.”", [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 10, "+1"]]}])),
    _gd_s(intro="In this box we compare 6 and 9.", steps=["Make 2 towers: 6 and 9.", "Which is taller?", "Circle 9."],
          point="The greater number has more. 9 comes after 6 when we count, so 9 is greater.",
          ell="Frame: “___ is greater than ___.”", tier2="Build the 2 towers side by side.", watch="Circling 6. Response: “Which tower has more cubes?”",
          tools=[{"k": "compare", "a": 6, "b": 9}],
          support=S(["Build a tower of 6 cubes and a tower of 9.", "Stand them side by side.", "The taller tower is greater: 9."], ["Draw a number line 0 to 10.", "Mark 6 and 9.", "9 is further along: greater."],
                    "“9 has 3 more than 6, so 9 is greater.”", [{"k": "compare", "a": 6, "b": 9}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 7, "+3"]]}, {"k": "counters", "n": 7}],
        [{"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "numbertrack", "from": 7, "to": 10, "hide": [10]}, {"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 10, "+1"]]}],
        [{"k": "compare", "a": 6, "b": 9}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}, {"k": "cube", "towers": [6, 9]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [7, 9]}, {"k": "numberline", "from": 5, "to": 10, "marks": [7, 9]}, {"k": "numcards", "from": 5, "to": 10, "hide": [7, 9]}],
        [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "b": 1, "op": "+", "cols": ["T", "O"]}, {"k": "numbertrack", "from": 10, "to": 20, "hide": [15]}],
        [{"k": "tenframe", "count": 7}, {"k": "rekenrek", "beads": 20, "show": 7}, {"k": "fingers", "n": 7}],
    ],
    "ido": [
        [{"k": "numbertrack", "from": 11, "to": 19, "hide": [13, 15, 18]}, {"k": "numberline", "from": 10, "to": 20, "marks": [13, 15, 18]}],
        [{"k": "dice", "n": 1, "value": 6}, {"k": "dotcards", "n": 6}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 8}, {"k": "rekenrek", "beads": 20, "show": 18}, {"k": "numberline", "from": 0, "to": 20, "marks": [18]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "rekenrek", "beads": 20, "show": 17}, {"k": "bundles", "tens": 1, "ones": 7}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 9}, {"k": "rekenrek", "beads": 20, "show": 19}, {"k": "numberline", "from": 0, "to": 20, "marks": [19]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "rekenrek", "beads": 20, "show": 17}, {"k": "bundles", "tens": 1, "ones": 7}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "bundles", "tens": 1, "ones": 0}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 9, "to": 15, "hide": [9, 12, 13, 15]}, {"k": "numberline", "from": 9, "to": 15, "marks": [9, 12, 13, 15]}, {"k": "numcards", "from": 9, "to": 15, "hide": [9, 12, 13, 15]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "rekenrek", "beads": 20, "show": 13}, {"k": "numberline", "from": 0, "to": 20, "marks": [13]}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 16, "b": 6, "mode": "steps"}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "rekenrek", "beads": 20, "show": 15}, {"k": "bundles", "tens": 1, "ones": 5}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "bundles", "tens": 1, "ones": 4}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "rekenrek", "beads": 20, "show": 12}, {"k": "numberline", "from": 0, "to": 20, "marks": [12]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 10}, {"k": "rekenrek", "beads": 20, "show": 20}, {"k": "bundles", "tens": 2, "ones": 0}],
        [{"k": "bundles", "tens": 1, "ones": 0}, {"k": "base10", "a": 10, "b": 8, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 20, "jumps": [[10, 15, "+5"], [15, 18, "+3"]]}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 1}, {"k": "rekenrek", "beads": 20, "show": 11}, {"k": "partwhole", "whole": 11, "parts": [10, 1]}],
        [{"k": "bundles", "tens": 1, "ones": 5}, {"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 15}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "cube", "towers": [4, 3]}, {"k": "dotcards", "n": 7, "layout": "frame"}),
        ({"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}),
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}),
    ],
    "prereq": [
        ({"k": "numbertrack", "from": 5, "to": 10, "hide": [7, 9]}, {"k": "numcards", "from": 5, "to": 10, "hide": [7, 9]}),
        ({"k": "numbertrack", "from": 10, "to": 20, "hide": [15]}, {"k": "numbertrack", "from": 10, "to": 20}),
        ({"k": "fingers", "n": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}),
    ],
    "ido": [
        ({"k": "numbertrack", "from": 11, "to": 19, "hide": [13, 15, 18]}, {"k": "numberline", "from": 10, "to": 20, "marks": [13, 15, 18]}),
        ({"k": "dice", "n": 1, "value": 6}, {"k": "dotcards", "n": 6}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 8}, {"k": "tenframe", "count": 18, "frames": 2}),
    ],
    "wedo": [
        ({"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 7}),
        ({"k": "rekenrek", "beads": 20, "show": 19}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 9}),
        ({"k": "bundles", "tens": 1, "ones": 7}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "column", "op": "+", "a": 10, "b": 4, "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "numbertrack", "from": 9, "to": 15, "hide": [9, 12, 13, 15]}, {"k": "numberline", "from": 9, "to": 15, "marks": [9, 12, 13, 15]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "rekenrek", "beads": 20, "show": 13}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 16, "b": 6, "mode": "steps"}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "bundles", "tens": 1, "ones": 4}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "tenframe", "count": 12, "frames": 2}),
        ({"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 0}),
        ({"k": "coins", "bills": [10, 5, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 10, "to": 20, "jumps": [[10, 15, "+5"], [15, 18, "+3"]]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 1}, {"k": "partwhole", "whole": 11, "parts": [10, 1]}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 + 3 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numbertrack', 'from': 7, 'to': 10, 'hide': [10]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'compare', 'a': 6, 'b': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 7 and 9 (or holds up the cards): 7, 9', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [7, 9]}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 13, 15 and 18 (or holds up the cards): 13, 15, 18', tool={'k': 'numbertrack', 'from': 11, 'to': 19, 'hide': [13, 15, 18]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='numeral ___, word ___', correct_when='Says 6, six (or holds up the cards): 6, six', tool={'k': 'dotcards', 'n': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + ___ = ...', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '10 + 8 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 10, 8 and 18 (or holds up the cards): 10 + 8 = 18', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + ___ = ...', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '10 + 7 = ___.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}], correct_when='Says 10, 7 and 17 (or holds up the cards): 10 + 7 = 17', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 7}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['ninety', 'nineteen', 'nine'], answer='nineteen', correct_when='Points to or taps nineteen: b) nineteen (19)', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 9}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 ten and 7 ones is seventeen: 17.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14 (1 ten and 4 ones)', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 9, 12, 13 and 15 (or holds up the cards): 9, 12, 13, 15', tool={'k': 'numbertrack', 'from': 9, 'to': 15, 'hide': [9, 12, 13, 15]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 (take away the 6 ones: 1 ten is left)', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '10 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 10, 5 and 15 (or holds up the cards): 10 + 5 = 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='point', prompt='Point to all the ways to show 14.', correct_when='Points to 1 ten and 4 ones, fourteen, 10 + 4', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Each rod is 1 ten. 2 tens is 20.', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 10}),
        dict(mode='hold_up', card='number', prompt='Show how many riyals with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 after the steps: 18 riyals (10 + 5 = 15; 15 + 3 = 18)', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + ___ = ...', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '10 + 1 = ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 10, 1 and 11 (or holds up the cards): 10 + 1 = 11', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 1}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'fifteen = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'eighteen = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 15 and 18 (or holds up the cards): 15; 18', tool={'k': 'bundles', 'tens': 1, 'ones': 5}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _tfp(n, sec, at, wedo=False):
    """a teen on 2 ten frames (the I Do 3 type). wedo: partly worked, the full ten and the ones are counted; students write the number."""
    o = n - 10
    if wedo:
        prob = dict(prompt="Count. Use the full ten frame first.", svg=nc(tfn(n, cell=80, per=1)),
                    work=fr(f"Full frame: 10. {o} more ones.") + big(f"10 + {o} = {{B}}"), a=f"10 + {o} = {n}",
                    notes=f"Partly worked: the full ten and the {o} ones are counted. Students write {n}.")
        note = dict(intro="In this problem we finish the last step.", say=f"“The full frame is 10. {o} more ones. Count on from 10. What is the number?”",
                    student=f"“There is 1 ten and {o} ones. The number is {n}.”")
    else:
        prob = dict(stars=1, prompt="Count. Write the number. Use the full ten frame first.", svg=nc(tfn(n, cell=80, per=1)), work=big("{B}"), a=f"{n}")
        note = dict(intro=f"In this problem we count a teen.", tell="“Start at 10.”")
    note.update(point=f"1 full frame is 10. {o} more ones: 1 ten and {o} ones is {n}.", steps=["Touch the full frame: 10.", f"Count on the ones: 11 ... {n}.", f"Write {n}."],
                ell="Frame: “There is 1 ten and ___ ones. The number is ___.”", tier2="Real counters on 2 ten frames.",
                watch=f"Writing {o}1 (the ones first). Response: “The ten comes first.”",
                stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with counters, count them once, then say “10” and count on.", tools=[TF20(n)])
    sup = dict(concrete=["Fill a ten frame.", f"Put {o} counters on a second frame.", f"Say 10, then count on to {n}."],
               visual=["Draw 2 ten frames.", f"Fill one. Draw {o} dots in the other.", f"Write {n}."],
               say=f"“The full frame is 10, so count on: {n}.”", tools=[TF20(n), REK(n)])
    add_problem(L, sec, prob, note, sup, best=[TF20(n), REK(n), BUN(1, o)], tools=(TF20(n), REK(n)),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[n - 1, n, n + 1], answer=n,
                              correct_when=f'Shows {n} (the number cards): {n}', tool=TF20(n)), at=at)


_tfp(15, "wedo", 0, wedo=True)   # decision 7: a partly worked We Do 1 (the I Do 3 type)
# decision 7: 3 ★ problems of one type in a row (count a teen on ten frames): 13, and new 16 and 19
move(L, "youdo", 1, 0)
_tfp(16, "youdo", 1)
_tfp(19, "youdo", 2)
_TF = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with counters, count them once, then say “10” and count on."
_C = "Reteach the prerequisite: count to 20 on a 0 to 20 number track. Touch each square and say the number."
_R = "Reteach the prerequisite: a ten rod is 10 cubes. Lay 10 cubes next to the rod: the same length."
fill_teacher(L, {
    "prereq": [("“Say the numbers with me: 5, 6. What comes next?”", "Reteach the prerequisite: count to 10. Point to each square of a 0 to 10 track."),
               ("“Find 14. What is 1 more?”", _C), ("“Read the word with me: seven. Show me 7 fingers.”", "Reteach the prerequisite: number words to 10. Match word cards to dot cards.")],
    "ido": [(None, _C), ("“Count the dots. Write the numeral. Now write the word.”", "Reteach the prerequisite: count to 10 by touching each dot once."),
            ("“The top frame is full: 10. Count on the ones.”", _TF)],
    "wedo": [(None, None), ("“Touch the rod: 10. Count on the cubes.”", _R), ("“Top row: 10. Bottom row: how many? Say the number.”", _TF),
             ("“Count the bundle: 10. Count on the straws. Is it ten seven?”", _R),
             ("“Add the ones first. Then write the tens.”", "Reteach the prerequisite: 10 and some more. Put 1 full ten frame and 4 counters out, then count on from 10.")],
    "youdo": [(None, _TF), (None, None), (None, None), (None, _C),
              (None, "Reteach the prerequisite: take away ones. Build 16 with 1 rod and 6 cubes, then take the 6 cubes away."),
              (None, _R), (None, "Reteach the prerequisite: teen words. Build 14 and say “fourteen”: 1 ten and 4 ones."), (None, _TF), (None, _R),
              (None, "Reteach the prerequisite: count on from 10. Put out a QR 10 note, say “10”, then count on each riyal.")],
    "exit": [("“Read it yourself. Start at 10.”", _TF), ("“Read it yourself. Write the ten first.”", "Reteach the prerequisite: teen words. Build 15 and say “fifteen”: 1 ten and 5 ones.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "count a teen on ten frames" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
