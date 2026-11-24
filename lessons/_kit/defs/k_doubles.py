"""Kindergarten · Doubles.
Sources: WRM Y1 Spring Block 2 (site block 5) Step 4 teaching slides, worksheet, TA pre-teach, true or false, answers and
its Guide D teaching guide (Curriculum Hub). A double is 2 equal parts added: build the first part on the top row of a
ten frame, match it on the bottom row. Pictures are redrawn: dice pairs, before and after boxes, cookies and double ten
frames (red top row, yellow bottom row). The x sign and the word "times" are not used."""
import svg  # noqa: F401
from lessons import SBOX  # noqa: F401
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, fr, TF
from defs._wk14k import choices, things, many
from defs._cc_b5 import guide, P, finish5, warm_note, learn_note
from defs._b010 import ar, BLU
from defs._b016 import dice, dtf, before_after, say, cookies

TF10 = lambda n: {"k": "tenframe", "count": min(n, 10), **({"frames": 2, "count2": n - 10} if n > 10 else {})}
DI = lambda a, b: {"k": "dice", "dice": 2, "values": [a, b], "total": True}
DC = lambda a, b: {"k": "dotcards", "n": a, "n2": b, "layout": "dice"}
CT = lambda n: {"k": "counters", "n": n, "color": "red"}
FG = lambda n: {"k": "fingers", "n": n, "hands": 2}
STEM = "Double ___ is ___. ___ + ___ = ___."

