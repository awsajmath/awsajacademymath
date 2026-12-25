"""Kindergarten · Add by counting on within 10.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 1 teaching slides, worksheet, answers, true or
false, TA pre-teach and TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ten frames
with the first amount red and the "more" yellow (First, Then, Now), a bar model (first amount + small boxes for the
more), and number lines with the start number ringed and one jump for each number counted on. Big and uncluttered for
SPED / ELL Kindergarten students. Year build yb31 (24 Nov): new design from the start.
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step adds within 20
(Grade 1); every problem is now within 10 (K.OA.A.2), same problem types, same models. Title "within 20" -> "within 10"
(slug kept)."""
from lessons import yes_no
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, pick, choices, wq, Wm, nc, W, kbar, done, NL, pad)
from defs._yb14_b import nl2
from defs._k_w09 import tfn
from defs._yb01 import group
from defs.k_number_bonds_to_10 import wshapes
from defs._k_picfix import first_then


def line(lo, hi, start=None, jumps=0, unit=50, fs=30, write=None, circles=None):
    """a number line lo..hi, the start ringed, `jumps` +1 jumps from the start."""
    c = (start,) if start is not None and circles is None else (circles or ())
    return nl2(lo=lo, hi=hi, start=start, jumps=jumps, step=1, circles=c, unit=unit, fs=fs, every=1,
               write=write if write is not None else (jumps == 0))


def TFR(n, add=0):
    return {"k": "tenframe", "count": n + add, "frames": 1 if n + add <= 10 else 2}


