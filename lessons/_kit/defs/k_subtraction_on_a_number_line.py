"""Kindergarten · Subtraction on a number line.
Sources: WRM Y1 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are our own: big 0 to 10 number lines with the
start circled and jumps of 1 drawn backwards (to the left). Year build yb01."""
from lessons import _gd
from defs._k_w09 import trk
from defs._yb01 import (w4, wcount, wtrack, warrow, nl10, group, vis, big, fr, frs, choices, TF, beside, MINUS)
from defs.k_number_bonds_to_10 import wlines

M = MINUS
T = dict(cell=62, h=58, fs=27)


def sub(w="{B}", a="{B}", b="{B}"):
    return fr(f"{w} {M} {a} = {b}")


LAND = fr("I land on {B}.")


def NL(start=None, back=0, marks=()):
    """numberline tool set-up: 0 to 10, jumps of 1 going back from start."""
    t = {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}
    if start is not None:
        t["marks"] = [start, *marks]
        if back:
            t["jumps"] = [[start - i, start - i - 1, ""] for i in range(back)]
    return t


W4, WARM = w4([
    dict(wcount(10), q=f'Count the counters.{vis(group("counter", 10, s=36, per=7))}{big("{B}")}'),   # QA qw7: rows of 7 and 3, so page 1 fits
    dict(q=f'Circle the <b>longest</b> line.{vis(wlines(150, 90, 220))}', a="the bottom line", slide="Circle the longest line.", strand="Length", when="last term"),
    wtrack("Count forwards.", [27, 28, 29, None], 30),
    warrow(30),
])

