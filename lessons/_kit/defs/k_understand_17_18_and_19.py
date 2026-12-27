"""Kindergarten · Understand 17, 18 and 19.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 5 teaching slides, worksheet and its Guide D teaching guide.
17, 18 and 19 are each 1 full ten and some ones: a full red ten frame and a second frame with 7, 8 or 9 yellow
counters (and 3, 2 or 1 empty spaces). Write the ten first: 18, not 81 or 108. CCSS test format added (gaps_by_lesson):
a full ten frame + a part ten frame written as 10 + ___ = ___. Year build yb40 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb40 import (N, attach, finish_warm, guide, gd, vis, fr, frs, pick, TF, wq, Wm, nc, calc, mc, cards, teen, tf1,
                        rod_cubes, beadstring, pw, group, shape, balance, svgw, frames, teen_v, frames_v)

S1 = "17 is 1 ten and {B} ones."
PLUS = "10 + {B} = {B}"


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


WARM4 = [
    Wm(wq("Count the apples.", group("apple", 8, s=50, per=4), "{B}"), "8", "Count the apples.", "Counting", "fluency"),
    Wm(wq("Count the sides.", one("triangle"), "{B}"), "3", "How many sides does a triangle have?", "Shape", "last term"),
    Wm(wq("Circle the heavier one.", balance("book", "apple", tip="left", s=80, W=330)), "the book",
       "Which is heavier: the book or the apple?", "Mass", "last week"),
    calc("6 − 1 =", "5", "Subtraction", "last month"),
]

L = dict(
    id="K_Understand_17_18_and_19", warm_h=30, check_h=48,
    tools=["tenframe", "rekenrek", "partwhole", "numbertrack"],
    grade="Kindergarten",
    title="Understand 17, 18 and 19",
    ican="I can show 17, 18 and 19 as 1 full ten and some ones.",
    ccss="K.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 1 · Step 5",
    prereq=[
        dict(q=wq("Write the number.", teen_v(16, cell=40), "{B}"), a="16", slide="1 full ten and 6 ones. Write the number."),
        dict(q=wq("Is the ten frame full?", tf1(10, cell=44)) + frs(pick("Yes", "No")), a="Yes", slide="Is the ten frame full? Yes or no?"),
        dict(q=wq("What comes next?", trk([10, 11, 12, None], cell=64, h=60, fs=30)), a="13", slide="10, 11, 12, ___"),
    ],
    intro=dict(
        vocab=[("ten frame", "10 spaces"), ("ones", "the extra counters"), ("empty", "no counter")],
        svg=teen(17),
        rule="Fill 1 ten frame: 1 ten. Count the ones. Write the ten first.",
        stem="___ is made up of 1 full ten and ___ ones.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=teen_v(17), work=fr(S1), a="7",
             notes="The red frame is full: 1 ten. 7 yellow ones in the next frame. 17 is 1 full ten and 7 ones."),
        dict(prompt="Write the number.", svg=teen_v(18), work=fr("{B}"), a="18",
             notes="1 full ten and 8 ones is 18. The second frame has 2 empty spaces: 8 and 2 make 10."),
    ],
    wedo=[
        dict(prompt="Complete the number sentence.", svg=frames([10, 7], cell=44), work=fr(PLUS),
             a="10 + 7 = 17", notes="1 full ten is 10. 7 more ones. 10 + 7 = 17."),
        dict(wide=True, prompt="Count the beads. Write the number.", svg=beadstring(18, r=18), work=fr("{B}"), a="18",
             notes="10 red beads is 1 ten. Count on the white beads: 11 to 18."),
        dict(prompt="Circle the number.", svg=teen_v(19), work=mc(["17", "18", "19"]), a="c) 19",
             notes="1 full ten and 9 ones is 19. Only 1 space is empty."),
        dict(prompt="Jassim says: “Here are all the numbers from 11 to 19.” Write the missing number.",
             svg=nc(cards(["11", "12", "13", "14", "15", "16", "17", "19"], w=62, h=60, fs=30, gap=10)), work=fr("{B}"), a="18",
             notes="Count along: 16, 17, 18, 19. 18 is missing. 18 is 1 ten and 8 ones."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=teen_v(17), work=fr("{B}"), a="17"),
        dict(stars=1, prompt="Count the empty spaces.", svg=teen_v(19), work=fr("Empty spaces: {B}"), a="1"),
        dict(stars=1, prompt="Complete the sentence.", svg=teen_v(18), work=fr("18 is 1 ten and {B} ones."), a="8"),
        dict(stars=2, prompt="Complete the number sentence.", svg=frames([10, 9], cell=44), work=fr(PLUS), a="10 + 9 = 19"),
        dict(stars=2, prompt="Circle the number.", svg=rod_cubes(17, s=30), work=mc(["71", "17", "107"]), a="b) 17"),
        dict(stars=2, prompt="Draw 18. The first ten frame is full. Draw the ones in the next frame.", svg=teen_v(18, write=True),
             a="10 counters in the first frame and 8 in the second frame"),
        dict(stars=3, prompt="Khawla says: “This shows 108.” Circle True or False.", svg=teen_v(18), work=TF + fr("It shows {B}."),
             a="False. It shows 18."),
        dict(stars=3, prompt="Complete the part-whole model.", svg=pw(None, [10, 9]), a="19"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentence.", svg=teen_v(19),
             work=fr("19 is {B} ten and {B} ones."), a="1; 9"),
        dict(wide=True, prompt="Write the number.", svg=frames([10, 8], cell=44), work=fr("{B}"), a="18"),
    ],
)
L["student_intro"] = "In this lesson we will make 17, 18 and 19. Each one is 1 full ten and some ones."
finish_warm(L, WARM4, "Touch each apple once; trace each side with a finger; point to the side that is down; use 6 cubes and take 1 away.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 5 · Understand 17, 18 and 19"
L["guide_url"] = "https://drive.google.com/file/d/1oRBN1cF7nmAx_yHYQRaiQTfUNSYPDRGo/view"
L["guide"] = guide(
    one="17, 18 and 19 are each 1 full ten and some ones: “17 is made up of 1 full ten and 7 ones.”",
    dnm="the 1 in 17 means 1 ten. Write the ten first, then the ones: 18, not 81 or 108.",
    model="Two ten frames: one full (red) and one with 7, 8 or 9 ones (yellow). Name the empty spaces. Then a part-whole: 10 and 7.",
    avoid="The number 20 or a second full ten (next lesson). Adding two teen numbers.",
    strands=["counting (fluency)", "shape (last term)", "mass (last week)", "subtraction (last month)"],
    checks=["16 on two frames: 16.", "A full ten frame: yes.", "10, 11, 12, 13."],
    gate="if students cannot show 16 as 1 full ten and 6 ones, rebuild 16 on two ten frames with cubes before 17.",
    vocab=[("ten frame", "10 spaces in 2 rows"), ("ones", "the extra counters"), ("empty", "a space with no counter")],
    words=["“Is the ten frame full? So we have 1 ten.”", "“How many extra ones? How many empty spaces?”",
           "“The ten comes first: write 1, then the ones.”"],
    routine="Build it, touch and count, say the stem, write the number.",
    route=["Recap 16: 1 full ten and 6 ones.", "Build 17: fill one frame, put 7 ones in the next.",
           "Say “17 is made up of 1 full ten and 7 ones.”", "Do 18 and 19. Count the empty spaces each time.",
           "Show the part-whole: 10 and 7. Write 17, ten first."],
    ido_watch=["<b>Writes 108 for 18:</b> “The 1 already means 1 ten. Write 1, then 8.”",
               "<b>Counts empty spaces as ones:</b> “Point to the empty spaces only. Count them.”"],
    talk="Partner A builds a number on two ten frames. Partner B says the stem. Swap.",
    wedo_watch=["<b>Writes 71 for 17:</b> “Which is the ten? We write the ten first.”",
                "<b>Counts every counter from 1:</b> “The full frame is 10. Count on: 11, 12 ...”"],
    stuck="Rebuild 16 (known), then add 1 more counter: 17. Give the forced choice “Is it 17 or 71?”",
    indep="Check every student's first ★ problem within 2 minutes. Keep two ten frames and cubes on the tables.",
    skip="Protect: build, say and write 17, 18, 19 as 1 full ten and ones. Leave the ★★★ problems until that is secure.",
    exits=["1 and 9: reads 19 as 1 full ten and 9 ones.", "18 (not 108): writes the ten first."],
    show="Show a full frame and a frame with 8 ones. “How many? How do you know?” (18: 1 full ten and 8 ones, 2 empty spaces.)",
    stems="“___ is made up of 1 full ten and ___ ones.” “There are ___ empty spaces.”",
    support="Two ten frames, red and yellow counters, a bead string and number cards 10 to 19.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten frame, ones, empty.",
                      point="A full ten frame is 1 ten. The ones go in the next frame. The empty spaces show how many more make 2 full tens.",
                      ell="Point to the full frame: “1 full ten.” Point to each yellow counter: “ones.” Point to a gap: “empty.” Students echo.",
                      student="“17 is made up of 1 full ten and 7 ones.” Rehearse: choral, partner, on your own.",
                      tier2="Build 17 with real counters on two ten frames. Fill the first frame before the second.")

TF_ = lambda n: {"k": "tenframe", "count": n}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
attach(L, {
    "prereq": [
        N("In this problem we read 1 full ten and 6 ones.", "A full frame is 10. 6 more ones make 16.",
          ["Point to the full frame: 10.", "Count on: 11 to 16.", "Write 16."], "Frame: “16 is 1 full ten and 6 ones.”",
          "Build 16 on two ten frames.", "Writing 61. Response: “Write the ten first: 1, then 6.”",
          stuck="Gate: if 16 is not secure, stay on 16 with cubes before 17.", tools=[TF_(16)]),
        N("In this problem we check a full ten frame.", "Every space has a counter, so it is 1 full ten.",
          ["Look at every space.", "No empty space: full.", "Circle Yes."], "Gesture: sweep a hand over the full frame.",
          "Count the counters 1 to 10 with a finger.", "Circling No (counts 9). Response: “Touch each one.”", tools=[TF_(10)]),
        N("In this problem we count on from 10.", "After 12 comes 13.", ["Say 10, 11, 12.", "Say the next number.", "Write 13."],
          "Choral count with a clap on 13.", "Point along a number track 10 to 15.", "Writing 31. Response: “Say it: thir-teen. 1 then 3.”",
          tools=[dict(NT(10, 13), hide=[13])]),
    ],
    "ido": [
        N("In this problem we see 17 on two ten frames.", "The full frame is 1 ten. The 7 yellow ones make 17. The 1 in 17 is the ten.",
          ["Point to the full frame: 1 ten.", "Count the yellow ones: 7.", "Say the stem.", "Write 7."],
          "Frame: “17 is made up of 1 full ten and 7 ones.”", "Use two ten frames and counters.",
          "Writing 17 in the box. Response: “How many ones in the second frame?”",
          say="“Is the ten frame full? So how many tens?”", student="“17 is made up of 1 full ten and 7 ones.”", tools=[TF_(17)]),
        N("In this problem we write 18.", "1 ten and 8 ones is 18. 8 ones and 2 empty spaces make a frame of 10.",
          ["Full frame: 10.", "Count on: 11 to 18.", "Write 18.", "Count the empty spaces: 2."],
          "Frame: “18 is 1 ten and 8 ones. There are 2 empty spaces.”", "Point to each empty space and count.",
          "Writing 108. Response: “The 1 already means 1 ten. Write 1, then 8.”", tools=[TF_(18)]),
    ],
    "wedo": [
        N("In this problem we write a teen number as 10 + ones.", "The full frame is 10. 7 more ones. 10 + 7 = 17.",
          ["The full frame is 10.", "Count the ones: 7.", "Write 7.", "Write the total: 17."], "Frame: “10 + 7 = 17.”",
          "Cover the second frame, then uncover it.", "Writing 10 + 7 = 107. Response: “The 1 is the ten. 1, then 7.”",
          tools=[TF_(17)]),
        N("In this problem we count beads on a bead string.", "10 red beads is 1 ten. Count on the white beads to 18.",
          ["10 red beads: 1 ten.", "Count on: 11 to 18.", "Write 18."], "Partner A points, partner B counts on from 10.",
          "Slide beads on a real bead string.", "Counting all from 1 and losing count. Response: “The red ones are 10. Start at 10.”",
          tools=[{"k": "rekenrek", "beads": 20, "show": 18}]),
        N("In this problem we choose the number for the ten frames.", "1 full ten and 9 ones is 19. 1 empty space.",
          ["Full frame: 10.", "Count the ones: 9.", "Circle 19."], "Forced choice: “Is it 18 or 19?”",
          "Count the empty spaces: 1 more makes 20.", "Circling 17. Response: “Count the yellow ones again.”", tools=[TF_(19)]),
        N("In this problem we check Jassim's numbers.", "From 11 to 19 every number comes once. 18 is missing.",
          ["Read the cards: 11 to 17.", "The next card is 19.", "Write 18."], "Frame: “18 is missing.”",
          "Put number cards 11 to 19 in order.", "Writing 20. Response: “Count from 17: 17, 18, 19.”", tools=[dict(NT(11, 19), hide=[18])]),
    ],
    "youdo": [
        N("In this problem we write 17.", "1 full ten and 7 ones is 17.", ["Full frame: 10.", "Count on: 11 to 17.", "Write 17."],
          "Frame: “The number is 17.”", "Touch each yellow counter.", "Writing 71. Response: “Write the ten first.”",
          tell="“Start at 10. Count on the ones.”", tools=[TF_(17)]),
        N("In this problem we count empty spaces.", "19 has 9 ones, so 1 space is empty.",
          ["Look at the second frame.", "Point to the empty space.", "Write 1."], "Frame: “There is 1 empty space.”",
          "Put a finger on each empty space.", "Writing 9 (the ones). Response: “Count the empty spaces only.”",
          tell="“Empty means no counter.”", tools=[TF_(19)]),
        N("In this problem we say 18 as 1 ten and ones.", "18 is 1 full ten and 8 ones.", ["Full frame: 1 ten.", "Count the ones: 8.", "Write 8."],
          "Frame: “18 is made up of 1 full ten and 8 ones.”", "Use two ten frames and counters.",
          "Writing 18. Response: “How many ones?”", tell="“Count the yellow ones.”", tools=[TF_(18)]),
        N("In this problem we write 10 + 9.", "The full frame is 10. 9 more ones. 10 + 9 = 19.",
          ["Full frame: 10.", "Count the ones: 9.", "Write 9, then 19."], "Frame: “10 + 9 = 19.”",
          "Cover the full frame and say 10.", "Writing 109. Response: “1 ten and 9 ones. 1, then 9.”",
          tell="“The first box is the ones. The last box is the total.”", tools=[TF_(19)]),
        N("In this problem we read 1 ten and 7 ones.", "The rod is 1 ten. 7 cubes are ones. 17.",
          ["The rod is 10.", "Count the cubes: 7.", "Circle 17."], "Forced choice: “17 or 71?”",
          "Lay 10 cubes beside the rod.", "Circling 71. Response: “The ten comes first.”",
          tell="“Look out: 71 and 107 are not right.”", tools=[{"k": "bundles", "tens": 1, "ones": 7}]),
        N("In this problem we draw 18.", "Fill the first frame: 10. Then 8 ones in the next frame.",
          ["Fill the first frame: 10 counters.", "Draw 8 in the next frame.", "Check: 2 empty spaces."],
          "Frame: “18 is 1 full ten and 8 ones.”", "Use real counters first, then draw.",
          "Drawing 18 in a row. Response: “Fill one ten frame first.”", tell="“Fill the first frame before the second.”", tools=[TF_(18)]),
        N("In this problem we check Khawla's number.", "Khawla wrote 10 and then 8. The 1 is the ten, so it is 18.",
          ["Count: 1 ten and 8 ones.", "Circle False.", "Write 18."], "Frame: “False. It shows 18.”",
          "Write 18 on a place value card: 1 ten, 8 ones.", "Circling True. Response: “Do we write the 10 and then 8?”",
          tell="“Read Khawla's number. Is it the same as the ten frames?”", reveals="Spots the 108 error. Skip if overloaded.", tools=[TF_(18)]),
        N("In this problem we find the whole.", "The parts are 10 and 9. The whole is 19.",
          ["Read the parts: 10 and 9.", "1 ten and 9 ones.", "Write 19."], "Frame: “10 and 9 make 19.”",
          "Build the parts on two ten frames.", "Writing 109. Response: “1 ten, 9 ones: 19.”",
          tell="“The whole goes in the top circle.”", reveals="Links the part-whole to the ten frames. Skip if overloaded.",
          tools=[dict(PW("?", 10, 9), answer=19)]),
    ],
    "exit": [
        N("In this problem we say 19 as 1 ten and ones.", "19 is 1 full ten and 9 ones.", ["Full frame: 1.", "Ones: 9."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 9 and 1 swapped. Note it for tomorrow.",
          reveals="1 and 9: reads 19 as 1 ten and 9 ones."),
        N("In this problem we write the number.", "1 ten and 8 ones is 18.", ["Full frame: 10.", "Count on: 18."],
          "Read the question aloud.", "Read aloud.", "Writing 108. Note it.", reveals="18: writes the ten first."),
    ],
})

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _teen(n, ask="number"):
    o = n - 10
    return dict(concrete=["Fill a ten frame with 10 red counters: 1 full ten.", f"Put {o} yellow counters on a second frame.",
                          f"Say: “10, then {', '.join(str(10 + i) for i in range(1, o + 1))}.” 1 ten and {o} ones is {n}."],
                visual=["Draw 2 ten frames.", f"Fill the first. Draw {o} dots in the second ({10 - o} empty).", f"Write {n}: the 1 ten first, then {o}."],
                say=f"“The full frame is 1 ten. {o} more ones. {n} is 1 ten and {o} ones. We write the ten first.”",
                tools=[{"k": "tenframe", "count": 10, "count2": o, "frames": 2}, {"k": "bundles", "tens": 1, "ones": o}])


_SUP = {
    "prereq": [_teen(16),
               dict(concrete=["Put counters on a ten frame, 1 in each space.", "Count to 10. Is any space empty? No: full."], visual=["Put a dot in each box as you count.", "10 dots, no gaps: full."],
                    say="“10 counters fill the frame. It is full.”", tools=[TF_(10)]),
               dict(concrete=["Put a counter on 12 on a number track.", "Step 1 box: 13."], visual=["Draw a track 10 to 13.", "Write 13 in the last box."],
                    say="“10, 11, 12, 13. Each is 1 more.”", tools=[{"k": "numbertrack", "from": 10, "to": 14, "marker": 12}])],
    "ido": [_teen(17), _teen(18)],
    "wedo": [_teen(17), dict(concrete=["Use a 20-bead rekenrek: slide 10 red beads.", "Slide 8 more: 11 to 18."], visual=["Draw 10 beads and 8 beads.", "Count on from 10: 18."],
                             say="“10 red beads is 1 ten. 8 more is 18.”", tools=[{"k": "rekenrek", "beads": 20, "show": 18}]),
             _teen(19),
             dict(concrete=["Lay number cards 11 to 19 in order.", "Count along: 16, 17, 18, 19.", "The 18 card is missing."], visual=["Point to each card and say it.", "Stop at the gap: 18."],
                  say="“We count in order: 17, 18, 19. 18 is missing.”", tools=[{"k": "numcards", "from": 11, "to": 19, "hide": [18]}])],
    "youdo": [_teen(17),
              dict(concrete=["Build 19 on 2 ten frames.", "Touch each empty space: 1."], visual=["Draw the second frame with 9 dots.", "Ring the empty box: 1."],
                   say="“9 ones and 1 empty space make 10. 1 more would make 20.”", tools=[{"k": "tenframe", "count": 10, "count2": 9, "frames": 2}]),
              _teen(18), _teen(19), _teen(17), _teen(18),
              dict(concrete=["Build 18 on 2 ten frames.", "Count: 10, then 11 to 18.", "108 would be far more: Khawla is wrong."],
                   visual=["Write 1 for the full frame, 8 for the ones: 18.", "Cross out the 0 in 108."], say="“The 1 already means 1 ten. 1 ten and 8 ones is 18, not 108.”",
                   tools=[{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}]),
              dict(concrete=["Put 10 counters and 9 counters on a part-whole mat.", "Push them all into the whole: count on from 10: 19."], visual=["Draw the part-whole: 10 and 9.", "Write 19 in the whole."],
                   say="“10 and 9 make 19. The whole is 19.”", tools=[{"k": "partwhole", "whole": "?", "parts": [10, 9], "answer": 19}])],
    "exit": [_teen(19), _teen(18)],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 8 apples.", steps=["Touch each apple once.", "Count: 1 to 8.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 apples.”", tier2="Count 8 real objects.",
        watch="Counting an apple twice. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 8}],
        support=dict(concrete=["Put 8 cubes in a line.", "Move each one as you count."], visual=["Cross out each apple as you count.", "Write 8."],
                     say="“The last number tells how many: 8.”", tools=[TF_(8)])),
    _gd(intro="In this box we count the sides of a triangle.", steps=["Put a finger on 1 side.", "Trace and count each side.", "Write 3."],
        point="A triangle has 3 straight sides.", ell="Frame: “A triangle has 3 sides.”", tier2="Trace a real triangle block.",
        watch="Counting a side twice. Say: “Start at a corner. Stop when you get back.”", tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}],
        support=dict(concrete=["Make a triangle with 3 straws.", "Count the straws: 3."], visual=["Put a dot on each side.", "Count the dots: 3."],
                     say="“3 straight sides make a triangle.”", tools=[{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The low side is heavier.", "Circle the book."],
        point="The heavier thing pulls its side down.", ell="Frame: “The book is heavier.”", tier2="Hold a book and an apple, one in each hand.",
        watch="Circling the apple (the side that is up). Say: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}],
        support=dict(concrete=["Hold a book in one hand and an apple in the other.", "Which hand goes down? The book."], visual=["Draw an arrow down on the low side.", "The low side is heavier."],
                     say="“Heavier goes down. The book is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}])),
    _gd(intro="In this box we take 1 from 6.", steps=["Show 6 counters.", "Take away 1.", "Count: 5."],
        point="6 take away 1 is 5: 1 less is the number before.", ell="Frame: “6 take away 1 is 5.”", tier2="Use 6 fingers and fold down 1.",
        watch="Writing 7. Say: “Minus means take away. Fewer or more?”", tools=[{"k": "fingers", "n": 6}],
        support=dict(concrete=["Hold up 6 fingers.", "Fold down 1.", "Count the fingers up: 5."], visual=["Draw 6 dots.", "Cross out 1.", "Count the rest: 5."],
                     say="“6 take away 1 is 5.”", tools=[TF_(6), {"k": "numbertrack", "from": 1, "to": 6, "marker": 6}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A teen number is 1 ten and some ones: the double ten frame (a full frame is the ten, the ones in the second frame;
# the lesson's model) first; the ten rod (bundle) and loose ones second; the third view is the 20 bead rekenrek (10 red
# beads and the white ones), the part-whole of 10 and the ones, or the tens-and-ones arrow cards (planned: 10 and 3 stack
# to 13, never 103 or 31) when the digits are the trap.
from lessons import set_best, set_support_tools  # noqa: E402
T2 = lambda o: {"k": "tenframe", "count": 10, "count2": o, "frames": 2}
BU = lambda o, t=1: {"k": "bundles", "tens": t, "ones": o}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
PW = lambda o, q="o": {"k": "partwhole", "whole": "?" if q == "w" else 10 + o, "parts": [10, "?" if q == "o" else o], "answer": 10 + o if q == "w" else o}
PF = lambda o: {"k": "partwhole", "whole": 10 + o, "parts": [10, o]}
AC = lambda n: {"k": "arrowcards", "n": n, "split": True}
TEEN = lambda o: [T2(o), BU(o), RK(10 + o)]
PART = lambda o: [T2(o), BU(o), PW(o)]
DIG = lambda o: [T2(o), AC(10 + o), BU(o)]
SUP = lambda o: ([T2(o), BU(o)], PF(o))
BEAD = lambda o: (RK(10 + o), T2(o))
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 8, "kind": "apple", "layout": "scatter"}, {"k": "objects", "kind": "apple", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "objects", "items": [{"kind": "cup", "n": 1}, {"kind": "apple", "n": 1}]}],
        [{"k": "numbertrack", "from": 1, "to": 6, "marker": 6, "hide": [5]}, {"k": "fingers", "n": 6}, {"k": "tenframe", "count": 6}],
    ],
    "prereq": [TEEN(6), [{"k": "tenframe", "count": 10}, {"k": "rod", "n": 1}, {"k": "fingers", "n": 10}], [{"k": "numbertrack", "from": 10, "to": 14, "marker": 12, "hide": [13]}, T2(3), RK(13)]],
    "ido": [PART(7), TEEN(8)],
    "wedo": [[T2(7), {"k": "partwhole", "whole": "?", "parts": [10, 7], "answer": 17}, BU(7)], [RK(18), T2(8), BU(8)], TEEN(9),
             [{"k": "numcards", "from": 11, "to": 19, "hide": [18]}, {"k": "numbertrack", "from": 11, "to": 19, "hide": [18]}, T2(8)]],
    "youdo": [TEEN(7), [T2(9), {"k": "partwhole", "whole": 10, "parts": [9, "?"], "answer": 1}, RK(19)], PART(8), [T2(9), PW(9, "w"), BU(9)], DIG(7), [T2(8), BU(8), {"k": "cube", "towers": [10, 8]}],
              DIG(8), [PW(9, "w"), T2(9), BU(9)]],
    "exit": [PART(9), TEEN(8)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "tenframe", "count": 8}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}, {"k": "scale", "mode": "balance", "left": ["cup"], "right": ["apple"]}),
        ({"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 1, "to": 6, "marker": 6}),
    ],
    "prereq": [SUP(6), ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10}), (T2(2), {"k": "numbertrack", "from": 10, "to": 14, "marker": 12})],
    "ido": [SUP(7), SUP(8)],
    "wedo": [SUP(7), BEAD(8), SUP(9), ({"k": "numcards", "from": 11, "to": 19, "hide": [18]}, {"k": "numbertrack", "from": 11, "to": 19, "hide": [18]})],
    "youdo": [SUP(7), (T2(9), T2(9)), SUP(8), SUP(9), (BU(7), AC(17)), SUP(8), (T2(8), AC(18)), (BU(9), PW(9, "w"))],
    "exit": [SUP(9), SUP(8)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides']}),
        dict(mode='hold_up', card='word', prompt='Show the book card or the apple card.', choices=['book', 'apple'], answer='book', correct_when='Shows book: the book', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['apple']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 1, 'to': 6, 'marker': 6, 'hide': [5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numbertrack', 'from': 10, 'to': 14, 'marker': 12, 'hide': [13]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='10 + 7 = ___', correct_when='Says it (or points while the adult says it): 10 + 7 = 17', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'rekenrek', 'beads': 20, 'show': 18}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: c) 19', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'numcards', 'from': 11, 'to': 19, 'hide': [18]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='say', prompt='Say the number sentence.', frame='10 + 9 = ___', correct_when='Says it (or points while the adult says it): 10 + 9 = 19', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: b) 17', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
        dict(mode='build', prompt='Put 18 counters: fill the first ten frame, then put 8 in the next.', correct_when='Builds it: 10 counters in the first frame and 8 in the second frame', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It shows 18.', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'partwhole', 'whole': '?', 'parts': [10, 9], 'answer': 19}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 1; 9', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_ONES = lambda o: dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[o - 1, o, o + 1], answer=o,
                       correct_when=f'Shows {o} (fingers or the {o} card): {o}', tool=T2(o))
# decision 7: a partly worked We Do 1 (the I Do 1 type): the full ten is already named; students write the ones
add_problem(L, "wedo", dict(prompt="Complete the sentence.", svg=teen_v(19), work=fr("The red frame is full: 1 ten.") + fr("19 is 1 ten and {B} ones."), a="9",
                            notes="Partly worked: the full frame is named as 1 ten. Students count the ones and write 9."),
            dict(intro="In this problem we finish the last step.", point="The full frame is 1 ten: it is done. 9 yellow counters are 9 ones. 19 is 1 ten and 9 ones.",
                 steps=["Read the first line: the red frame is 1 ten.", "Count the yellow counters: 9.", "Students write 9."],
                 say="“The ten is done. How many ones? Write it.”", student="“19 is made up of 1 full ten and 9 ones.”",
                 ell="Frame: “19 is 1 ten and ___ ones.”", tier2="Build 19 on two real ten frames with counters.",
                 watch="Writing 1 (counts the empty space). Response: “Count the yellow counters, not the empty space.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with counters and count to 10.", tools=[TF_(19)]),
            _teen(19), best=PART(9), tools=SUP(9), nopencil=_ONES(9), at=0)
# decision 7: 3 ★ problems of one type in a row (the I Do 1 type: ___ is 1 ten and ___ ones): 18, and a new 19 and 17
move(L, "youdo", 2, 0)
for _at, _n in ((1, 19), (2, 17)):
    _o = _n - 10
    add_problem(L, "youdo", dict(stars=1, prompt="Complete the sentence.", svg=teen_v(_n), work=fr(f"{_n} is 1 ten and {{B}} ones."), a=str(_o)),
                dict(intro=f"In this problem we say {_n} as 1 ten and ones.", point=f"★ {_n} is 1 full ten and {_o} ones.",
                     steps=["Full frame: 1 ten.", f"Count the ones: {_o}.", f"Write {_o}."], tell="“Count the yellow ones.”",
                     ell=f"Frame: “{_n} is made up of 1 full ten and {_o} ones.”", tier2="Use two ten frames and counters.",
                     watch=f"Writing {_n}. Response: “How many ones?”",
                     stuck="Reteach the prerequisite: a full ten frame is 10. Fill a frame with counters and count to 10.", tools=[TF_(_n)]),
                _teen(_n), best=PART(_o), tools=SUP(_o), nopencil=_ONES(_o), at=_at)
set_stars(L["youdo"][3], 2)     # write the number 17 and count the empty spaces follow as ★★
set_stars(L["youdo"][4], 2)
_F = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with counters and count to 10."
_O = "Reteach the prerequisite: count on from 10. Point to the full frame, say “10”, then touch each yellow counter: 11, 12, 13 ..."
_D = "Reteach the prerequisite: write the teen numbers. Lay number card 10, put card 8 over the 0: 18, not 108 or 81."
_E = "Reteach the prerequisite: full and empty. Put a finger on each empty space of a ten frame and count them."
fill_teacher(L, {
    "prereq": [("“1 full ten and 6 ones. Write the ten first.”", None), ("“Is every space full?”", "Reteach the prerequisite: count to 10 with 1 touch for each counter."),
               ("“10, 11, 12. What comes next?”", "Reteach the prerequisite: say the numbers 10 to 15 in order on a number track.")],
    "ido": [(None, _F), ("“The full frame is 10. Count on. Write the ten first.”", _D)],
    "wedo": [(None, None), ("“The full frame is 10. How many more? What is the total?”", _O), ("“10 red beads. Start at 10 and count on.”", _O),
             ("“Is it 18 or 19? Count the yellow ones.”", _O), ("“Read the cards. Which number is missing?”", "Reteach the prerequisite: say the numbers 11 to 19 in order on a number track.")],
    "youdo": [(None, _F), (None, None), (None, None), (None, _D), (None, _E), (None, _O), (None, _D), (None, _F), (None, _D), (None, _O)],
    "exit": [("“Read it yourself. How many tens? How many ones?”", _F), ("“Read it yourself. Write the ten first.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "___ is 1 ten and ___ ones" problems