WARM4 = [
    Wm(wq("Count the balls.", group("ball", 8, s=44), "{B}"), "8", "Count the balls.", "Counting", "fluency"),
    Wm(wq("5 counters. Cross out 2. How many are left?", nc(tfn(5, take=2, cell=40, frames=1)), "{B}"), "3",
       "5 counters. Cross out 2. How many are left?", "Take away", "last week"),
    Wm(big("7 + {B} = 10"), "3", "7 + ___ = 10", "Number bonds", "last month"),
    Wm(wq("Circle the <b>triangle</b>.", wshapes("square", "tri", "circle")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
]

L = dict(
    id="K_Add_by_counting_on_within_20", slug="k-add-by-counting-on-within-20", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "counters", "numbertrack"],
    grade="Kindergarten",
    title="Add by counting on within 10",
    ican="I can add by counting on from a number.",
    ccss="K.OA.A.2, K.OA.A.1, K.CC.A.2",
    wrm="WRM Year 1 · Spring Block 2 · Step 1",
    prereq=[
        dict(q=f'Write the next number.{vis(pad(nl2(lo=4, hi=7, blanks=(7,), unit=80, fs=40, write=True), 40))}', a="7", slide="4, 5, 6, ___. What number comes next?"),
        dict(q=f'Count on. Write the next number.{vis(pad(nl2(lo=6, hi=9, blanks=(9,), unit=80, fs=40, write=True), 40))}', a="9", slide="Count on: 6, 7, 8, ___"),
        dict(q=wq("How many?", nc(tfn(7, cell=34, frames=1)), "{B}"), a="7", slide="5 on the top row and 2 more. How many?"),
    ],
    intro=dict(
        vocab=[("count on", "start at a number, say the next numbers"), ("more", "added on"), ("in all", "all of them")],
        svg=line(3, 8, start=4, jumps=3, unit=70, fs=36),
        rule="Start on the first number. Do not count it again. Say the next number. One jump for each more.",
        stem="To work out ___ + ___, I will count on from ___.",
    ),
    ido=[
        dict(prompt="First 5 cars. Then 3 more cars. How many now?", svg=nc(tfn(5, add=3, cell=46, frames=1)),
             work=big("5 + 3 = {B}"), a="8",
             notes="SAY: “First 5 red. Then 3 more yellow.” Touch the red: “5.” Count on the yellow: “6, 7, 8.” “Now there are 8.” 5 + 3 = 8."),
        dict(prompt="First Sara has 4 candies. Then Sara gets 3 more. How many now?", svg=line(3, 8, start=4, jumps=3, unit=70, fs=36),
             work=fr("I count on from {B}.") + big("4 + 3 = {B}"), a="I count on from 4. 4 + 3 = 7.",
             notes="Touch 4: “I will count on from 4.” Do not say 4 again. Jump and say: “5, 6, 7.” 3 jumps. “Sara has 7 candies.”"),
        dict(prompt="Ali has 6 marbles. Then Ali gets 3 more. How many now?", svg=kbar(6, 3),
             work=big("6 + 3 = {B}"), a="9",
             notes="Point to the blue part: “6. Keep it in your head.” Touch each yellow box: “7, 8, 9.” “Ali has 9 marbles.”"),
    ],
    wedo=[
        dict(prompt="Count on from 6. Find 6 + 4.", svg=line(5, 10, start=6, jumps=4, unit=70, fs=36), work=big("6 + 4 = {B}"), a="10",
             notes="Partners touch 6, then jump together: “7, 8, 9, 10.” 6 + 4 = 10."),
        dict(prompt="Ring 3. Draw 4 jumps. Find 3 + 4.", svg=line(2, 8, unit=66, fs=36, write=True, circles=(3,)),
             work=big("3 + 4 = {B}"), a="7",
             notes="Partner A draws the jumps, partner B counts: “4, 5, 6, 7.” 3 + 4 = 7."),
        dict(prompt="Joud starts at 2. Khadija starts at 7. They find 2 + 7. Who makes fewer jumps?",
             work=big("2 + 7 = {B}") + fr(pick("Joud", "Khadija")), a="9. Khadija (2 jumps, not 7).",
             notes="Both answers are 9. ASK: “Who counts fewer?” Khadija starts at 7 and counts 2. “Start at the greater number: fewer jumps.”"),
        dict(prompt="Mo and Rashid find 5 + 4. Who is correct?",
             svg=nc(line(4, 10, start=5, jumps=4, unit=60, fs=34)),
             work=fr("Mo: 5, 6, 7, 8") + fr("Rashid: 6, 7, 8, 9") + fr(pick("Mo", "Rashid")), a="Rashid. 5 + 4 = 9.",
             notes="ASK: “Mo said 5 first. Is that a jump?” No. “The first jump lands on 6.” Rashid is correct: 9."),
    ],
    youdo=[
        dict(stars=1, prompt="First 6 children on the bus. Then 2 more get on. How many now?",
             svg=nc(tfn(6, add=2, cell=40, frames=1)), work=big("6 + 2 = {B}"), a="8"),
        dict(stars=1, prompt="Count on from 7. Find 7 + 2.", svg=line(6, 10, start=7, jumps=2, unit=76, fs=36),
             work=big("7 + 2 = {B}"), a="9"),
        dict(stars=1, prompt="Saad has 5 shells. Then Saad gets 2 more. How many now?", svg=kbar(5, 2),
             work=big("5 + 2 = {B}"), a="7"),
        dict(stars=2, prompt="Ring 4. Draw 4 jumps. Find 4 + 4.", svg=line(3, 9, unit=66, fs=36, write=True, circles=(4,)),
             work=big("4 + 4 = {B}"), a="8"),
        dict(stars=2, prompt="Find 6 + 3. Circle the answer.", work=choices([8, 9, 10]), a="9"),
        dict(stars=2, prompt="Circle the greater number. Count on from it. Find 2 + 5.",
             work=fr(pick("2", "5")) + big("2 + 5 = {B}"), a="5. 2 + 5 = 7."),
        dict(stars=3, prompt="Ali says: “6 + 3 = 8. I count 6, 7, 8.” Is Ali correct?",
             work=yes_no() + big("6 + 3 = {B}"), a="No. Start on 6, then say 7, 8, 9. 6 + 3 = 9."),
        dict(stars=3, prompt="Count on to find the missing number.", svg=line(4, 9, unit=70, fs=36, write=True, circles=(5, 8)),
             work=big("5 + {B} = 8"), a="3"),
    ],
    exit=[
        dict(wide=True, prompt="Count on from 7. Find 7 + 3.", svg=line(6, 10, start=7, jumps=3, unit=76, fs=36), work=big("7 + 3 = {B}"), a="10"),
        dict(wide=True, prompt="First 2 birds. Then 6 more come. Circle the greater number. Count on from it.",
             svg=first_then("bird", 2, 6), work=fr(pick("2", "6")) + big("2 + 6 = {B}"), a="6. 2 + 6 = 8."),
    ],
)
L["student_intro"] = "In this lesson we will add by counting on. We start on a number and say the next numbers."
finish_warm(L, WARM4, "Touch each ball as you count; cross out 2 real counters; count on from 7 to 10 with fingers; trace each shape.")

# ---------- Guide D (Y1 Spr B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 1 · Add by counting on within 20 (adapted: within 10)"
L["guide_url"] = "https://drive.google.com/file/d/1sg6ll2w2CroCpErqbABbv9h8ZZubuHVC/view"
L["guide"] = guide(
    one="We add by counting on from one number, not counting all: “To work out ___ + ___, I will count on from ___.”",
    dnm="keep the first number. Do not say it again: the first jump is the NEXT number (6 + 4: 7, 8, 9, 10).",
    model="First, Then, Now ten frames, then a bar model, then the 0 to 10 number line with the start ringed and one jump for each more.",
    avoid="Counting all from 1. Numbers past 10 (adding within 20 is Grade 1). Counting the start number as “one”.",
    strands=["counting (fluency)", "take away (last week)", "number bonds (last month)", "shape (last term)"],
    checks=["Say the number after 6: 7.", "Count on: 6, 7, 8, 9.", "5 on the top row and 2 more: 7."],
    gate="if a child restarts at 1, stop. “Start at 4. Say the next 3 numbers.” Run the instructional assistant pre-teach (First, Then, Now with ten frames) before any adding.",
    vocab=[("count on", "start at a number, say the next numbers"), ("more", "added on"), ("in all", "all of them")],
    words=["“First there were ___. Then ___ more. What is the calculation?”", "“Which number will you count on from?”",
           "“Touch the start. Now say the NEXT number.”", "“Is it quicker to start at 2 or at 7? Why?”"],
    routine="See it → touch the start → say the next number → count on, one jump each → write it.",
    route=["First, Then, Now: 5 cars, then 3 more: count on from 5.", "Number line: ring 4, jump 3 times: 7.",
           "Bar model: 6 in the bar, count on the 3 yellow boxes: 9.", "Start at the greater number: fewer jumps."],
    ido_watch=["<b>Counts the start as one (4, 5, 6):</b> “Touch 4. Your first jump lands on 5.”",
               "<b>Counts all from 1:</b> “Keep 4 in your head. Count only the 3 more.”"],
    talk="Partner A touches the start number and says it. Partner B counts on, one jump each. Swap.",
    wedo_watch=["<b>Loses track of jumps:</b> hold up one finger for each jump.", "<b>Starts at the smaller number every time:</b> “Which is greater? Start there.”"],
    stuck="Put the start number on a card in their hand. Count only the more on fingers. Then check on the line.",
    indep="Check every child's first ★ problem within 2 minutes. Number lines and ten frames on the tables. Read each problem aloud.",
    skip="Protect: count on from a given number with the line or bar. Leave the ★★★ problems (Ali's error, missing number) for later.",
    exits=["7 + 3 = 10 on the line: counts on, one jump each.", "Counts on from 6 (the greater number): 8."],
    show="Show 5 + 4 on the line. Mo says 5, 6, 7, 8. Rashid says 6, 7, 8, 9. “Who counted on correctly?” (Rashid: 9.)",
    stems="“To work out ___ + ___, I will count on from ___.” “I start on ___ and count on: ___, ___, ___.” “Now there are ___ in all.”",
    support="0 to 10 number line, a ten frame with red and yellow counters, a bead string.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: count on, more, in all.",
                      point="The first group is already counted, so we keep that number and only count the more. The last number we say is how many in all.",
                      ell="Pre-teach 3 words: count on (finger walks forward), more (hands add), in all (arms around all).",
                      student="“To work out 4 + 3, I will count on from 4.” Choral, partner, alone.",
                      tier2="Number line on the desk. Ring the start number first. One finger up for each jump.")

attach(L, {
    "prereq": [
        N("In this problem we say the next number.", "The next number is 1 more.",
          ["Read: 4, 5, 6.", "Say the next number: 7.", "Write 7."],
          "Frame: “After 6 comes ___.”", "Point along a number track.",
          "Writing 6 again. Response: “What comes after 6?”", tools=[{"k": "numbertrack", "from": 0, "to": 10}]),
        N("In this problem we count on from 6.", "We keep going from 6: each number is 1 more.",
          ["Touch 6.", "Say 7, 8.", "The next number is 9.", "Write 9."],
          "Choral count with a clap on each number.", "Point to each tick mark as you count.",
          "Starting again at 1. Response: “Start at 8. What comes next?”", tools=[NL(5, 10)],
          stuck="Gate: if counting on is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we count a ten frame.", "The top row is 5, so we count on from 5.",
          ["The top row is 5.", "Count on: 6, 7.", "Write 7."],
          "Frame: “5 and 2 more is ___.”", "Real ten frames and counters.",
          "Counting every counter from 1. Response: “The top row is 5. Start there.”", tools=[TFR(7)]),
    ],
    "ido": [
        N("In this problem cars park in a parking lot.", "First 5, then 3 more: we keep the 5 and count on the 3.",
          ["Touch the red: 5.", "Count on the yellow: 6, 7, 8.", "Now there are 8.", "5 + 3 = 8."],
          "Act it out: 5 toy cars, then 3 more.", "Real ten frame with red and yellow counters.",
          "Counting all 8 from 1. Response: “We know there are 5. Count on.”", say="“First 5. Then 3 more. Now 8.”",
          student="“To work out 5 + 3, I will count on from 5.”", tools=[TFR(5, 3)]),
        N("In this problem Sara gets more candies.", "Each jump is 1 more. 3 jumps from 4 land on 7.",
          ["Ring 4.", "Jump and say: 5, 6, 7.", "3 jumps.", "4 + 3 = 7."],
          "Frame: “I will count on from 4.”", "Hold up one finger for each jump.",
          "Saying 4 as the first jump (gets 6). Response: “Touch 4. The first jump lands on 5.”",
          student="“To work out 4 + 3, I will count on from 4.”", tools=[NL(0, 10)]),
        N("In this problem Ali gets more marbles.", "The bar shows the first amount and the more: 6 and 3 more make 9.",
          ["The blue part is 6.", "Touch each yellow box: 7, 8, 9.", "6 + 3 = 9."],
          "Point to the blue part: “first”. Point to the yellow: “more”.", "Real cubes: a stick of 6, then 3 loose.",
          "Counting the blue as 1. Response: “The blue part is 6.”", tools=[NL(0, 10), {"k": "counters", "n": 9}]),
    ],
    "wedo": [
        N("In this problem we count on from 6.", "4 jumps from 6 land on 10.",
          ["Touch 6.", "Jump: 7, 8, 9, 10.", "6 + 4 = 10."],
          "Partners say the numbers together.", "Finger on the line.",
          "Saying 6, 7, 8, 9. Response: “Where does the first jump land?”", tools=[NL(0, 10)]),
        N("In this problem we draw the jumps.", "We draw one jump for each more: 4 jumps from 3 land on 7.",
          ["3 is ringed.", "Draw 4 jumps.", "Say: 4, 5, 6, 7.", "3 + 4 = 7."],
          "Frame: “I will count on from 3.”", "Count the jumps on fingers.",
          "Drawing 3 or 5 jumps. Response: “Count your jumps. How many?”", tools=[NL(0, 10)]),
        N("In this problem Joud and Khadija start at different numbers.", "2 + 7 and 7 + 2 are both 9. Starting at 7 means fewer jumps.",
          ["2 + 7 = 9.", "Joud counts 7 jumps.", "Khadija counts 2 jumps.", "Khadija makes fewer."],
          "Frame: “It is quicker to start at the greater number.”", "Show both on two number lines.",
          "Thinking the answers are different. Response: “Count both. Are they the same?”", tools=[NL(0, 10)]),
        N("In this problem Mo and Rashid count on.", "The start number is not a jump: the first jump lands on 6.",
          ["Touch 5.", "First jump: 6.", "4 jumps land on 9.", "Rashid is correct."],
          "Frame: “___ is correct because ___.”", "Act it out on a floor number line.",
          "Choosing Mo. Response: “Did Mo jump when Mo said 5?”", tools=[NL(0, 10)]),
    ],
    "youdo": [
        N("In this problem children get on a bus.", "★ First 6, then 2 more: count on from 6.",
          ["Touch the red: 6.", "Count on the yellow: 7, 8.", "Write 8."],
          "Frame: “I will count on from 6.”", "Real ten frames and counters.",
          "Counting all from 1. Response: “We know 6. Count on.”", tell="“Start with the red. Count on the yellow.”", tools=[TFR(6, 2)]),
        N("In this problem we count on from 7.", "★ 2 jumps from 7 land on 9.",
          ["Touch 7.", "Jump: 8, 9.", "Write 9."],
          "Say each number with a finger jump.", "Finger on the line.",
          "Writing 8 (counted 7). Response: “The first jump lands on 8.”", tell="“The ringed number is your start.”", tools=[NL(0, 10)]),
        N("In this problem Saad gets more shells.", "★ The bar shows 5 and 2 more: 7.",
          ["The blue part is 5.", "Count the yellow: 6, 7.", "Write 7."],
          "Point to “first” (blue) and “more” (yellow).", "Cubes: a stick of 5, then 2 loose.",
          "Writing 2. Response: “How many in all?”", tell="“Keep 5 in your head.”", tools=[NL(0, 10)]),
        N("In this problem we draw 4 jumps from 4.", "★★ One jump for each more: 4 jumps land on 8.",
          ["4 is ringed.", "Draw 4 jumps.", "Say 5, 6, 7, 8.", "Write 8."],
          "Frame: “I will count on from 4.”", "Count the jumps on fingers.",
          "Drawing too many jumps. Response: “How many more? Draw that many.”", tell="“Draw one jump for each more.”", tools=[NL(0, 10)]),
        N("In this problem we choose the answer.", "★★ Count on from 6: 7, 8, 9.",
          ["Start at 6.", "Count on 3.", "Land on 9.", "Circle 9."],
          "Read the choices aloud.", "Number line on the desk.",
          "Circling 8 (counted 6). Response: “Touch 6. Where is the first jump?”", tell="“Count on first. Then circle.”", tools=[NL(0, 10)]),
        N("In this problem we start at the greater number.", "★★ 5 is greater, so count on 2 from 5: 7.",
          ["Circle 5.", "Count on 2: 6, 7.", "Write 7."],
          "Frame: “5 is greater, so I count on from 5.”", "Two cube towers: 2 and 5.",
          "Counting on 5 from 2. Response: “Which is quicker?”", tell="“Find the greater number first.”", tools=[NL(0, 10)]),
        N("In this problem we check Ali's counting.", "★★★ Ali said 6 as a jump. The first jump lands on 7: 6 + 3 = 9.",
          ["Touch 6.", "Jump: 7, 8, 9.", "Ali is not correct.", "Write 9."],
          "Frame: “Ali is not correct because ___.”", "Act it out on a number line.",
          "Agreeing with Ali. Response: “Did Ali jump when Ali said 6?”", tell="“Check where the first jump lands.”",
          tools=[NL(0, 10)], reveals="Knows the start is not counted. Skip if overloaded."),
        N("In this problem we find the missing number.", "★★★ From 5 to 8 is 3 jumps, so 5 + 3 = 8.",
          ["Touch 5.", "Jump to 8: 6, 7, 8.", "Count the jumps: 3.", "Write 3."],
          "Frame: “5 and ___ more is 8.”", "Fingers up for each jump.",
          "Writing 8. Response: “How many jumps from 5 to 8?”", tell="“Count the jumps, not where you land.”",
          tools=[NL(4, 9)], reveals="Counts on to find a missing part. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we count on from 7.", "3 jumps from 7 land on 10.",
          ["Touch 7.", "Jump: 8, 9, 10.", "Write 10."],
          "Read it aloud once.", "No prompting.", "Writing 9 (counted 7). Note it for tomorrow's warm-up.",
          reveals="Counts on, one jump for each more."),
        N("In this problem birds come to a tree.", "Start at the greater number, 6, and count on 2: 8.",
          ["Circle 6.", "Count on 2: 7, 8.", "Write 8."],
          "Read it aloud once.", "No prompting.", "Circling 2. Note who does not start at the greater number.",
          reveals="Chooses the greater start and counts on."),
    ],
})
# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    """one support card; ptools (optional) replaces the problem's own tools with pre-loaded ones."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            c = dict(c)
            if "_ptools" in c: kw["tools"] = c.pop("_ptools")
            kw["support"] = c
            p["guide"] = gd(**kw)


def JL(lo, hi, start, n):
    """number line lo..hi, the start marked, n jumps of +1."""
    return {"k": "numberline", "from": lo, "to": hi, "labels": "all", "marks": [start],
            "jumps": [[start + i, start + i + 1, "+1"] for i in range(n)]}


def TR(lo, hi, start):
    return {"k": "numbertrack", "from": lo, "to": hi, "marker": start}


add_support(L, {
    "prereq": [
        S(["Put number cards 4, 5, 6 in a row.", "Point and say each one.", "Find the card that comes next: 7."],
          ["Draw a number track 4 to 7.", "Leave the last box empty.", "Say 4, 5, 6, then write 7 in it."],
          "“After 6 comes 7. The next number is 1 more.”", [TR(0, 7, 6), {"k": "numcards", "from": 4, "to": 7, "hide": [7]}],
          ptools=[{"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 6}]),
        S(["Stand on a floor number track at 6.", "Step and say 7, 8.", "One more step: 9."],
          ["Draw 4 boxes: 6, 7, 8, empty.", "Touch each box and say it.", "Write 9 in the empty box."],
          "“We keep going from 6. We do not start at 1.”", [TR(5, 10, 6)],
          ptools=[{"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?"}]}]),
        S(["Put 5 counters on the top row of a ten frame.", "Put 2 counters on the bottom row.", "Touch the top row: 5. Count on: 6, 7."],
          ["Draw a ten frame with 5 dots on top and 2 below.", "Write 5 next to the top row.", "Count on from 5 over the 2 dots: 7."],
          "“The top row is 5. Start at 5 and count on.”", [{"k": "tenframe", "count": 5, "frames": 1, "count2": 2}],
          ptools=[{"k": "tenframe", "count": 5, "frames": 1, "count2": 2}]),
    ],
    "ido": [
        S(["Put 5 red counters in a ten frame.", "Add 3 yellow counters.", "Touch the red: “5”. Count on the yellow: 6, 7, 8."],
          ["Draw 5 red dots, then 3 yellow dots.", "Write 5 under the red group.", "Write 6, 7, 8 under the yellow dots."],
          "“We already know there are 5. We only count the 3 more.”", [TR(0, 10, 5), {"k": "counters", "n": 8}]),
        S(["Hold 4 cubes in a stick (do not count them again).", "Add 3 cubes one at a time.", "Say 5, 6, 7."],
          ["Draw a number line 3 to 8.", "Ring 4.", "Draw 3 jumps and say one number for each jump: 7."],
          "“Keep 4 in your head. Each jump is 1 more.”", [JL(3, 8, 4, 3)], ptools=[JL(0, 10, 4, 3)]),
        S(["Make a stick of 6 cubes. Put 3 loose cubes beside it.", "Touch the stick: “6”.", "Touch each loose cube: 7, 8, 9."],
          ["Draw a long bar and write 6 in it.", "Draw 3 small boxes after it.", "Write 7, 8, 9 in the small boxes."],
          "“The long bar is 6. We count on the 3 more.”", [JL(0, 10, 6, 3), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3], "answer": 9}],
          ptools=[JL(0, 10, 6, 3), {"k": "counters", "n": 9}]),
    ],
    "wedo": [
        S(["Stand on 6 on a floor number line.", "Jump 4 times, saying 7, 8, 9, 10.", "Where do you land? 10."],
          ["Draw a number line 5 to 10. Ring 6.", "Draw 4 jumps.", "Write the number you land on: 10."],
          "“The first jump lands on 7, not 6.”", [JL(5, 10, 6, 4)], ptools=[JL(0, 10, 6, 4)]),
        S(["Put a counter on 3 on a number track.", "Move it 4 times, one box each time.", "Say 4, 5, 6, 7."],
          ["Draw a number line 2 to 8. Ring 3.", "Draw 4 jumps, one finger up for each.", "Land on 7."],
          "“One jump for each more. 4 more means 4 jumps.”", [JL(2, 8, 3, 4)], ptools=[JL(0, 10, 3, 4)]),
        S(["Build a tower of 2 and a tower of 7.", "Count on 7 from 2, then 2 from 7.", "Both make 9. Which was fewer counts?"],
          ["Draw two number lines.", "Line 1: start 2, 7 jumps. Line 2: start 7, 2 jumps.", "Both land on 9. Count the jumps."],
          "“Same answer. Starting at the greater number means fewer jumps.”", [JL(0, 10, 2, 7), JL(0, 10, 7, 2)],
          ptools=[JL(0, 10, 7, 2), JL(0, 10, 2, 7)]),
        S(["Stand on 5 on a floor number line.", "Say 5 without moving. Then jump and say 6, 7, 8, 9.", "Count the jumps: 4."],
          ["Draw a number line 4 to 10. Ring 5.", "Draw 4 jumps from 5.", "The first jump lands on 6; the last on 9."],
          "“Saying the start number is not a jump. Rashid is correct.”", [JL(4, 10, 5, 4)], ptools=[JL(4, 10, 5, 4)]),
    ],
    "youdo": [
        S(["Fill a ten frame with 6 red counters.", "Add 2 yellow counters.", "Touch the red: 6. Count on: 7, 8."],
          ["Draw 6 red dots and 2 yellow dots.", "Write 6 under the red.", "Write 7, 8 on the yellow."],
          "“We know 6. Count on the 2 more.”", [{"k": "tenframe", "count": 6, "frames": 1, "count2": 2}, JL(0, 10, 6, 2)],
          ptools=[TFR(6, 2)]),
        S(["Put a counter on 7 on a number track.", "Move it 2 boxes: 8, 9.", "Read where it stops: 9."],
          ["Draw a number line 6 to 10. Ring 7.", "Draw 2 jumps.", "Write 9."],
          "“7 is the start. Each jump is 1 more.”", [JL(6, 10, 7, 2)], ptools=[JL(0, 10, 7, 2)]),
        S(["Make a stick of 5 cubes and 2 loose cubes.", "Touch the stick: 5.", "Touch each loose cube: 6, 7."],
          ["Draw a long bar with 5 in it.", "Draw 2 small boxes after it.", "Write 6, 7 in the boxes."],
          "“Keep 5 in your head. Count on the 2 shells.”", [JL(0, 10, 5, 2)], ptools=[JL(0, 10, 5, 2), {"k": "counters", "n": 7}]),
        S(["Stand on 4 on a floor number track.", "Take 4 steps: 5, 6, 7, 8.", "You stop on 8."],
          ["Ring 4 on a number line 3 to 9.", "Draw 4 jumps, one for each more.", "Write 8."],
          "“4 more means 4 jumps.”", [JL(3, 9, 4, 4)], ptools=[JL(3, 9, 4, 4)]),
        S(["Hold up 6 in your head. Put up 3 fingers.", "Fold a finger for each number: 7, 8, 9.", "Circle 9."],
          ["Draw a number line 5 to 10. Ring 6.", "Draw 3 jumps.", "Land on 9. Circle 9."],
          "“Count on first. Then find the answer in the choices.”", [JL(5, 10, 6, 3), {"k": "fingers", "n": 3}], ptools=[JL(0, 10, 6, 3)]),
        S(["Build a tower of 2 cubes and a tower of 5.", "Point to the taller tower: 5.", "Count on 2 cubes from 5: 6, 7."],
          ["Draw a number line 4 to 8. Ring 5.", "Draw 2 jumps.", "Write 7."],
          "“5 is greater. Start there: only 2 jumps.”", [JL(4, 8, 5, 2), {"k": "compare", "a": 2, "b": 5}],
          ptools=[JL(0, 10, 5, 2)]),
        S(["Put a counter on 6 on a number track.", "Move it 3 times: 7, 8, 9.", "Ali said 6 as a jump. The answer is 9."],
          ["Draw a number line 5 to 10. Ring 6.", "Draw 3 jumps: land on 9.", "Cross out Ali's 8. Write 9."],
          "“The start is not a jump. The first jump lands on 7.”", [JL(5, 10, 6, 3)], ptools=[JL(0, 10, 6, 3)]),
        S(["Put a counter on 5 on a number track.", "Move it to 8, counting the moves.", "3 moves: 5 + 3 = 8."],
          ["Draw a number line 4 to 9. Ring 5 and 8.", "Draw jumps from 5 to 8.", "Count the jumps: 3."],
          "“The jumps are the missing number, not where we land.”", [JL(4, 9, 5, 3)], ptools=[JL(4, 9, 5, 3)]),
    ],
    "exit": [
        S(["Put a counter on 7 on a number track.", "Move it 3 times: 8, 9, 10.", "Write 10."],
          ["Ring 7 on a number line.", "Draw 3 jumps.", "Write 10."],
          "“Start at 7. Count on 3.” (Use only after the exit ticket, to reteach.)", [JL(6, 10, 7, 3)], ptools=[JL(6, 10, 7, 3)]),
        S(["Build a tower of 2 and a tower of 6.", "Start at 6 (the greater). Add 2 cubes: 7, 8.", "Write 8."],
          ["Draw a number line 5 to 10. Ring 6.", "Draw 2 jumps.", "Write 8."],
          "“Start at the greater number: 6.” (Use only after the exit ticket, to reteach.)", [JL(5, 10, 6, 2)], ptools=[JL(0, 10, 6, 2)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the balls.", steps=["Touch each ball once.", "Say one number for each ball.", "The last number is how many: 8.", "Write 8."],
        point="Each ball gets one number. The last number we say tells how many.", ell="Frame: “There are ___ balls.”",
        tier2="Cross out each ball as you count it.", watch="Counting a ball twice. Response: “Touch, say, cross out.”",
        tools=[{"k": "objects", "kind": "ball", "n": 8, "color": "yellow"}],
        support=S(["Put 8 real balls or counters in a line.", "Touch and count each one.", "Say: “8 balls.”"],
                  ["Draw 8 dots in a row.", "Number them 1 to 8.", "The last number is 8."],
                  "“The last number tells how many.”", [{"k": "counters", "n": 8, "color": "yellow"}])),
    _gd(intro="In this box we take away 2 from 5.", steps=["Count the counters: 5.", "Cross out 2.", "Count the ones left: 3.", "Write 3."],
        point="Taking away makes the group smaller. We count only the ones not crossed out.", ell="Frame: “5 take away 2 is ___.”",
        tier2="Use 5 real counters. Push 2 away.", watch="Counting the crossed-out counters too. Response: “Count only the ones left.”",
        tools=[{"k": "tenframe", "count": 5, "frames": 1}],
        support=S(["Put 5 counters on a ten frame.", "Take 2 off.", "Count what is left: 3."],
                  ["Draw 5 dots.", "Cross out 2.", "Count the dots left: 3."],
                  "“5 take away 2 leaves 3.”", [{"k": "tenframe", "count": 5, "frames": 1}, {"k": "fingers", "n": 5}])),
    _gd(intro="In this box we find the number that makes 10 with 7.", steps=["Show 7 on a ten frame.", "Count the empty boxes: 3.", "Write 3."],
        point="A ten frame has 10 boxes. The empty boxes show what is missing to make 10.", ell="Frame: “7 and ___ make 10.”",
        tier2="Show 7 fingers, then count the fingers still down.", watch="Writing 10 or 17. Response: “How many more to make 10?”",
        tools=[{"k": "tenframe", "count": 7, "frames": 1}],
        support=S(["Put 7 counters on a ten frame.", "Count the empty boxes: 3.", "Fill them: 7 and 3 make 10."],
                  ["Draw a ten frame with 7 dots.", "Draw dots in the empty boxes in another color.", "Count them: 3."],
                  "“7 and 3 make 10.”", [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "fingers", "n": 7}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the sides of each.", "The shape with 3 sides is the triangle.", "Circle it."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “It is a triangle. It has 3 sides.”",
        tier2="Trace each shape with a finger and count the sides.", watch="Circling the square. Response: “Count the sides. A triangle has 3.”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}],
        support=S(["Hold a square, a triangle and a circle block.", "Run a finger along each side and count.", "Hold up the one with 3 sides."],
                  ["Draw the 3 shapes.", "Put a dot on each corner.", "The shape with 3 dots is the triangle."],
                  "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
]

done(L)

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): within 10, on the
# Kindergarten calendar again (qa/OFFGRADE_27nov.md, "Restored and adapted").

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda a, b: {"k": "tenframe", "count": a, "count2": b}
PW = lambda a, b: {"k": "partwhole", "whole": "?", "parts": [a, b], "answer": a + b}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
TRK = lambda lo, hi, n: {"k": "numbertrack", "from": lo, "to": hi, "marker": n}
SM = lambda scene, item, a, b: {"k": "storymat", "scene": scene, "item": item, "start": a, "change": b, "action": "join"}
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 8, "color": "yellow"}, {"k": "countmat", "n": 8, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 5, "frames": 1}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}, {"k": "equationbalance", "left": "7 + ?", "right": "10", "show": "cubes", "answer": 3}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [7], "marker": 6}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [{"at": 7, "show": "?", "answer": 7}]}, {"k": "numcards", "from": 0, "to": 10, "hide": [7]}],
        [{"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?"}]}, {"k": "numbertrack", "from": 5, "to": 10}],
        [{"k": "tenframe", "count": 5, "frames": 1, "count2": 2}, RK(7), {"k": "cube", "towers": [5, 2]}],
    ],
    "ido": [
        [TF(5, 3), SM("plate", "car", 5, 3), PW(5, 3)],
        [JL(0, 10, 4, 3), SM("plate", "sweet", 4, 3), TF(4, 3)],
        [JL(0, 10, 6, 3), SM("plate", "marble", 6, 3), TF(6, 3)],
    ],
    "wedo": [
        [JL(0, 10, 6, 4), TRK(0, 10, 6), RK(6)],
        [JL(0, 10, 3, 4), TRK(0, 10, 3), RK(3)],
        [JL(0, 10, 7, 2), TRK(0, 10, 7), RK(7)],
        [JL(0, 10, 5, 4), TF(5, 4), PW(5, 4)],
    ],
    "youdo": [
        [TF(6, 2), SM("bus", "child", 6, 2), PW(6, 2)],
        [JL(0, 10, 7, 2), TRK(0, 10, 7), RK(7)],
        [JL(0, 10, 5, 2), SM("beach", "shell", 5, 2), TF(5, 2)],
        [JL(0, 10, 4, 4), TRK(0, 10, 4), RK(4)],
        [JL(0, 10, 6, 3), TF(6, 3), PW(6, 3)],
        [JL(0, 10, 5, 2), TRK(0, 10, 5), RK(5)],
        [JL(0, 10, 6, 3), TRK(0, 10, 6), RK(6)],
        [JL(0, 10, 5, 3), {"k": "partwhole", "whole": 8, "parts": [5, "?"], "answer": 3}, {"k": "tenframe", "count": 5}],
    ],
    "exit": [
        [JL(0, 10, 7, 3), TRK(0, 10, 7), RK(7)],
        [JL(0, 10, 6, 2), SM("tree", "bird", 2, 6), TF(2, 6)],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "ball", "layout": "line"}, {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 7, "frames": 1}),
        ({"k": "fingers", "n": 3}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}),
    ],
    "prereq": [
        ({"k": "numcards", "from": 0, "to": 10, "hide": [7]}, {"k": "numbertrack", "from": 4, "to": 7}),
        ({"k": "numbertrack", "from": 5, "to": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 9, "show": "?"}]}),
        ({"k": "tenframe", "count": 5}, {"k": "tenframe", "count": 5, "frames": 1, "count2": 2}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "cube", "n": 4}, JL(0, 10, 4, 3)),
        ({"k": "cube", "n": 6}, JL(0, 10, 6, 3)),
    ],
    "wedo": [
        (JL(0, 10, 6, 4), TRK(0, 10, 6)),
        (TRK(0, 10, 3), JL(0, 10, 3, 4)),
        ({"k": "cube", "n": 2}, JL(0, 10, 7, 2)),
        (JL(0, 10, 5, 4), TF(5, 4)),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        (TRK(0, 10, 7), JL(0, 10, 7, 2)),
        ({"k": "cube", "n": 5}, JL(0, 10, 5, 2)),
        (TRK(0, 10, 4), JL(0, 10, 4, 4)),
        ({"k": "fingers", "n": 6}, JL(0, 10, 6, 3)),
        ({"k": "cube", "n": 2}, JL(0, 10, 5, 2)),
        (TRK(0, 10, 6), JL(0, 10, 6, 3)),
        ({"k": "numbertrack", "from": 1, "to": 10}, JL(4, 9, 5, 3)),
    ],
    "exit": [
        (TRK(0, 10, 7), JL(0, 10, 7, 3)),
        ({"k": "cube", "n": 2}, JL(0, 10, 6, 2)),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'ball', 'n': 8, 'color': 'yellow'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 5, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [7], 'marker': 6}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numberline', 'from': 5, 'to': 10, 'labels': 'all', 'marks': [{'at': 9, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 5, 'frames': 1, 'count2': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): I count on from 4. 4 + 3 = 7.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [4], 'jumps': [[4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1'], [9, 10, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [3], 'jumps': [[3, 4, '+1'], [4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. Khadija (2 jumps, not 7).', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [7], 'jumps': [[7, 8, '+1'], [8, 9, '+1']]}),
        dict(mode='hold_up', card='word', prompt='Show the Mo card or the Rashid card.', choices=['Mo', 'Rashid'], answer='Rashid', correct_when='Shows Rashid: Rashid. 5 + 4 = 9.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5], 'jumps': [[5, 6, '+1'], [6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 6, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [7], 'jumps': [[7, 8, '+1'], [8, 9, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5], 'jumps': [[5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [4], 'jumps': [[4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1'], [7, 8, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5. 2 + 5 = 7.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5], 'jumps': [[5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ali correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Start on 6, then say 7, 8, 9. 6 + 3 = 9.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '+1'], [7, 8, '+1'], [8, 9, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5], 'jumps': [[5, 6, '+1'], [6, 7, '+1'], [7, 8, '+1']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [7], 'jumps': [[7, 8, '+1'], [8, 9, '+1'], [9, 10, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6. 2 + 6 = 8.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [6], 'jumps': [[6, 7, '+1'], [7, 8, '+1']]}),
    ],
})
