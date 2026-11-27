"""Kindergarten · Add by counting on within 20.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 1 teaching slides, worksheet, answers, true or
false, TA pre-teach and TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ten frames
with the first amount red and the "more" yellow (First, Then, Now), a bar model (first amount + small boxes for the
more), and number lines with the start number ringed and one jump for each number counted on. Big and uncluttered for
SPED / ELL Kindergarten students. Year build yb31 (24 Nov): new design from the start."""
from lessons import yes_no
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, pick, choices, wq, Wm, nc, W, kbar, done, NL, pad)
from defs._yb14_b import nl2
from defs._k_w09 import tfn
from defs._yb01 import group
from defs.k_number_bonds_to_10 import wshapes


def line(lo, hi, start=None, jumps=0, unit=50, fs=30, write=None, circles=None):
    """a number line lo..hi, the start ringed, `jumps` +1 jumps from the start."""
    c = (start,) if start is not None and circles is None else (circles or ())
    return nl2(lo=lo, hi=hi, start=start, jumps=jumps, step=1, circles=c, unit=unit, fs=fs, every=1,
               write=write if write is not None else (jumps == 0))


def TFR(n, add=0):
    return {"k": "tenframe", "count": n + add, "frames": 2}


WARM4 = [
    Wm(wq("Count the balls.", group("ball", 8, s=44), "{B}"), "8", "Count the balls.", "Counting", "fluency"),
    Wm(wq("5 counters. Cross out 2. How many are left?", nc(tfn(5, take=2, cell=40, frames=1)), "{B}"), "3",
       "5 counters. Cross out 2. How many are left?", "Take away", "last week"),
    Wm(big("7 + {B} = 10"), "3", "7 + ___ = 10", "Number bonds", "last month"),
    Wm(wq("Circle the <b>triangle</b>.", wshapes("square", "tri", "circle")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
]

L = dict(
    id="K_Add_by_counting_on_within_20", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "counters", "numbertrack"],
    grade="Kindergarten",
    title="Add by counting on within 20",
    ican="I can add by counting on from a number.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 1",
    prereq=[
        dict(q=f'Write the next number.{vis(pad(nl2(lo=13, hi=16, blanks=(16,), unit=80, fs=40, write=True), 40))}', a="16", slide="13, 14, 15, ___. What number comes next?"),
        dict(q=f'Count on. Write the next number.{vis(pad(nl2(lo=16, hi=19, blanks=(19,), unit=80, fs=40, write=True), 40))}', a="19", slide="Count on: 16, 17, 18, ___"),
        dict(q=wq("How many?", nc(tfn(17, cell=34)), "{B}"), a="17", slide="1 full ten frame and 7 more. How many?"),
    ],
    intro=dict(
        vocab=[("count on", "start at a number, say the next numbers"), ("more", "added on"), ("altogether", "all of them")],
        svg=line(6, 13, start=7, jumps=5, unit=60, fs=34),
        rule="Start on the first number. Do not count it again. Say the next number. One jump for each more.",
        stem="To work out ___ + ___, I will count on from ___.",
    ),
    ido=[
        dict(prompt="First 5 cars. Then 3 more cars. How many now?", svg=nc(tfn(5, add=3, cell=46, frames=1)),
             work=big("5 + 3 = {B}"), a="8",
             notes="SAY: “First 5 red. Then 3 more yellow.” Touch the red: “5.” Count on the yellow: “6, 7, 8.” “Now there are 8.” 5 + 3 = 8."),
        dict(prompt="First Sara has 7 sweets. Then Sara gets 6 more. How many now?", svg=line(6, 14, start=7, jumps=6, unit=60, fs=34),
             work=fr("I count on from {B}.") + big("7 + 6 = {B}"), a="I count on from 7. 7 + 6 = 13.",
             notes="Touch 7: “I will count on from 7.” Do not say 7 again. Jump and say: “8, 9, 10, 11, 12, 13.” 6 jumps. “Sara has 13 sweets.”"),
        dict(prompt="Ali has 13 marbles. Then Ali gets 5 more. How many now?", svg=kbar(13, 5),
             work=big("13 + 5 = {B}"), a="18",
             notes="Point to the blue part: “13. Keep it in your head.” Touch each yellow box: “14, 15, 16, 17, 18.” “Ali has 18 marbles.”"),
    ],
    wedo=[
        dict(prompt="Count on from 7. Find 7 + 5.", svg=line(6, 13, start=7, jumps=5, unit=60, fs=34), work=big("7 + 5 = {B}"), a="12",
             notes="Partners touch 7, then jump together: “8, 9, 10, 11, 12.” 7 + 5 = 12."),
        dict(prompt="Ring 9. Draw 6 jumps. Find 9 + 6.", svg=line(8, 16, unit=60, fs=34, write=True, circles=(9,)),
             work=big("9 + 6 = {B}"), a="15",
             notes="Partner A draws the jumps, partner B counts: “10, 11, 12, 13, 14, 15.” 9 + 6 = 15."),
        dict(prompt="Jo starts at 5. Kim starts at 9. They find 5 + 9. Who makes fewer jumps?",
             work=big("5 + 9 = {B}") + fr(pick("Jo", "Kim")), a="14. Kim (5 jumps, not 9).",
             notes="Both answers are 14. ASK: “Who counts fewer?” Kim starts at 9 and counts 5. “Start at the greater number: fewer jumps.”"),
        dict(prompt="Mo and Ron find 11 + 7. Who is correct?",
             svg=nc(line(10, 19, start=11, jumps=7, unit=56, fs=32)),
             work=fr("Mo: 11, 12, 13 ... 17") + fr("Ron: 12, 13, 14 ... 18") + fr(pick("Mo", "Ron")), a="Ron. 11 + 7 = 18.",
             notes="ASK: “Mo said 11 first. Is that a jump?” No. “The first jump lands on 12.” Ron is correct: 18."),
    ],
    youdo=[
        dict(stars=1, prompt="First 9 children on the bus. Then 5 more get on. How many now?",
             svg=nc(tfn(9, add=5, cell=40)), work=big("9 + 5 = {B}"), a="14"),
        dict(stars=1, prompt="Count on from 12. Find 12 + 3.", svg=line(11, 16, start=12, jumps=3, unit=70, fs=36),
             work=big("12 + 3 = {B}"), a="15"),
        dict(stars=1, prompt="Sam has 14 shells. Then Sam gets 3 more. How many now?", svg=kbar(14, 3),
             work=big("14 + 3 = {B}"), a="17"),
        dict(stars=2, prompt="Ring 7. Draw 4 jumps. Find 7 + 4.", svg=line(6, 12, unit=66, fs=36, write=True, circles=(7,)),
             work=big("7 + 4 = {B}"), a="11"),
        dict(stars=2, prompt="Find 8 + 6. Circle the answer.", work=choices([13, 14, 15]), a="14"),
        dict(stars=2, prompt="Circle the greater number. Count on from it. Find 4 + 11.",
             work=fr(pick("4", "11")) + big("4 + 11 = {B}"), a="11. 4 + 11 = 15."),
        dict(stars=3, prompt="Ali says: “6 + 3 = 8. I count 6, 7, 8.” Is Ali correct?",
             work=yes_no() + big("6 + 3 = {B}"), a="No. Start on 6, then say 7, 8, 9. 6 + 3 = 9."),
        dict(stars=3, prompt="Count on to find the missing number.", svg=line(9, 14, unit=70, fs=36, write=True, circles=(10, 13)),
             work=big("10 + {B} = 13"), a="3"),
    ],
    exit=[
        dict(wide=True, prompt="Count on from 8. Find 8 + 4.", svg=line(7, 13, start=8, jumps=4, unit=66, fs=36), work=big("8 + 4 = {B}"), a="12"),
        dict(wide=True, prompt="First 6 birds. Then 7 more come. Circle the number you count on from. How many now?",
             work=fr(pick("6", "7")) + big("6 + 7 = {B}"), a="7. 6 + 7 = 13."),
    ],
)
L["student_intro"] = "In this lesson we will add by counting on. We start on a number and say the next numbers."
finish_warm(L, WARM4, "Touch each ball as you count; cross out 2 real counters; count on from 7 to 10 with fingers; trace each shape.")

# ---------- Guide D (Y1 Spr B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 1 · Add by counting on within 20"
L["guide_url"] = "https://drive.google.com/file/d/1sg6ll2w2CroCpErqbABbv9h8ZZubuHVC/view"
L["guide"] = guide(
    one="We add by counting on from one number, not counting all: “To work out ___ + ___, I will count on from ___.”",
    dnm="keep the first number. Do not say it again: the first jump is the NEXT number (7 + 5: 8, 9, 10, 11, 12).",
    model="First, Then, Now ten frames, then a bar model, then the 0 to 20 number line with the start ringed and one jump for each more.",
    avoid="Counting all from 1. Number bonds or column addition. Counting the start number as “one”.",
    strands=["counting (fluency)", "take away (last week)", "number bonds (last month)", "shape (last term)"],
    checks=["Say the number after 15: 16.", "Count on: 16, 17, 18, 19.", "1 full ten frame and 7 more: 17."],
    gate="if a child restarts at 1, stop. “Start at 13. Say the next 4 numbers.” Run the TA pre-teach (First, Then, Now with ten frames) before any adding.",
    vocab=[("count on", "start at a number, say the next numbers"), ("more", "added on"), ("altogether", "all of them")],
    words=["“First there were ___. Then ___ more. What is the calculation?”", "“Which number will you count on from?”",
           "“Touch the start. Now say the NEXT number.”", "“Is it quicker to start at 5 or at 9? Why?”"],
    routine="See it → touch the start → say the next number → count on, one jump each → write it.",
    route=["First, Then, Now: 5 cars, then 3 more: count on from 5.", "Number line: ring 7, jump 6 times: 13.",
           "Bar model: 13 in the bar, count on the 5 yellow boxes: 18.", "Start at the greater number: fewer jumps."],
    ido_watch=["<b>Counts the start as one (7, 8, 9 ... 12):</b> “Touch 7. Your first jump lands on 8.”",
               "<b>Counts all from 1:</b> “Keep 7 in your head. Count only the 6 more.”"],
    talk="Partner A touches the start number and says it. Partner B counts on, one jump each. Swap.",
    wedo_watch=["<b>Loses track of jumps:</b> hold up one finger for each jump.", "<b>Starts at the smaller number every time:</b> “Which is greater? Start there.”"],
    stuck="Put the start number on a card in their hand. Count only the more on fingers. Then check on the line.",
    indep="Check every child's first ★ problem within 2 minutes. Number lines and ten frames on the tables. Read each problem aloud.",
    skip="Protect: count on from a given number with the line or bar. Leave the ★★★ problems (Ali's error, missing number) for later.",
    exits=["8 + 4 = 12 on the line: counts on, one jump each.", "Counts on from 7 (the greater number): 13."],
    show="Show 11 + 7 on the line. Mo says 11, 12 ... 17. Ron says 12, 13 ... 18. “Who counted on correctly?” (Ron: 18.)",
    stems="“To work out ___ + ___, I will count on from ___.” “I start on ___ and count on: ___, ___, ___.” “Now there are ___ altogether.”",
    support="0 to 20 number line, ten frames with red and yellow counters, a bead string.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: count on, more, altogether.",
                      point="The first group is already counted, so we keep that number and only count the more. The last number we say is how many altogether.",
                      ell="Pre-teach 3 words: count on (finger walks forward), more (hands add), altogether (arms around all).",
                      student="“To work out 7 + 5, I will count on from 7.” Choral, partner, alone.",
                      tier2="Number line on the desk. Ring the start number first. One finger up for each jump.")

attach(L, {
    "prereq": [
        N("In this problem we say the next number.", "The next number is 1 more.",
          ["Read: 13, 14, 15.", "Say the next number: 16.", "Write 16."],
          "Frame: “After 15 comes ___.”", "Point along a number track.",
          "Writing 15 again. Response: “What comes after 15?”", tools=[{"k": "numbertrack", "from": 10, "to": 20}]),
        N("In this problem we count on from 16.", "We keep going from 16: each number is 1 more.",
          ["Touch 16.", "Say 17, 18.", "The next number is 19.", "Write 19."],
          "Choral count with a clap on each number.", "Point to each tick as you count.",
          "Starting again at 1. Response: “Start at 18. What comes next?”", tools=[NL(15, 20)],
          stuck="Gate: if counting on is not secure, run the TA pre-teach first."),
        N("In this problem we count a full ten frame and more.", "A full ten frame is 10, so we count on from 10.",
          ["The full frame is 10.", "Count on: 11, 12 ... 17.", "Write 17."],
          "Frame: “10 and 7 more is ___.”", "Real ten frames and counters.",
          "Counting every counter from 1. Response: “The full frame is 10. Start there.”", tools=[TFR(17)]),
    ],
    "ido": [
        N("In this problem cars park in a car park.", "First 5, then 3 more: we keep the 5 and count on the 3.",
          ["Touch the red: 5.", "Count on the yellow: 6, 7, 8.", "Now there are 8.", "5 + 3 = 8."],
          "Act it out: 5 toy cars, then 3 more.", "Real ten frame with red and yellow counters.",
          "Counting all 8 from 1. Response: “We know there are 5. Count on.”", say="“First 5. Then 3 more. Now 8.”",
          student="“To work out 5 + 3, I will count on from 5.”", tools=[TFR(5, 3)]),
        N("In this problem Sara gets more sweets.", "Each jump is 1 more. 6 jumps from 7 land on 13.",
          ["Ring 7.", "Jump and say: 8, 9, 10, 11, 12, 13.", "6 jumps.", "7 + 6 = 13."],
          "Frame: “I will count on from 7.”", "Hold up one finger for each jump.",
          "Saying 7 as the first jump (gets 12). Response: “Touch 7. The first jump lands on 8.”",
          student="“To work out 7 + 6, I will count on from 7.”", tools=[NL(0, 20)]),
        N("In this problem Ali gets more marbles.", "The bar shows the first amount and the more: 13 and 5 more make 18.",
          ["The blue part is 13.", "Touch each yellow box: 14, 15, 16, 17, 18.", "13 + 5 = 18."],
          "Point to the blue part: “first”. Point to the yellow: “more”.", "Real cubes: a stick of 13, then 5 loose.",
          "Counting the blue as 1. Response: “The blue part is 13.”", tools=[NL(10, 20), {"k": "counters", "n": 18}]),
    ],
    "wedo": [
        N("In this problem we count on from 7.", "5 jumps from 7 land on 12.",
          ["Touch 7.", "Jump: 8, 9, 10, 11, 12.", "7 + 5 = 12."],
          "Partners say the numbers together.", "Finger on the line.",
          "Saying 7, 8, 9, 10, 11. Response: “Where does the first jump land?”", tools=[NL(0, 20)]),
        N("In this problem we draw the jumps.", "We draw one jump for each more: 6 jumps from 9 land on 15.",
          ["9 is ringed.", "Draw 6 jumps.", "Say: 10, 11, 12, 13, 14, 15.", "9 + 6 = 15."],
          "Frame: “I will count on from 9.”", "Count the jumps on fingers.",
          "Drawing 5 or 7 jumps. Response: “Count your jumps. How many?”", tools=[NL(0, 20)]),
        N("In this problem Jo and Kim start at different numbers.", "5 + 9 and 9 + 5 are both 14. Starting at 9 means fewer jumps.",
          ["5 + 9 = 14.", "Jo counts 9 jumps.", "Kim counts 5 jumps.", "Kim makes fewer."],
          "Frame: “It is quicker to start at the greater number.”", "Show both on two number lines.",
          "Thinking the answers are different. Response: “Count both. Are they the same?”", tools=[NL(0, 20)]),
        N("In this problem Mo and Ron count on.", "The start number is not a jump: the first jump lands on 12.",
          ["Touch 11.", "First jump: 12.", "7 jumps land on 18.", "Ron is correct."],
          "Frame: “___ is correct because ___.”", "Act it out on a floor number line.",
          "Choosing Mo. Response: “Did Mo jump when Mo said 11?”", tools=[NL(10, 20)]),
    ],
    "youdo": [
        N("In this problem children get on a bus.", "★ First 9, then 5 more: count on from 9.",
          ["Touch the red: 9.", "Count on the yellow: 10, 11, 12, 13, 14.", "Write 14."],
          "Frame: “I will count on from 9.”", "Real ten frames and counters.",
          "Counting all from 1. Response: “We know 9. Count on.”", tell="“Start with the red. Count on the yellow.”", tools=[TFR(9, 5)]),
        N("In this problem we count on from 12.", "★ 3 jumps from 12 land on 15.",
          ["Touch 12.", "Jump: 13, 14, 15.", "Write 15."],
          "Say each number with a finger jump.", "Finger on the line.",
          "Writing 14 (counted 12). Response: “The first jump lands on 13.”", tell="“The ringed number is your start.”", tools=[NL(10, 20)]),
        N("In this problem Sam gets more shells.", "★ The bar shows 14 and 3 more: 17.",
          ["The blue part is 14.", "Count the yellow: 15, 16, 17.", "Write 17."],
          "Point to “first” (blue) and “more” (yellow).", "Cubes: a stick of 14, then 3 loose.",
          "Writing 3. Response: “How many altogether?”", tell="“Keep 14 in your head.”", tools=[NL(10, 20)]),
        N("In this problem we draw 4 jumps from 7.", "★★ One jump for each more: 4 jumps land on 11.",
          ["7 is ringed.", "Draw 4 jumps.", "Say 8, 9, 10, 11.", "Write 11."],
          "Frame: “I will count on from 7.”", "Count the jumps on fingers.",
          "Drawing too many jumps. Response: “How many more? Draw that many.”", tell="“Draw one jump for each more.”", tools=[NL(0, 20)]),
        N("In this problem we choose the answer.", "★★ Count on from 8: 9, 10, 11, 12, 13, 14.",
          ["Start at 8.", "Count on 6.", "Land on 14.", "Circle 14."],
          "Read the choices aloud.", "Number line on the desk.",
          "Circling 13 (counted 8). Response: “Touch 8. Where is the first jump?”", tell="“Count on first. Then circle.”", tools=[NL(0, 20)]),
        N("In this problem we start at the greater number.", "★★ 11 is greater, so count on 4 from 11: 15.",
          ["Circle 11.", "Count on 4: 12, 13, 14, 15.", "Write 15."],
          "Frame: “11 is greater, so I count on from 11.”", "Two cube towers: 4 and 11.",
          "Counting on 11 from 4. Response: “Which is quicker?”", tell="“Find the greater number first.”", tools=[NL(0, 20)]),
        N("In this problem we check Ali's counting.", "★★★ Ali said 6 as a jump. The first jump lands on 7: 6 + 3 = 9.",
          ["Touch 6.", "Jump: 7, 8, 9.", "Ali is not correct.", "Write 9."],
          "Frame: “Ali is not correct because ___.”", "Act it out on a number line.",
          "Agreeing with Ali. Response: “Did Ali jump when Ali said 6?”", tell="“Check where the first jump lands.”",
          tools=[NL(0, 10)], reveals="Knows the start is not counted. Skip if overloaded."),
        N("In this problem we find the missing number.", "★★★ From 10 to 13 is 3 jumps, so 10 + 3 = 13.",
          ["Touch 10.", "Jump to 13: 11, 12, 13.", "Count the jumps: 3.", "Write 3."],
          "Frame: “10 and ___ more is 13.”", "Fingers up for each jump.",
          "Writing 13. Response: “How many jumps from 10 to 13?”", tell="“Count the jumps, not where you land.”",
          tools=[NL(10, 15)], reveals="Counts on to find a missing part. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we count on from 8.", "4 jumps from 8 land on 12.",
          ["Touch 8.", "Jump: 9, 10, 11, 12.", "Write 12."],
          "Read it aloud once.", "No prompting.", "Writing 11 (counted 8). Note it for tomorrow's warm-up.",
          reveals="Counts on, one jump for each more."),
        N("In this problem birds come to a tree.", "Start at the greater number, 7, and count on 6: 13.",
          ["Circle 7.", "Count on 6: 8 ... 13.", "Write 13."],
          "Read it aloud once.", "No prompting.", "Circling 6. Note who does not start at the greater number.",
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
        S(["Put number cards 13, 14, 15 in a row.", "Point and say each one.", "Find the card that comes next: 16."],
          ["Draw a number track 13 to 16.", "Leave the last box empty.", "Say 13, 14, 15, then write 16 in it."],
          "“After 15 comes 16. The next number is 1 more.”", [TR(10, 16, 15), {"k": "numcards", "from": 13, "to": 16, "hide": [16]}],
          ptools=[{"k": "numbertrack", "from": 10, "to": 20, "hide": [16], "marker": 15}]),
        S(["Stand on a floor number track at 16.", "Step and say 17, 18.", "One more step: 19."],
          ["Draw 4 boxes: 16, 17, 18, empty.", "Touch each box and say it.", "Write 19 in the empty box."],
          "“We keep going from 16. We do not start at 1.”", [TR(15, 20, 16)],
          ptools=[{"k": "numberline", "from": 15, "to": 20, "labels": "all", "marks": [{"at": 19, "show": "?"}]}]),
        S(["Fill one ten frame with 10 counters.", "Put 7 counters in a second frame.", "Touch the full frame: 10. Count on: 11 ... 17."],
          ["Draw a full ten frame and write 10 under it.", "Draw 7 dots in a second frame.", "Count on from 10 over the dots: 17."],
          "“A full ten frame is 10. Start at 10 and count on.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}],
          ptools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}]),
    ],
    "ido": [
        S(["Put 5 red counters in a ten frame.", "Add 3 yellow counters.", "Touch the red: “5”. Count on the yellow: 6, 7, 8."],
          ["Draw 5 red dots, then 3 yellow dots.", "Write 5 under the red group.", "Write 6, 7, 8 under the yellow dots."],
          "“We already know there are 5. We only count the 3 more.”", [TR(0, 10, 5), {"k": "counters", "n": 8}]),
        S(["Hold 7 cubes in a stick (do not count them again).", "Add 6 cubes one at a time.", "Say 8, 9, 10, 11, 12, 13."],
          ["Draw a number line 6 to 14.", "Ring 7.", "Draw 6 jumps and say one number for each jump: 13."],
          "“Keep 7 in your head. Each jump is 1 more.”", [JL(6, 14, 7, 6)], ptools=[JL(0, 20, 7, 6)]),
        S(["Make a stick of 13 cubes. Put 5 loose cubes beside it.", "Touch the stick: “13”.", "Touch each loose cube: 14, 15, 16, 17, 18."],
          ["Draw a long bar and write 13 in it.", "Draw 5 small boxes after it.", "Write 14 to 18 in the small boxes."],
          "“The long bar is 13. We count on the 5 more.”", [JL(10, 20, 13, 5), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [13, 5], "answer": 18}],
          ptools=[JL(10, 20, 13, 5), {"k": "counters", "n": 18}]),
    ],
    "wedo": [
        S(["Stand on 7 on a floor number line.", "Jump 5 times, saying 8, 9, 10, 11, 12.", "Where do you land? 12."],
          ["Draw a number line 6 to 13. Ring 7.", "Draw 5 jumps.", "Write the number you land on: 12."],
          "“The first jump lands on 8, not 7.”", [JL(6, 13, 7, 5)], ptools=[JL(0, 20, 7, 5)]),
        S(["Put a counter on 9 on a number track.", "Move it 6 times, one box each time.", "Say 10, 11, 12, 13, 14, 15."],
          ["Draw a number line 8 to 16. Ring 9.", "Draw 6 jumps, one finger up for each.", "Land on 15."],
          "“One jump for each more. 6 more means 6 jumps.”", [JL(8, 16, 9, 6)], ptools=[JL(0, 20, 9, 6)]),
        S(["Build a tower of 5 and a tower of 9.", "Count on 9 from 5, then 5 from 9.", "Both make 14. Which was fewer counts?"],
          ["Draw two number lines.", "Line 1: start 5, 9 jumps. Line 2: start 9, 5 jumps.", "Both land on 14. Count the jumps."],
          "“Same answer. Starting at the greater number means fewer jumps.”", [JL(0, 15, 5, 9), JL(0, 15, 9, 5)],
          ptools=[JL(0, 15, 9, 5), JL(0, 15, 5, 9)]),
        S(["Stand on 11 on a floor number line.", "Say 11 without moving. Then jump and say 12, 13 ... 18.", "Count the jumps: 7."],
          ["Draw a number line 10 to 19. Ring 11.", "Draw 7 jumps from 11.", "The first jump lands on 12; the last on 18."],
          "“Saying the start number is not a jump. Ron is correct.”", [JL(10, 19, 11, 7)], ptools=[JL(10, 19, 11, 7)]),
    ],
    "youdo": [
        S(["Fill a ten frame with 9 red counters.", "Add 5 yellow counters (1 in the first frame, 4 in the next).", "Touch the red: 9. Count on: 10 ... 14."],
          ["Draw 9 red dots and 5 yellow dots.", "Write 9 under the red.", "Write 10, 11, 12, 13, 14 on the yellow."],
          "“We know 9. Count on the 5 more.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, JL(0, 20, 9, 5)],
          ptools=[TFR(9, 5)]),
        S(["Put a counter on 12 on a number track.", "Move it 3 boxes: 13, 14, 15.", "Read where it stops: 15."],
          ["Draw a number line 11 to 16. Ring 12.", "Draw 3 jumps.", "Write 15."],
          "“12 is the start. Each jump is 1 more.”", [JL(11, 16, 12, 3)], ptools=[JL(10, 20, 12, 3)]),
        S(["Make a stick of 14 cubes and 3 loose cubes.", "Touch the stick: 14.", "Touch each loose cube: 15, 16, 17."],
          ["Draw a long bar with 14 in it.", "Draw 3 small boxes after it.", "Write 15, 16, 17 in the boxes."],
          "“Keep 14 in your head. Count on the 3 shells.”", [JL(10, 20, 14, 3)], ptools=[JL(10, 20, 14, 3), {"k": "counters", "n": 17}]),
        S(["Stand on 7 on a floor number track.", "Take 4 steps: 8, 9, 10, 11.", "You stop on 11."],
          ["Ring 7 on a number line 6 to 12.", "Draw 4 jumps, one for each more.", "Write 11."],
          "“4 more means 4 jumps.”", [JL(6, 12, 7, 4)], ptools=[JL(6, 12, 7, 4)]),
        S(["Hold up 8 in your head. Put up 6 fingers.", "Fold a finger for each number: 9, 10, 11, 12, 13, 14.", "Circle 14."],
          ["Draw a number line 7 to 15. Ring 8.", "Draw 6 jumps.", "Land on 14. Circle 14."],
          "“Count on first. Then find the answer in the choices.”", [JL(7, 15, 8, 6), {"k": "fingers", "n": 6}], ptools=[JL(0, 20, 8, 6)]),
        S(["Build a tower of 4 cubes and a tower of 11.", "Point to the taller tower: 11.", "Count on 4 cubes from 11: 12, 13, 14, 15."],
          ["Draw a number line 10 to 16. Ring 11.", "Draw 4 jumps.", "Write 15."],
          "“11 is greater. Start there: only 4 jumps.”", [JL(10, 16, 11, 4), {"k": "compare", "a": 4, "b": 11}],
          ptools=[JL(0, 20, 11, 4)]),
        S(["Put a counter on 6 on a number track.", "Move it 3 times: 7, 8, 9.", "Ali said 6 as a jump. The answer is 9."],
          ["Draw a number line 5 to 10. Ring 6.", "Draw 3 jumps: land on 9.", "Cross out Ali's 8. Write 9."],
          "“The start is not a jump. The first jump lands on 7.”", [JL(5, 10, 6, 3)], ptools=[JL(0, 10, 6, 3)]),
        S(["Put a counter on 10 on a number track.", "Move it to 13, counting the moves.", "3 moves: 10 + 3 = 13."],
          ["Draw a number line 9 to 14. Ring 10 and 13.", "Draw jumps from 10 to 13.", "Count the jumps: 3."],
          "“The jumps are the missing number, not where we land.”", [JL(9, 14, 10, 3)], ptools=[JL(9, 14, 10, 3)]),
    ],
    "exit": [
        S(["Put a counter on 8 on a number track.", "Move it 4 times: 9, 10, 11, 12.", "Write 12."],
          ["Ring 8 on a number line.", "Draw 4 jumps.", "Write 12."],
          "“Start at 8. Count on 4.” (Use only after the exit ticket, to reteach.)", [JL(7, 13, 8, 4)], ptools=[JL(7, 13, 8, 4)]),
        S(["Build a tower of 6 and a tower of 7.", "Start at 7 (the greater). Add 6 cubes: 8 ... 13.", "Write 13."],
          ["Draw a number line 6 to 14. Ring 7.", "Draw 6 jumps.", "Write 13."],
          "“Start at the greater number: 7.” (Use only after the exit ticket, to reteach.)", [JL(6, 14, 7, 6)], ptools=[JL(0, 20, 7, 6)]),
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

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Adding within 20 by counting on is Grade 1 (1.OA.C.5, 1.OA.C.6); Kindergarten adds within 10 (K.OA.A.2)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 8, "color": "yellow"}, {"k": "countmat", "n": 8, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 5, "frames": 1}, {"k": "dotcards", "n": 5, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 5}],
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}, {"k": "equationbalance", "left": "7 + ?", "right": "10", "show": "cubes", "answer": 3}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 10, "to": 20, "hide": [16], "marker": 15}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [{"at": 16, "show": "?", "answer": 16}]}, {"k": "numcards", "from": 10, "to": 20, "hide": [16]}],
        [{"k": "numberline", "from": 15, "to": 20, "labels": "all", "marks": [{"at": 19, "show": "?"}]}, {"k": "numbertrack", "from": 15, "to": 20}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}, {"k": "rekenrek", "beads": 20, "show": 17}, {"k": "cube", "towers": [10, 7]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 5, "count2": 3}, {"k": "storymat", "scene": "plate", "item": "car", "start": 5, "change": 3, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}, {"k": "storymat", "scene": "plate", "item": "sweet", "start": 7, "change": 6, "action": "join"}, {"k": "tenframe", "count": 7, "count2": 6, "frames": 2}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [13], "jumps": [[13, 14, "+1"], [14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"], [17, 18, "+1"]]}, {"k": "storymat", "scene": "plate", "item": "marble", "start": 13, "change": 5, "action": "join"}, {"k": "tenframe", "count": 13, "count2": 5, "frames": 2}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 7}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [9], "jumps": [[9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 9}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "numberline", "from": 0, "to": 15, "labels": "all", "marks": [9], "jumps": [[9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 15, "marker": 9}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "numberline", "from": 10, "to": 19, "labels": "all", "marks": [11], "jumps": [[11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"], [17, 18, "+1"]]}, {"k": "tenframe", "count": 11, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [11, 7], "answer": 18}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 9, "count2": 5, "frames": 2}, {"k": "storymat", "scene": "bus", "item": "child", "start": 9, "change": 5, "action": "join"}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [12], "jumps": [[12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [14], "jumps": [[14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"]]}, {"k": "storymat", "scene": "beach", "item": "shell", "start": 14, "change": 3, "action": "join"}, {"k": "tenframe", "count": 14, "count2": 3, "frames": 2}],
        [{"k": "numberline", "from": 6, "to": 12, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"]]}, {"k": "numbertrack", "from": 6, "to": 12, "marker": 7}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [8], "jumps": [[8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"]]}, {"k": "tenframe", "count": 8, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [11], "jumps": [[11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 11}, {"k": "rekenrek", "beads": 20, "show": 11}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6], "jumps": [[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "numberline", "from": 9, "to": 14, "labels": "all", "marks": [10], "jumps": [[10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}, {"k": "partwhole", "whole": 13, "parts": [10, "?"], "answer": 3}, {"k": "tenframe", "count": 10}],
    ],
    "exit": [
        [{"k": "numberline", "from": 7, "to": 13, "labels": "all", "marks": [8], "jumps": [[8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"]]}, {"k": "numbertrack", "from": 7, "to": 13, "marker": 8}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}, {"k": "storymat", "scene": "tree", "item": "bird", "start": 6, "change": 7, "action": "join"}, {"k": "tenframe", "count": 6, "count2": 7, "frames": 2}],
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
        ({"k": "numcards", "from": 10, "to": 20, "hide": [16]}, {"k": "numbertrack", "from": 13, "to": 16}),
        ({"k": "numbertrack", "from": 15, "to": 20}, {"k": "numberline", "from": 15, "to": 20, "labels": "all", "marks": [{"at": 19, "show": "?"}]}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "cube", "n": 7}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}),
        ({"k": "cube", "n": 13}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [13], "jumps": [[13, 14, "+1"], [14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"], [17, 18, "+1"]]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 7}),
        ({"k": "numbertrack", "from": 0, "to": 20, "marker": 9}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [9], "jumps": [[9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}),
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 0, "to": 15, "labels": "all", "marks": [9], "jumps": [[9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"]]}),
        ({"k": "numberline", "from": 10, "to": 19, "labels": "all", "marks": [11], "jumps": [[11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"], [17, 18, "+1"]]}, {"k": "tenframe", "count": 11, "count2": 7, "frames": 2}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "line"}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 12}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [12], "jumps": [[12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}),
        ({"k": "cube", "n": 14}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [14], "jumps": [[14, 15, "+1"], [15, 16, "+1"], [16, 17, "+1"]]}),
        ({"k": "numbertrack", "from": 6, "to": 12, "marker": 7}, {"k": "numberline", "from": 6, "to": 12, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"]]}),
        ({"k": "fingers", "n": 8}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [8], "jumps": [[8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"]]}),
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [11], "jumps": [[11, 12, "+1"], [12, 13, "+1"], [13, 14, "+1"], [14, 15, "+1"]]}),
        ({"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6], "jumps": [[6, 7, "+1"], [7, 8, "+1"], [8, 9, "+1"]]}),
        ({"k": "numbertrack", "from": 1, "to": 15}, {"k": "numberline", "from": 9, "to": 14, "labels": "all", "marks": [10], "jumps": [[10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}),
    ],
    "exit": [
        ({"k": "numbertrack", "from": 7, "to": 13, "marker": 8}, {"k": "numberline", "from": 7, "to": 13, "labels": "all", "marks": [8], "jumps": [[8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"]]}),
        ({"k": "cube", "n": 6}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [7], "jumps": [[7, 8, "+1"], [8, 9, "+1"], [9, 10, "+1"], [10, 11, "+1"], [11, 12, "+1"], [12, 13, "+1"]]}),
    ],
})
