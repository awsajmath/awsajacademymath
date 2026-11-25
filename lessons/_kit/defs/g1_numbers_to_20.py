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
        dict(wide=True, prompt="Find the number on the rekenrek. Circle the word.", svg=rek20(16), work=mc(["sixty", "sixteen", "six"]), a="b) sixteen (16)"),
        dict(prompt="Sam has 1 bundle of 10 straws and 7 more. Tiny says: “That is ten seven.” Circle True or False. Explain.",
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
        dict(stars=2, prompt="Mo has 1 full ten frame. Mo has 2 more counters. Write Mo's number.",
             work=fr("Mo's number is {B}."), a="12"),
        dict(stars=3, prompt="Tiny makes a number with 2 tens. Tiny says: “That is 2.” Circle True or False. Explain.", svg=nc(b10(20, s=48)),
             work=TF + fr("The number is {B}."), a="False. Each rod is 1 ten. 2 tens is 20."),
        dict(stars=3, prompt="Amna has 10 dirhams. She gets 5 dirhams. Then she gets 3 dirhams. How many dirhams does she have now?",
             work=fr("{B} dirhams"), a="18 dirhams (10 + 5 = 15; 15 + 3 = 18)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Count. Use the full ten frame first.", svg=nc(tfn(13, cell=80, per=1)), work=big("10 + {B} = {B}"),
             a="10 + 3 = 13"),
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
           "Show a teen as 1 ten and ones on ten frames.", "Make teens on base 10 and the rekenrek.", "Read Tiny's “ten seven” mistake and fix it."],
    ido_watch=["<b>Counts every counter from 1:</b> “The top frame is full. Start at 10 and count on.”",
               "<b>Writes 61 for sixteen:</b> “We write the ten first: 1, then 6 ones.”"],
    talk="Partner A builds a teen on the rekenrek. Partner B says “There is 1 ten and ___ ones. The number is ___.” Then swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “1 ten and 7 ones. We say seventeen.”", "<b>Circles sixty:</b> “Sixty is 6 tens. Count the beads.”"],
    stuck="Fill a ten frame to 10 first, then count on the extra ones aloud.",
    indep="Check every child's first ★ problem within 2 minutes. Ten frames, base 10 and a 0 to 20 track on every table. Read each problem aloud.",
    skip="Protect: count to 20, a teen as 1 ten and ones, numeral and word. Leave Tiny's 2 tens (★★★) and the dirham problem until teens are secure.",
    exits=["1 full ten frame and 3: 1 ten and 3 ones, 13.", "fifteen = 15, eighteen = 18."],
    show="Show Tiny's 2 ten rods: “Tiny says this is 2. What is the mistake?” (Each rod is a ten: 20.)",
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
        N("In this problem we read a rekenrek.", "The top row is all across: 10. The bottom row has 6: 16, sixteen.", ["Top row: 10.", "Bottom row: 6.", "16 is sixteen."],
          "Say all 3 words. Which one matches 16?", "Use a real rekenrek: push the beads across.", "Circling sixty. Response: “Sixty is 6 tens.”", tools=[REK(16)]),
        N("In this problem we check what Tiny says.", "1 bundle is 1 ten. 7 straws are 7 ones. We say seventeen, not ten seven.", ["Count the bundle: 10.", "Count on: 17.", "Circle False."],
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
        N("In this problem we find Mo's number.", "1 full ten frame is 10. 2 more counters: 12.", ["Full frame: 10.", "2 more: 11, 12."], "Frame: “Mo's number is ___.”",
          "Draw the 2 frames and the counters.", "Writing 2. Response: “Do not forget the full ten.”", tell="“A full ten frame is 10.”", tools=[TF20(12)]),
        N("In this problem we check Tiny's number.", "Each rod is 1 ten. 2 tens: 10, 20. Tiny counted the rods as ones.", ["Count in 10s: 10, 20.", "Circle False.", "Write 20."],
          "Frame: “Each rod is ___. The number is ___.”", "Lay 10 cubes by each rod.", "Agreeing with Tiny. Response: “Is a rod 1 or 10?”",
          tell="“A rod is worth 10.”", tools=[BUN(2, 0)], reveals="Knows 20 is 2 tens."),
        N("In this problem we add dirhams in 2 steps.", "10 + 5 = 15, then 15 + 3 = 18. Start from the 10 and count on.", ["10 + 5 = 15.", "15 + 3 = 18.", "18 dirhams."],
          "Point to “then”: 2 steps. Frame: “She has ___ dirhams.”", "Plain coins: one 10 dh, one 5 dh, then 3 single dirhams.", "Stopping at 15. Response: “Then she gets 3 more.”",
          tell="“2 steps: add, then add again.”", tools=[{"k": "coins", "coins": [10, 5, 1, 1, 1]}], reveals="Plans a 2-step problem."),
    ],
    "exit": [
        N("In this problem we show a teen as 1 ten and ones.", "Full frame 10, 3 more: 13.", ["Full frame: 10.", "Count on: 13."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 31. Note it.", reveals="A teen as 1 ten and ones."),
        N("In this problem we write numerals.", "fifteen is 15, eighteen is 18.", ["Read each word.", "Write the numeral."], "Read the words aloud.",
          "Read aloud.", "Writing 51 or 81. Note it.", reveals="Reads teen words and writes the ten first."),
    ],
})