L = dict(
    id="K_Doubles", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "dice", "fingers"],
    grade="Kindergarten",
    title="Doubles",
    ican="I can find and make doubles.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 4",
    student_intro="In this lesson we will find doubles. A double is 2 equal parts added.",
    warm4=[
        dict(q=f'Count the marbles.<div class="vis">{things(many("marble", 9, BLU), s=50, per=5)}</div>', a="9",
             slide="Count the marbles.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>circle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the circle (on the right)",
             slide="Circle the circle.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([12, 17])}', a="17", slide="Circle the greater number: 12 or 17.",
             strand="Compare", when="last month", calc=False),
        dict(q=f'Count in 10s.<div class="vis">{trk([40, 50, 60, None], cell=62, h=58, fs=27)}</div>', a="70",
             slide="Count in 10s: 40, 50, 60, ___", strand="Count in 10s", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Are the 2 dice <b>equal</b>? Circle.<div class="vis">{dice(2, 5, s=56, gap=24)}</div>{choices(["yes", "no"])}', a="no",
             slide="Are the 2 dice equal? Circle yes or no."),
        dict(q=f'What is 6 + 2?<p class="big">{SBOX}</p>', a="8", slide="What is 6 + 2?"),
        dict(q=f'How many counters?<div class="vis">{tfn(10, cell=30)}</div><p class="big">{SBOX}</p>', a="10",
             slide="A full ten frame. How many counters?"),
    ],
    intro=dict(
        vocab=[("double", "add the same number again"), ("equal", "the same"), ("total", "how many altogether")],
        svg=dtf(4, 4, cell=38),
        rule="A double has 2 equal parts. Double 4 is 4 + 4. The bottom row matches the top row.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Draw counters on the bottom row. Make double 5.", svg=dtf(5, 0, cell=38, write=True), work=fr("Double 5 is {B}."),
             a="Draw 5 on the bottom row. Double 5 is 10."),
        dict(prompt="Draw counters on the bottom rows. Make double 7.", svg=dtf(7, 0, cell=38, write=True, vert=True), work=fr("Double 7 is {B}."),
             a="Draw 5 and 2 on the bottom rows. 1 full ten and 4. Double 7 is 14."),
    ],
    wedo=[
        dict(prompt="Is it a double? Circle.", svg=dice(2, 5, s=70), work=choices(["double", "not double"]),
             a="Not double. 2 and 5 are not equal."),
        dict(prompt="Complete. Use the ten frames.", svg=dtf(9, 9, cell=38, vert=True), work=fr("Double 9 is {B}."),
             a="18. 1 full ten and 8. Double 9 is 18."),
        dict(prompt="Kim doubles the cookies. Now Kim has 6 cookies. How many cookies did Kim have first? Circle.",
             svg=cookies(6, per=3, s=44), work=choices([3, 12]), a="3. Double 3 is 6."),
        dict(prompt="Mo says: “Double 4 is 44.” True or false? Circle.", svg=dtf(4, 4, cell=38), work=TF + fr("Double 4 is {B}."),
             a="False. Double 4 is 4 + 4 = 8."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=before_after("ball", 1, 2), work=fr("Double 1 is {B}."), a="2"),
        dict(stars=1, prompt="Complete the sentence.", svg=dice(3, 3, s=70), work=fr("Double {S} is {S}."), a="Double 3 is 6."),
        dict(stars=1, prompt="Draw counters on the bottom row. Make double 2.", svg=dtf(2, 0, cell=38, write=True),
             work=fr("Double 2 is {B}."), a="Draw 2. Double 2 is 4."),
        dict(stars=2, prompt="Draw counters on the bottom rows. Make double 8.", svg=dtf(8, 0, cell=38, write=True, vert=True),
             work=fr("Double 8 is {B}."), a="Draw 5 and 3. Double 8 is 16."),
        dict(stars=2, prompt="Draw counters on the bottom rows. Make double 10.", svg=dtf(10, 0, cell=38, write=True, vert=True),
             work=fr("Double 10 is {B}."), a="Draw 5 and 5. Double 10 is 20."),
        dict(stars=2, prompt="Complete the sentence.", svg=dtf(0, 0, cell=38, frames=1, write=True), work=fr("Double {B} is 10."),
             a="5. 5 + 5 = 10."),
        dict(stars=3, prompt="Complete the sentence.", work=fr("Double {B} is 14."), svg=dtf(0, 0, cell=38, frames=2, write=True, vert=True),
             a="7. 7 + 7 = 14."),
        dict(stars=3, prompt="Mo had 2 balls. Mo says: “I doubled my balls.” Is Mo right? Circle.", svg=before_after("ball", 2, 3),
             work=choices(["yes", "no"]) + fr("Double 2 is {B}."), a="No. Mo added 1. Double 2 is 4."),
    ],
    exit=[
        dict(wide=True, prompt="Draw counters on the bottom rows. Make double 6.", svg=dtf(6, 0, cell=30),
             work=fr("Double 6 is {B}."), a="12. 6 + 6 = 12."),
        dict(wide=True, prompt="I doubled a number. I got 8. What was my number?", work=fr("Double {B} is 8."),
             a="4. 4 + 4 = 8."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 4 · Doubles"
L["guide_url"] = "https://drive.google.com/file/d/1ZXFe4pCbgf-L4fdVhEmXO0lAq1MnMINm/view"
STRANDS = ["count", "shape", "compare", "count in 10s"]
L["guide"] = guide(
    one="A double is 2 equal parts added: “Double ___ is ___.” “___ + ___ = ___.”",
    dnm="a double adds the SAME number again (5 + 5), not 2 more. Double 5 is 10, not 7.",
    model="Double ten frame: the first part in red on the top row, the same again in yellow on the bottom row.",
    avoid="The × sign and the word “times”. Writing the digit twice (44). Moving to facts before the ten frame is secure.",
    strands=STRANDS,
    checks=["Equal: 2 and 5 dots are not equal.", "Add 2 numbers: 6 + 2 = 8.", "A full ten frame is 10."],
    gate="if a child cannot say whether 2 dice are equal, stop. Run the TA pre-teach dice game first: “Have I rolled the same on both dice?”",
    vocab=[("double", "add the same number again"), ("equal", "the same"), ("total", "how many altogether")],
    words=["“Double or not double? Are the 2 parts equal?”", "“Build it on the top row. Match it on the bottom row.”",
           "“Double ___ is the same as ___ + ___.”", "“1 full ten and how many more?”"],
    routine="See it, touch it, say it, write it. Choral, then partner, then alone.",
    route=["Double or not double: are the 2 parts equal?", "Build a number on the top row of a ten frame.",
           "Match it on the bottom row in yellow.", "Say “Double ___ is ___.” and “___ + ___ = ___.”",
           "Doubles past 10: use a second ten frame.", "Only then go back: “I doubled and got 6.”"],
    ido_watch=["<b>Adds 2 (double 5 is 7):</b> “Double means the SAME number again. 5 and 5.”",
               "<b>Loses count past 10:</b> “1 full ten and how many more?”"],
    talk="A rolls 2 dice. B says “double” or “not double”. If double, B says “Double ___ is ___.” Swap.",
    wedo_watch=["<b>Writes 44 for double 4:</b> “Double 4 is 4 + 4. Build it. Count the total.”",
                "<b>Calls unequal parts a double:</b> “Are both parts the same? If not, not a double.”"],
    stuck="Forced choice: “Double 3 is 6 or 5?” Then build it on the ten frame with 2 colors.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and red and yellow counters on the tables.",
    skip="Protect: doubles to 5 on the ten frame. Leave doubles past 10 and “Double ___ is 10” until the core is secure.",
    exits=["Double 6 is 12. Shows: doubles past 10 and reads the total.", "I doubled and got 8: 4. Shows: goes back from a double."],
    show="Show double 3 (6) and Mo's 3 to 5. “Which shows a double? How do you know?” (Double 3: 3 + 3, the parts are equal.)",
    stems="“Double ___ is ___.” “___ + ___ = ___.” “The bottom row matches the top row.” “It is a double. The 2 parts are equal.”",
    support="2 ten frames, red and yellow counters, 2 dice and mini whiteboards.",
)
L["warm_guide"] = warm_note(STRANDS, "Read every box aloud. Let students touch each marble, trace each shape and point along the track.")
L["learn_guide"] = learn_note(["double", "equal", "total"], "A double is 2 equal parts added. The bottom row matches the top row.",
                              say="“Double 4. 4 on the top row. 4 on the bottom row. 4 + 4 = 8.”", student="“Double ___ is ___.”",
                              tier2="Build it with real red and yellow counters on a ten frame. Touch top, then bottom.",
                              watch="Saying “double 4 is 6” (adds 2). Response: “Double means the same again: 4 and 4.”",
                              ar=["equal", "total"])

finish5(L, {
    "prereq": [
        P("In this problem we check if 2 dice are equal.", "Equal means the same.", ["Count the dots on each die.", "2 and 5: are they the same?", "Circle no."],
          "“Are the 2 dice equal?”", "“2 and 5 are not equal.”", "Thumbs up for the same. " + ar("equal"),
          "Match dots one to one with a finger.", "Circling yes. Response: “Count each die. 2 dots, 5 dots: the same?”", [DC(2, 5), DI(2, 5)]),
        P("In this problem we add 6 and 2.", "Start at 6. Count 2 more.", ["Start at 6.", "Count on 2: 7, 8.", "Write 8."],
          "“6 + 2. Start at 6.”", "“6 + 2 = ___.”", "Hold up 6 fingers, then 2 more. " + ar("add"),
          "Use a ten frame: 6, then 2 more.", "Writing 7. Response: “Count 2 more: 7, 8.”", [TF10(8), FG(8)]),
        P("In this problem we count a full ten frame.", "A full ten frame is 10.", ["Count the top row: 5.", "Count on the bottom row: 6 to 10.", "Write 10."],
          "“Is the ten frame full?”", "“A full ten frame is ___.”", "Point to each box. " + ar("ten frame"),
          "Put 1 counter in each box. Count them.", "Writing 5 (one row). Response: “Count both rows.”", [TF10(10), CT(10)]),
    ],
    "ido": [
        P("In this problem we make double 5.", "Match the bottom row to the top row.", ["Count 5 red on the top row.", "Draw 5 on the bottom row.", "Count the total: 10."],
          "“Build it on the top row. Match it on the bottom row.”", "“Double 5 is 10.”", "Point top, then bottom. " + ar("double", "row"),
          "Use real red and yellow counters.", "Saying 7 (adds 2). Response: “Double 5 is 5 + 5. Draw 5.”", [TF10(10), FG(10)]),
        P("In this problem we make double 7.", "Past 10: 1 full ten and more.", ["Draw 5 and 2 on the bottom rows.", "The first frame is full: 10.", "Count on 11, 12, 13, 14."],
          "“1 full ten and how many more?”", "“Double 7 is 14.”", "Point to the full ten frame: “ten.” " + ar("double", "ten frame"),
          "Build 7 red and 7 yellow on 2 real ten frames.", "Saying 13. Response: “Count again: 1 full ten and 4.”", [TF10(14), CT(14)]),
    ],
    "wedo": [
        P("In this problem we check if 2 dice show a double.", "Not equal: not a double.", ["Count each die: 2 and 5.", "Are they equal? No.", "Circle not double."],
          "“Are the 2 parts equal?”", "“It is not a double. 2 and 5 are not equal.”", "Thumbs up or down. " + ar("double", "equal"),
          "Match dots one to one.", "Circling double. Response: “Is 2 the same as 5?”", [DI(2, 5), DC(2, 5)]),
        P("In this problem we read double 9 on ten frames.", "1 full ten and 8 more.", ["The first frame is full: 10.", "Count on the second frame: 11 to 18.", "Write 18."],
          "“1 full ten and how many more?”", "“Double 9 is ___.”", "Point to the full frame: “ten.” " + ar("double", "ten frame"),
          "Count the second frame only, starting at 11.", "Writing 17. Response: “Count again. Touch each counter.”", [TF10(18), CT(18)]),
        P("In this problem we go back from a double.", "Double 3 is 6, so the number was 3.", ["Split the 6 cookies into 2 equal rows.", "Count 1 row: 3.", "Circle 3."],
          "“Kim doubled a number and got 6. What number?”", "“Double ___ is 6.”", "Show 2 equal rows with hands. " + ar("double", "equal"),
          "Give 6 counters. Make 2 equal rows.", "Circling 12 (doubles 6). Response: “Kim has 6 now. Find the number before doubling.”", [CT(6), TF10(6)]),
        P("In this problem we check Mo. Mo says double 4 is 44.", "Double 4 is 4 + 4, not 44.", ["Count the top row: 4.", "Count on the bottom row: 5, 6, 7, 8.", "Circle false. Write 8."],
          "“Double 4 is 4 + 4. Count the total.”", "“It is false. Double 4 is 8.”", "Thumbs up true, thumbs down false. " + ar("double", "total"),
          "Build 4 + 4 with real counters.", "Circling true. Response: “Do we write 4 twice, or add 4 + 4?”", [TF10(8), FG(8)]),
    ],
    "youdo": [
        P("In this problem we double 1.", "★ 1 and 1 more the same: 2.", ["Look: 1 ball.", "Then 2 balls: the same again.", "Write 2."],
          "“Double 1 is 1 + 1.”", "“Double 1 is ___.”", "Point to each box. " + ar("double"),
          "Use 2 real counters.", "Writing 1. Response: “Count the balls in the second box.”", [CT(2), FG(2)],
          tell="“Count the balls in the second box.”"),
        P("In this problem we double 3.", "★ 2 dice the same: a double.", ["Count each die: 3.", "Count all the dots: 6.", "Write double 3 is 6."],
          "“How many on each die? How many in total?”", "“Double 3 is 6.”", "Point to each die. " + ar("double", "total"),
          "Count the dots with a finger.", "Writing 3 and 3. Response: “Double 3 is the total. Count all the dots.”", [DI(3, 3), DC(3, 3)],
          tell="“Write the number on 1 die first. Then the total.”"),
        P("In this problem we make double 2.", "★ Match the bottom row.", ["Count 2 red on the top row.", "Draw 2 on the bottom row.", "Count all: 4. Write 4."],
          "“Match the bottom row to the top row.”", "“Double 2 is 4.”", "Point top, then bottom. " + ar("row", "double"),
          "Use real counters first.", "Drawing 3. Response: “Is the bottom the same as the top?”", [TF10(4), CT(4)],
          tell="“Draw under each red counter.”"),
        P("In this problem we make double 8.", "★★ 1 full ten and 6 more.", ["Draw 5 and 3 on the bottom rows.", "The first frame is full: 10.", "Count on: 11 to 16. Write 16."],
          "“1 full ten and how many more?”", "“Double 8 is 16.”", "Point to the full frame: “ten.” " + ar("double", "ten frame"),
          "Use 2 real ten frames.", "Writing 15. Response: “Count the second frame again.”", [TF10(16), CT(16)],
          tell="“Draw under each red counter. Then count.”"),
        P("In this problem we make double 10.", "★★ 2 full ten frames.", ["Draw 5 and 5 on the bottom rows.", "Each frame is full: 10 and 10.", "Write 20."],
          "“10 and 10. How many in total?”", "“Double 10 is 20.”", "Point to each full frame. " + ar("double", "total"),
          "Use 2 real ten frames.", "Writing 11 or 100. Response: “10, then count on 10 more.”", [TF10(20), FG(10)],
          tell="“Both ten frames are full. Count in total.”"),
        P("In this problem we find the number that doubles to 10.", "★★ 10 in 2 equal parts: 5 and 5.", ["Draw 10 counters on the ten frame.", "Count the top row: 5.", "Write 5."],
          "“What number doubles to 10?”", "“Double ___ is 10.”", "Show 5 fingers on each hand. " + ar("double", "equal"),
          "Use 10 fingers: 5 and 5.", "Writing 10. Response: “10 is the total. What is 1 part?”", [TF10(10), FG(10)],
          tell="“10 is the total. Find 1 part.”"),
        P("In this problem we find the number that doubles to 14.", "★★★ 14 in 2 equal parts: 7 and 7.", ["Draw 14 counters, top and bottom the same.", "Count the red top rows: 7.", "Write 7."],
          "“What number doubles to 14?”", "“Double ___ is 14.”", "Make 2 equal rows with hands. " + ar("double", "equal"),
          "Give 14 counters. Make 2 equal rows.", "Writing 14 or 28. Response: “14 is the total. What is 1 part?”", [TF10(14), CT(14)],
          tell="“14 is the total. Make 2 equal parts.”", reveals="Goes back from a double. Skip if overloaded."),
        P("In this problem we check Mo. Mo had 2 balls and now has 3.", "★★★ Double is the same again, not 1 more.", ["Mo had 2. Now Mo has 3.", "Double 2 is 2 + 2 = 4.", "Circle no. Write 4."],
          "“Did Mo add the same again?”", "“Mo is not right. Double 2 is 4.”", "Thumbs up or down. " + ar("double", "more"),
          "Build 2 + 2 with real counters.", "Circling yes. Response: “Mo added 1. Double means add 2 again.”", [CT(4), FG(4)],
          tell="“Double means the same number again.”", reveals="Spots adding 1 instead of doubling. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we make double 6.", "Doubles past 10 and reads the total.", ["Draw 5 and 1 on the bottom rows.", "1 full ten and 2: 12.", "Write 12 and 12."],
          "“Read it with me.”", "“Double 6 is ___.”", "Read the question aloud. " + ar("double"),
          "Allow counters on a ten frame.", "Writing 11. Note it. Response: “1 full ten and how many more?”", [TF10(12)],
          reveals="12. Doubles past 10 and reads the total."),
        P("In this problem we go back from a double to 8.", "Finds the number that doubles to 8.", ["8 in 2 equal parts.", "1 part is 4.", "Write 4."],
          "“I doubled a number and got 8.”", "“Double ___ is 8.”", "Read aloud; show 2 equal hands. " + ar("double"),
          "Allow 8 counters to split.", "Writing 16. Note it. Response: “8 is the total. Find 1 part.”", [CT(8)],
          reveals="4. Goes back from a double."),
    ],
})