L = dict(
    id="K_Subtraction_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "counters", "tenframe"],
    grade="Kindergarten",
    title="Subtraction on a number line",
    ican="I can subtract by jumping back on a number line.",
    ccss="K.OA.A.1",
    wrm="WRM Year 1 · Autumn Block 2 · Step 16",
    warm_domains=["Counting", "Length", "Count to 50", "Number line"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count backwards.{vis(trk([8, 7, 6, None], **T))}', a="5", slide="Count backwards: 8, 7, 6, ___"),
        dict(q=f'Circle 6 on the number line.{vis(nl10(unit=30, fs=20, write=False))}', a="6 circled", slide="Circle 6 on the number line."),
        dict(q=f'Cross out 2. Count how many are left.{vis(group("counter", 7, s=36, per=4))}{big("{B}")}', a="5", slide="7 counters. Cross out 2. How many are left?"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line"), ("count back", "jump back 1 each time"), ("take away −", "some go away")],
        svg=nl10(start=7, back=3, rings=(7,), unit=62, fs=32, write=False),
        rule="Circle the first number. Jump back 1 at a time. The number you land on is the answer.",
        stem="I start on ___. I jump back ___. I land on ___.",
    ),
    ido=[
        dict(prompt="Use the number line. Complete the subtraction.", svg=nl10(start=7, back=3, rings=(7,)),
             work=sub(7, 3) + LAND, a="7 − 3 = 4. I land on 4.",
             notes="Circle 7. Jump back 3, counting the jumps: 1, 2, 3. Land on 4. 7 − 3 = 4."),
        dict(prompt="Use the number line. Complete the subtraction.", svg=nl10(start=8, back=5, rings=(8,)),
             work=sub(8, 5) + LAND, a="8 − 5 = 3. I land on 3.",
             notes="Circle 8. Jump back 5. Do not count the start. Land on 3."),
        dict(prompt="Circle 6. Draw 2 jumps back.", svg=nl10(),
             work=sub(6, 2), a="Jumps 6 to 5 to 4. 6 − 2 = 4",
             notes="Circle 6. Draw 1 jump to 5, 1 jump to 4. Land on 4."),
    ],
    wedo=[
        dict(prompt="Use the number line. Complete the subtraction.", svg=nl10(start=5, back=4, rings=(5,)),
             work=sub(5, 4), a="5 − 4 = 1",
             notes="Circle 5. Count 4 jumps back. Land on 1."),
        dict(prompt="Khadija says 5 − 2 = 7. Circle True or False.", svg=nl10(rings=(5,)),
             work=TF + sub(5, 2), a="False. Khadija jumped forwards. 5 − 2 = 3",
             notes="Khadija jumped forwards. Take away means jump back. Land on 3."),
        dict(prompt="Write the subtraction for the jumps.", svg=nl10(start=10, back=4, rings=(10,)),
             work=sub(), a="10 − 4 = 6",
             notes="Start: 10. Jumps: 4. Land: 6. 10 − 4 = 6."),
        dict(prompt="Saad has 4 stickers. Saad gives 2 away. Find how many are left.", svg=nl10(start=4, back=2, rings=(4,)),
             work=sub(4, 2), a="4 − 2 = 2. Saad has 2 stickers left.",
             notes="Start on 4 stickers. 2 go away: jump back 2. 2 are left."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line. Complete the subtraction.", svg=nl10(start=6, back=4, rings=(6,)),
             work=sub(6, 4), a="6 − 4 = 2"),
        dict(stars=1, prompt="Use the number line. Complete the subtraction.", svg=nl10(start=9, back=2, rings=(9,)),
             work=sub(9, 2), a="9 − 2 = 7"),
        dict(stars=1, prompt="Write the subtraction for the jumps.", svg=nl10(start=8, back=7, rings=(8,)),
             work=big(f"{{B}} {M} {{B}} = {{B}}"), a="8 − 7 = 1"),
        dict(stars=2, prompt="Circle 6. Draw 3 jumps back.", svg=nl10(),
             work=sub(6, 3), a="6 − 3 = 3"),
        dict(stars=2, prompt="Circle 10. Draw 8 jumps back.", svg=nl10(),
             work=sub(10, 8), a="10 − 8 = 2"),
        dict(stars=2, prompt="Circle 7. Draw 7 jumps back.", svg=nl10(),
             work=sub(7, 7), a="7 − 7 = 0"),
        dict(stars=3, prompt="Tiny says 6 − 2 = 5. Circle True or False.", svg=nl10(rings=(6,)),
             work=TF + sub(6, 2), a="False. Tiny counted the start. 6 − 2 = 4"),
        dict(stars=3, prompt="Find the missing number.", svg=nl10(),
             work=sub("{B}", 5, 4), a="9. 9 − 5 = 4 (start on 4, count on 5 to 9)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle 9. Draw 3 jumps back. Complete the subtraction.", svg=nl10(),
             work=sub(9, 3), a="9 − 3 = 6"),
        dict(wide=True, prompt="The jumps show 8 − 3. Circle the answer.", svg=nl10(start=8, back=3, rings=(8,)),
             work=choices([3, 5]), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will subtract on a number line. We start on a number and jump back."

# ---------- Guide D (Y1 Aut B2 Step 16), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 16 · Subtraction on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1GJOohcIiYPcthOdGCjD2GbPOWFMbUHQD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract on a number line, circle the first number, jump back 1 for each one taken away, and read the number you land on: “I start on ___. I jump back ___. I land on ___.”</p>
<div class="dnm"><b>Do not miss:</b> the start number is not a jump. Jump first, then say the number you land on (5, jump, 4, jump, 3). Take away means jump BACK.</div>
<h4>Key model</h4><p>A 0 to 10 number line: start circled, jumps of 1 drawn as arcs to the left.</p>
<h4>Avoid</h4><p>Counting the numbers instead of the jumps; jumping forwards.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), length (last term), count to 50 (last month), number line to 100 (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count backwards: 8, 7, 6, 5.</li><li>Find a number on a number line: circle 6.</li><li>Take away by crossing out: 7 cross out 2 leaves 5.</li></ul>
<div class="dnm"><b>Gate:</b> if counting backwards from 10 is shaky, practice it on a number track first (instructional assistant pre-teach), then the number line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = numbers in order on a line</li><li><b>count back</b> = jump back 1 each time</li><li><b>take away (−)</b> = some go away</li></ul>
<h4>Teacher words</h4><ul><li>“Where do we start? Circle it.”</li><li>“How many jumps back?”</li><li>“Jump, then say the number you land on.”</li><li>“What number do you land on?”</li></ul>
<h4>Routine</h4><p>Circle, jump, say, write. Act it out: students walk back along a floor number line.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Circle the start number.</li><li>Jump back 1, then say the number you land on.</li><li>Count the jumps on your fingers.</li><li>Stop when the jumps match the number taken away.</li><li>The landing number is the answer.</li><li>Then draw the jumps yourself.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the start (“5, 4, 3” for 5 − 3):</b> “Do not say 5. Jump first, then say 4 … 3 … 2.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says a subtraction. Partner B circles the start, jumps back and says “I start on ___. I jump back ___. I land on ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Jumps forwards (Khadija):</b> “Take away means go back.”</li><li><b>Mixes up the numbers:</b> “The first number is where we start. The second is how many jumps.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a number track and counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the start, jump back, read the landing number. Leave the ★★★ problems until jumping back is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Circle 9, 3 jumps back: 9 − 3 = 6. Shows: circles, jumps back and writes the sentence.</li><li>The jumps show 8 − 3: the answer is 5. Shows: the landing number is the answer.</li></ul>
<h4>Show call</h4><p>Show 8 − 3 with Mo landing on 6: “Do you agree? How do you know?” (No: Mo counted the start. 8 − 3 = 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I start on ___. I jump back ___. I land on ___.”</p><h4>Support</h4><p>A floor number line, a number track and counters.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “This line is the longest.”",
    tier2="Touch each counter once; lay a pencil along each line; count forwards on the hundred square from 27; count the tens along the line: 10, 20, 30.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count backwards from 8.", steps=["Read 8, 7, 6.", "Say the number before 6: 5.", "Write 5."],
        tools=[{"k": "numbertrack", "from": 8, "to": 5, "hide": [5], "marker": 8}],
        point="Count backwards: each number is 1 less.", ell="Point down for “backwards”. Choral count.", tier2="Move a counter back along a number track.",
        watch="Writing 7 or 4. Response: “Say it again: 8, 7, 6 … what comes next?”",
        stuck="Gate: if counting back is shaky, practice on a number track before the number line."),
    _gd(intro="In this problem we find 6 on the number line.", steps=["Put your finger on 0.", "Count along: 1, 2, 3, 4, 5, 6.", "Circle 6."],
        tools=[NL(6)],
        point="Each number has its own place on the line, in order.", ell="Frame: “I see 6.”", tier2="Count along with a finger from 0.",
        watch="Circling 9 (turned 6). Response: “Count from 0 to 6.”"),
    _gd(intro="In this problem we cross out 2 of 7 counters.", steps=["Count all: 7.", "Cross out 2.", "Count the counters left: 5.", "Write 5."],
        tools=[{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}],
        point="Take away: cross out, then count what is left (last lesson).", ell="Frame: “There are 5 left.”", tier2="Real counters; take 2 into a cup.",
        watch="Counting the crossed out. Response: “Those are gone. Count the ones left.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number line, count back, take away.",
                       point="Taking away on a number line is jumping back: each jump is 1 taken away, so the landing number is what is left.",
                       ell="Pre-teach 3 words. Walk back on a floor number line for “count back”. Point to − and say “take away”.",
                       student="“I start on ___. I jump back ___. I land on ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: take 3 counters off a row of 7, then show the same as 3 jumps back from 7.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 7 − 3 on the number line.",
        steps=["Circle 7: the start.", "Jump back 1: land on 6. Say “1”.", "Jump back 2 more: 5, 4. Say “2, 3”.", "3 jumps: stop. I land on 4.", "Write 4."],
        tools=[NL(7, 3)],
        point="7 − 3 means start on 7 and take 3 away: 3 jumps back. Each jump is 1 taken away.", say="“I start on 7. I jump back 3. I land on 4.”", student="“7 − 3 = 4.”",
        ell="Point to − and say “take away”. Students echo the stem.", tier2="Walk it on a floor number line.",
        watch="Counting 7 as a jump. Response: “7 is where we start. Jump first, then count.”"),
    _gd(intro="In this problem we find 8 − 5 on the number line.",
        steps=["Circle 8.", "Jump back 5. Count each jump on a finger.", "Land on 3.", "Write 8 − 5 = 3."],
        tools=[NL(8, 5)],
        point="Count the jumps, not the numbers. 5 fingers for 5 jumps.", say="“Jump, then count: 1, 2, 3, 4, 5. I land on 3.”", student="“I start on 8. I jump back 5. I land on 3.”",
        ell="Hold up a finger for each jump. Frame: “I land on ___.”", tier2="Cover the numbers to the right of 8 with a card.",
        watch="Landing on 4 (counting the start). Response: “Do not count 8. Jump first.”"),
    _gd(intro="In this problem we draw the jumps for 6 − 2.",
        steps=["Circle 6.", "Draw 1 jump back to 5.", "Draw 1 jump back to 4.", "2 jumps: land on 4. Write 4."],
        tools=[NL(6, 2)],
        point="We draw one arc for each one taken away, going left.", say="“Draw a jump back. Where do you land?”", student="“6 − 2 = 4.”",
        ell="Show “back” with your thumb over your shoulder.", tier2="Hop a counter along the line first, then draw.",
        watch="Drawing jumps to the right. Response: “Take away goes back: to the smaller numbers.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find 5 − 4.",
        steps=["Circle 5.", "Count the jumps back: 4.", "Land on 1.", "Write 1."],
        tools=[NL(5, 4)],
        point="4 jumps back from 5: only 1 is left.", say="“How many jumps? Where do you land?”", ell="Partners say the stem together.", tier2="Count jumps on fingers.",
        watch="Writing 9. Response: “Did we jump back or forwards?”"),
    _gd(intro="In this problem we check Khadija: 5 − 2 = 7.",
        steps=["Circle 5.", "Jump back 2: 4, 3.", "Land on 3, not 7.", "Circle False. Write 3."],
        tools=[NL(5, 2)],
        point="Take away makes the number smaller, so the answer must be less than 5.", say="“Khadija jumped forwards. Which way is take away?”", student="“False. 5 − 2 = 3.”",
        ell="Thumbs down for false. Frame: “Khadija is wrong. The answer is 3.”", tier2="Forced choice: “Is it 7 or 3?”",
        watch="Agreeing with Khadija. Response: “Is 7 more or less than 5? Take away makes it less.”"),
    _gd(intro="In this problem we write the subtraction for the jumps.",
        steps=["Find the start: 10.", "Count the jumps: 4.", "Find where they land: 6.", "Write 10 − 4 = 6."],
        tools=[NL(10, 4)],
        point="The start is the first number, the jumps are the number taken away, the landing number is the answer.", say="“Where does it start? How many jumps? Where does it land?”",
        ell="Point to start, jumps, land as you say each word.", tier2="Give the frame “10 − ___ = ___” with 10 filled.",
        watch="Writing 10 − 6 = 4. Response: “Count the jumps. Is it 4 or 6?”"),
    _gd(intro="In this problem Saad has 4 stickers and gives 2 away.",
        steps=["Saad starts with 4: circle 4.", "2 go away: jump back 2.", "Land on 2.", "Write 4 − 2 = 2."],
        tools=[NL(4, 2), {"k": "counters", "n": 4}],
        point="A story becomes a number line: start, take away, left.", say="“How many at the start? How many go away? How many are left?”",
        ell="Act it out with real stickers. Frame: “Saad has 2 stickers left.”", tier2="Give 4 counters; take 2 away; check on the line.",
        watch="Writing 6 (adding). Response: “Saad gives them away. Does Saad have more or fewer?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find 6 − 4.", point="Count 4 jumps back from 6.",
        steps=["Circle is on 6.", "Count the 4 jumps back.", "Land on 2.", "Write 2."], tools=[NL(6, 4)],
        tell="“The answer is where the last jump lands.”", ell="Say the stem to a partner before writing.", tier2="Count jumps on fingers.",
        watch="Writing 4. Response: “4 is the jumps. Where do you land?”"),
    _gd(intro="In this problem we find 9 − 2.", point="2 jumps back from 9.",
        steps=["Start on 9.", "Count the 2 jumps back: 8, 7.", "Land on 7.", "Write 7."], tools=[NL(9, 2)],
        tell="“Do not count 9. Jump first.”", ell="Frame: “I land on 7.”", tier2="Cover 10 with a finger so they start at 9.",
        watch="Writing 8. Response: “That is 1 jump. Count 2 jumps.”"),
    _gd(intro="In this problem we write the subtraction for 7 jumps from 8.", point="Read the line: start, jumps, land.",
        steps=["Find the start: 8.", "Count the jumps: 7.", "Find the landing number: 1.", "Write 8 − 7 = 1."], tools=[NL(8, 7)],
        tell="“The first number is the circled one.”", ell="Point and say: start, jumps, land.", tier2="Give the frame with 8 written.",
        watch="Writing 8 − 1 = 7. Response: “How many jumps are there? Count them.”"),
    _gd(intro="In this problem we draw 3 jumps back from 6.", point="★★ Draw one arc for each one taken away.",
        steps=["Circle 6.", "Draw 3 jumps back: 5, 4, 3.", "Land on 3.", "Write 3."], tools=[NL(6, 3)],
        tell="“Draw small jumps, 1 number each time, going left.”", ell="Frame: “I start on 6. I jump back 3. I land on 3.”", tier2="Hop a counter first, then draw.",
        watch="Big jumps over 2 numbers. Response: “Each jump goes to the next number.”"),
    _gd(intro="In this problem we draw 8 jumps back from 10.", point="★★ Many jumps: count them on your fingers.",
        steps=["Circle 10.", "Draw 8 jumps back, 1 finger each.", "Land on 2.", "Write 2."], tools=[NL(10, 8)],
        tell="“Hold up a finger for every jump.”", ell="Count jumps aloud with a partner.", tier2="Use a number track and a counter.",
        watch="Stopping after 7 jumps. Response: “Count your arcs. Is it 8?”"),
    _gd(intro="In this problem we take all 7 away.", point="★★ Take away all of it: none are left, 0.",
        steps=["Circle 7.", "Draw 7 jumps back.", "Land on 0.", "Write 0."], tools=[NL(7, 7)],
        tell="“0 is a number on the line. You can land on it.”", ell="Show an empty hand: “0, none left.”", tier2="7 counters: take all 7 away.",
        watch="Writing 7 or 1. Response: “Where does the last jump land? Read it: 0.”"),
    _gd(intro="In this problem we check Tiny: 6 − 2 = 5.", point="★★★ Tiny counted the start. The start is not a jump.", reveals="Spots counting the start. Skip if overloaded.",
        steps=["Circle 6.", "Jump back 2: 5, 4.", "Land on 4, not 5.", "Circle False. Write 4."], tools=[NL(6, 2)],
        tell="“Do not count 6. Jump first, then say the number.”", ell="Frame: “Tiny is wrong. 6 − 2 = 4.”", tier2="Walk it on the floor line.",
        watch="Agreeing with Tiny. Response: “Show me the 2 jumps. Where do you land?”"),
    _gd(intro="In this problem we find the start: ___ − 5 = 4.", point="★★★ Work back: we land on 4 after 5 jumps back, so we started 5 more than 4.", reveals="Uses the inverse. Skip if overloaded.",
        steps=["Circle 4: where we land.", "Count forwards 5 jumps: 5, 6, 7, 8, 9.", "The start is 9.", "Check: 9 − 5 = 4."], tools=[NL(9, 5)],
        tell="“Start at the end. Jump forwards to find the start.”", ell="Frame: “The start is 9.”", tier2="Try a start: 9. Jump back 5. Do you land on 4?",
        watch="Writing 1 (4 − 5 mixed). Response: “The box is the start. Count forwards from 4.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we circle 9 and jump back 3.", steps=["Circle 9.", "Draw 3 jumps back.", "Land on 6. Write 6."], tools=[NL(9, 3)],
        point="Circle, jump back, write the sentence.", reveals="6. Students who write 7 counted the start.", ell="Read the question aloud.",
        tier2="Read aloud; allow a number track.", watch="Landing on 7. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem the jumps show 8 − 3.", steps=["Find where the last jump lands.", "It lands on 5.", "Circle 5."], tools=[NL(8, 3)],
        point="The landing number is the answer: after 3 are taken away from 8, 5 are left.", reveals="5. Students who circle 3 read the jumps, not the landing number.", ell="Read aloud: “Circle the answer.”",
        tier2="Read aloud; let them trace the jumps with a finger.", watch="Circling 3. Note it for tomorrow."),
]): p["guide"] = g
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

# QA (g6): a command verb for the shared warm-up helper's question (warrow)
import json as _json
L["warm4"] = _json.loads(_json.dumps(L["warm4"]).replace("What number is the arrow on?", "Write the number the arrow is on."))
L["warm"] = _json.loads(_json.dumps(L["warm"]).replace("What number is the arrow on?", "Write the number the arrow is on."))

from defs._yb01 import wide3 as _wide3
_wide3(L)

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def J(a, b, say):
    """a − b by jumping back: a floor number line and counters, then the drawn jumps."""
    c = a - b
    return S(["Stand on " + str(a) + " on a floor number line.", "Step back " + str(b) + ", 1 step for each one taken away. Count the steps.", "Say where you land: " + str(c) + "."],
             ["Ring " + str(a) + " on a 0 to 10 line.", "Draw " + str(b) + " small jumps to the left, 1 number each.", "The last jump lands on " + str(c) + "."],
             say, [NL(a, b), {"k": "counters", "n": a}, {"k": "numbertrack", "from": a, "to": 0, "marker": a}])


add_support(L, {
    "prereq": [
        S(["Build towers of 8, 7 and 6 cubes.", "Take 1 more cube off: 5."], ["Draw the track 8, 7, 6, ___.", "Hop back 1 box: 5."], "“Back 1 is 1 less: 5.”", [{"k": "numbertrack", "from": 8, "to": 4, "hide": [5], "marker": 6}]),
        S(["Walk along a floor number line from 0.", "Count each step: 1 to 6. Stop on 6."], ["Point to 0 on the line.", "Count along to 6. Ring it."], "“Count from 0. Each number has its own place.”", [NL(6)]),
        S(["Put 7 counters in a row.", "Take 2 into a cup. Count the rest: 5."], ["Draw 7 dots.", "Cross out 2. Count the rest: 5."], "“The crossed out ones are gone. Count what is left.”",
          [{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}]),
    ],
    "ido": [
        J(7, 3, "“I start on 7. I jump back 3. I land on 4.”"),
        J(8, 5, "“Do not count 8. Jump first: 1, 2, 3, 4, 5. I land on 3.”"),
        J(6, 2, "“1 jump for each one taken away. 6 − 2 = 4.”"),
    ],
    "wedo": [
        J(5, 4, "“4 jumps back from 5: only 1 is left.”"),
        J(5, 2, "“Take away goes back. 5 − 2 = 3, not 7.”"),
        J(10, 4, "“Start 10, 4 jumps, land on 6: 10 − 4 = 6.”"),
        S(["Give 4 stickers (or counters). Give 2 away.", "Count what is left: 2.", "Step back 2 from 4 on a floor line: land on 2."], ["Ring 4 on the line.", "Draw 2 jumps back. Land on 2."],
          "“Saad gives 2 away: fewer. 4 − 2 = 2.”", [NL(4, 2), {"k": "counters", "n": 4}]),
    ],
    "youdo": [
        J(6, 4, "“The answer is where the last jump lands: 2.”"),
        J(9, 2, "“2 jumps back from 9: 8, 7.”"),
        J(8, 7, "“Start 8, 7 jumps, land on 1.”"),
        J(6, 3, "“3 jumps back from 6: 5, 4, 3.”"),
        J(10, 8, "“1 finger for each jump. 8 jumps from 10 land on 2.”"),
        J(7, 7, "“All 7 taken away: none left. We land on 0.”"),
        J(6, 2, "“Tiny counted 6 as a jump. Jump first: 5, 4.”"),
        S(["Stand on 4 on a floor number line: where we land.", "Step forwards 5: 5, 6, 7, 8, 9.", "Check: from 9 step back 5 to 4."], ["Ring 4 on the line.", "Draw 5 jumps to the right. Land on 9."],
          "“We landed on 4 after 5 jumps back, so we started on 9.”", [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, {"at": 9, "show": "?"}],
                                                                    "jumps": [[4 + i, 5 + i, ""] for i in range(5)]}]),
    ],
    "exit": [
        J(9, 3, "“Ring 9, jump back 3, land on 6.”"),
        J(8, 3, "“The landing number is the answer: 5.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count 10 counters.", steps=["Touch each counter.", "Say one number for each.", "Write 10."],
        point="The last number we say tells how many: 10.", ell="Frame: “There are 10 counters.”", tier2="Move each counter onto a ten frame.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 10, "rows": 7}, {"k": "tenframe", "count": 10}],
        support=S(["Put 10 counters on a ten frame, 1 at a time.", "The frame is full: 10."], ["Draw 10 dots.", "Tick each dot as you count."], "“A full ten frame is 10.”", [{"k": "tenframe", "count": 10}])),
    _gd(intro="In this box we find the longest line.", steps=["Look at the 3 lines.", "Line up the starts.", "Circle the one that goes furthest."],
        point="When the starts line up, the longest line goes furthest.", ell="Frame: “This line is the longest.”", tier2="Lay cubes along each line.",
        watch="Circling the shortest. Response: “Longest goes furthest.”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "red"}, {"name": "middle", "len": 4, "color": "blue"}, {"name": "bottom", "len": 9, "color": "green"}]}],
        support=S(["Lay 3 strings like the lines.", "Line up the starts. Find the one that goes furthest."], ["Draw the 3 lines from the same start.", "Ring the longest."], "“Line up the start. The longest goes furthest.”",
                  [{"k": "unitmeasure", "mode": "length", "units": True, "items": [{"name": "top", "len": 6, "color": "red"}, {"name": "middle", "len": 4, "color": "blue"}, {"name": "bottom", "len": 9, "color": "green"}]}])),
    _gd(intro="In this box we count forwards to 30.", steps=["Read 27, 28, 29.", "After 29 comes a new ten: 30.", "Write 30."],
        point="After 9 ones we make a new ten: 2 tens and 9, then 3 tens.", ell="Frame: “After 29 comes 30.”", tier2="Count on along a hundred square from 27.",
        watch="Writing 20 or 210. Response: “2 tens and 9 ones, 1 more makes 3 tens.”", tools=[{"k": "numbertrack", "from": 26, "to": 31, "hide": [30], "marker": 29}],
        support=S(["Show 2 tens and 9 ones.", "Add 1 one: 10 ones make a new ten. 3 tens: 30."], ["Draw the track 27, 28, 29, ___.", "Hop on 1: 30."], "“1 more than 29 is 30.”",
                  [{"k": "bundles", "tens": 2, "ones": 9}, {"k": "hundred", "window": [21, 40], "shade": [29]}])),
    _gd(intro="In this box we read a number line in tens.", steps=["Count the tens along the line: 10, 20, 30.", "Stop at the arrow.", "Write 30."],
        point="Each mark is 1 more ten: 0, 10, 20, 30.", ell="Frame: “The arrow is on 30.”", tier2="Count bundles of 10 straws: 10, 20, 30.",
        watch="Writing 3. Response: “Each mark is 10. Count in tens.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 30, "show": "?"}]}],
        support=S(["Lay 3 bundles of 10 straws in a line.", "Count in tens: 10, 20, 30."], ["Draw a line with marks 0, 10, 20, 30.", "Hop 3 tens from 0: 30."], "“3 tens is 30.”",
                  [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, ""], [10, 20, ""], [20, 30, ""]]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Subtraction as jumps back on a 0 to 10 number line (the lesson's model: ring the start, 1 jump back for each one
# taken away, read where you land) first; the floor number track walked back (the concrete twin) second; the take-away
# itself in a ten frame (cross out the same number) third, so the jumps are seen as "taking away".
from lessons import set_best, set_support_tools  # noqa: E402
NB = lambda a, b, q=True: {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [a] + ([{"at": a - b, "show": "?", "answer": a - b}] if q else [a - b]), "jumps": [[a - i, a - i - 1, ""] for i in range(b)]}
TB = lambda a: {"k": "numbertrack", "from": a, "to": 0, "marker": a}
TF = lambda a: {"k": "tenframe", "count": a}
JB = lambda a, b: [NB(a, b), TB(a), TF(a)]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "countmat", "n": 10, "kind": "cube", "layout": "array"}, {"k": "fingers", "n": 10}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "red"}, {"name": "middle", "len": 4, "color": "blue"}, {"name": "bottom", "len": 9, "color": "green"}]}, {"k": "cube", "towers": [6, 4, 9]}],
        [{"k": "numbertrack", "from": 26, "to": 31, "hide": [30], "marker": 29}, {"k": "bundles", "tens": 2, "ones": 9}, {"k": "hundred", "window": [21, 40], "shade": [29], "hide": [30]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}]}, {"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "multiples": 10}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 8, "to": 4, "hide": [5], "marker": 6}, {"k": "cube", "towers": [8, 7, 6]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 7, "-1"], [7, 6, "-1"], [6, 5, "-1"]]}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, {"k": "cube", "n": 6}],
        [TF(7), {"k": "counters", "n": 7, "rows": 7}, NB(7, 2)],
    ],
    "ido": [JB(7, 3), JB(8, 5), JB(6, 2)],
    "wedo": [JB(5, 4), [NB(5, 2), {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5, 7], "jumps": [[5, 6, ""], [6, 7, ""]]}, TB(5)],
             [NB(10, 4, False), TB(10), TF(10)], [NB(4, 2), {"k": "storymat", "scene": "plate", "item": "sticker", "start": 4, "change": 2, "action": "leave", "answer": 2}, TF(4)]],
    "youdo": [JB(6, 4), JB(9, 2), [NB(8, 7, False), TB(8), TF(8)], JB(6, 3), JB(10, 8), JB(7, 7), JB(6, 2),
              [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, {"at": 9, "show": "?", "answer": 9}], "jumps": [[4, 5, ""], [5, 6, ""], [6, 7, ""], [7, 8, ""], [8, 9, ""]]},
               {"k": "partwhole", "whole": "?", "parts": [5, 4], "answer": 9}, {"k": "equationbalance", "left": "? − 5", "right": "4", "show": "cubes", "answer": 9}]],
    "exit": [JB(9, 3), JB(8, 3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "cube", "towers": [6, 4, 9]}, {"k": "unitmeasure", "mode": "length", "units": True, "items": [{"name": "top", "len": 6, "color": "red"}, {"name": "middle", "len": 4, "color": "blue"}, {"name": "bottom", "len": 9, "color": "green"}]}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "numbertrack", "from": 27, "to": 30, "hide": [30]}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, ""], [10, 20, ""], [20, 30, ""]]}),
    ],
    "prereq": [({"k": "cube", "towers": [8, 7, 6]}, {"k": "numbertrack", "from": 8, "to": 4, "hide": [5]}), ({"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [6]}),
               ({"k": "counters", "n": 7, "rows": 7}, TF(7))],
    "ido": [(TB(7), NB(7, 3)), (TB(8), NB(8, 5)), (TB(6), NB(6, 2))],
    "wedo": [(TB(5), NB(5, 4)), (TB(5), NB(5, 2)), (TB(10), NB(10, 4)), ({"k": "counters", "n": 4, "rows": 4}, NB(4, 2))],
    "youdo": [(TB(6), NB(6, 4)), (TB(9), NB(9, 2)), (TB(8), NB(8, 7)), (TB(6), NB(6, 3)), (TB(10), NB(10, 8)), (TB(7), NB(7, 7)), (TB(6), NB(6, 2)),
              ({"k": "numbertrack", "from": 0, "to": 10, "marker": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4, 9], "jumps": [[4, 5, ""], [5, 6, ""], [6, 7, ""], [7, 8, ""], [8, 9, ""]]})],
    "exit": [(TB(9), NB(9, 3)), (TB(8), NB(8, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to the longest line.', at='bottom', correct_when='Points to the bottom line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top', 'len': 6, 'color': 'red'}, {'name': 'middle', 'len': 4, 'color': 'blue'}, {'name': 'bottom', 'len': 9, 'color': 'green'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'numbertrack', 'from': 26, 'to': 31, 'hide': [30], 'marker': 29}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 30, 'show': '?', 'answer': 30}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 8, 'to': 4, 'hide': [5], 'marker': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6 circled', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 7 − 3 = 4. I land on 4.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [7, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[7, 6, ''], [6, 5, ''], [5, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 8 − 5 = 3. I land on 3.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='build', prompt='Use a counter on the number line to show 2 jumps back.', correct_when='Builds it: Jumps 6 to 5 to 4. 6 − 2 = 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[6, 5, ''], [5, 4, '']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 5 − 4 = 1', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [5, {'at': 1, 'show': '?', 'answer': 1}], 'jumps': [[5, 4, ''], [4, 3, ''], [3, 2, ''], [2, 1, '']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Khadija jumped forwards. 5 − 2 = 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [5, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[5, 4, ''], [4, 3, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 10 − 4 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [10, 6], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 4 − 2 = 2. Saad has 2 stickers left.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [4, {'at': 2, 'show': '?', 'answer': 2}], 'jumps': [[4, 3, ''], [3, 2, '']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 6 − 4 = 2', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 2, 'show': '?', 'answer': 2}], 'jumps': [[6, 5, ''], [5, 4, ''], [4, 3, ''], [3, 2, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 9 − 2 = 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 7, 'show': '?', 'answer': 7}], 'jumps': [[9, 8, ''], [8, 7, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 8 − 7 = 1', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, 1], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, ''], [3, 2, ''], [2, 1, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 6 − 3 = 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 3, 'show': '?', 'answer': 3}], 'jumps': [[6, 5, ''], [5, 4, ''], [4, 3, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 10 − 8 = 2', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [10, {'at': 2, 'show': '?', 'answer': 2}], 'jumps': [[10, 9, ''], [9, 8, ''], [8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, ''], [3, 2, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[0, 1], answer=0, correct_when='Points to or taps 0: 7 − 7 = 0', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [7, {'at': 0, 'show': '?', 'answer': 0}], 'jumps': [[7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, ''], [3, 2, ''], [2, 1, ''], [1, 0, '']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Tiny counted the start. 6 − 2 = 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[6, 5, ''], [5, 4, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. 9 − 5 = 4 (start on 4, count on 5 to 9)', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [4, {'at': 9, 'show': '?', 'answer': 9}], 'jumps': [[4, 5, ''], [5, 6, ''], [6, 7, ''], [7, 8, ''], [8, 9, '']]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 9 − 3 = 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 6, 'show': '?', 'answer': 6}], 'jumps': [[9, 8, ''], [8, 7, ''], [7, 6, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 5, 'show': '?', 'answer': 5}], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, '']]}),
    ],
})
