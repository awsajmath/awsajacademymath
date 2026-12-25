"""Grade 1 · Add by making 10 (G1 W04, support block).
Sources: WRM Year 2 Autumn Block 2 (Addition and subtraction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub). Add two 1-digit numbers by making 10 first: break apart one number to fill the other up to 10, then
add the rest (8 + 5 = 8 + 2 + 3 = 10 + 3 = 13). Models: two ten frames, a number line with 2 jumps, a part-whole split.
CCSS test type added (OA test Q9): “9 + 7 is the same as 10 + ___”. Test formats practised: column addition, 4-option
multiple choice, "circle all that apply", True / False, "Explain". Simplified for Grade 1 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, nlj, frames, frames_start, cg,
                        lines, NL_T, PW_T, TF_T, COL_T)

MK = ("{a} + {{B}} = 10", "10 + {{B}} = {{B}}")
mk = lambda a: frs(*(t.format(a=a) for t in MK))

WARM4 = [
    calc("5 + 5 =", "10", "Doubles", "fluency"),
    Wm(big("7 + {B} = 10"), "3", "7 + ___ = 10", "Number bonds to 10", "last week"),
    Wm(big("4 tens and 3 ones = {B}"), "43", "4 tens and 3 ones = ___", "Place value", "last month"),
    calc("9 − 4 =", "5", "Subtract", "last term"),
]

L = dict(
    id="G1_Add_by_making_10", warm_h=30, check_h=46,
    tools=["tenframe", "numberline", "partwhole", "counters"],
    grade="Grade 1",
    title="Add by making 10",
    ican="I can add by making 10 first.",
    ccss="1.OA.B.3, 1.OA.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 6",
    prereq=[
        dict(q=big("6 + {B} = 10"), a="4", slide="6 + ___ = 10"),
        dict(q=big("10 + 3 = {B}"), a="13", slide="10 + 3 = ___"),
        dict(q=big("5 = 2 + {B}"), a="3", slide="5 = 2 + ___"),
    ],
    intro=dict(
        vocab=[("make 10", "fill a ten frame: 10 in all"), ("number bond", "2 numbers that make a number: 8 and 2 make 10"),
               ("partition", "split a number into parts")],
        svg=frames(8, 5),
        rule="Fill the ten frame first. Then add the rest.",
        stem="I break apart ___ into ___ and ___. ___ + ___ = 10. 10 + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 8 + 5. Fill the ten frame first.", svg=frames(8, 5), work=mk(8), a="2; 3; 13",
             notes="8 red. 2 blue fill the frame: 10. 3 blue are left: 10 + 3 = 13."),
        dict(prompt="Find 9 + 4. Jump to 10 first.", svg=nlj(9, 13, [(9, 10, "+1"), (10, 13, "+3")], w=520, fs=40),
             work=frs("4 = 1 + {B}", "9 + 4 = {B}"), a="3; 13", notes="9 needs 1 to make 10. 4 is 1 and 3. 10 + 3 = 13."),
    ],
    wedo=[
        dict(prompt="Find 7 + 6. Fill the ten frame first.", svg=frames_start(7, 6), work=mk(7), a="3; 3; 13"),
        dict(prompt="Complete the sentence.", work=big("9 + 7 is the same as 10 + {B}") + big("8 + 6 is the same as 10 + {B}"), a="6; 4"),
        dict(prompt="Circle True or False.", work=tf_rows("8 + 6 = 10 + 5", "9 + 3 = 10 + 2"), a="False: 8 + 6 = 10 + 4. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 9 + 3. Fill the ten frame first.", svg=frames_start(9, 3), work=mk(9), a="1; 2; 12"),
        dict(stars=1, prompt="Find 6 + 5. Fill the ten frame first.", svg=frames_start(6, 5), work=mk(6), a="4; 1; 11"),
        dict(stars=1, prompt="Complete.", svg=nlj(8, 15, [(8, 10, "+2"), (10, 15, "+5")], w=400, fs=34), work=fr("8 + 7 = {B}"), a="15"),
        dict(stars=2, prompt="Complete the sentence.", work=big("7 + 5 is the same as 10 + {B}") + big("9 + 8 is the same as 10 + {B}"), a="2; 7"),
        dict(stars=2, prompt="Add. Make 10 to help.", svg=cg([" 9", " 5", "??"], n=2, lines=(1,), op={1: "+"}, cw=70, rh=70, fs=46),
             a="14"),
        dict(stars=2, prompt="Circle all that make 13.", work=mc(["9 + 4", "8 + 5", "7 + 5", "6 + 7"]), a="a), b) and d). 7 + 5 = 12."),
        dict(stars=3, prompt="There are 9 red cars and 5 blue cars. Then 2 more cars come. Find how many cars there are now.",
             work=frs("9 + 5 = {B}", "{B} + 2 = {B}"), a="14; 14 + 2 = 16. 16 cars.", multistep=True),
        dict(stars=3, prompt="Find 9 + 6 and 10 + 5. Explain which is easier.",
             work=frs("9 + 6 = {B}", "10 + 5 = {B}") + lines(1), a="15; 15. 10 + 5 is easier: 10 and 5 is 15. They are the same."),
    ],
    exit=[
        dict(wide=True, prompt="Make 10 to add 8 + 5.", work=mk(8), a="2; 3; 13"),
        dict(wide=True, prompt="Complete the sentence.", work=big("9 + 7 is the same as 10 + {B}"), a="6"),
    ],
)
L["student_intro"] = "In this lesson we will add by making 10 first. Then we add the rest."
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 6 · Add by making 10"
L["guide_url"] = "https://drive.google.com/file/d/1f2hOHspCZuDQe3CxXYari9x7wMxaC7_m/view"
L["guide"] = guide(
    one="Add two 1-digit numbers by making 10 first: fill one number up to 10, then add what is left: “I break apart ___ into ___ and ___ to make 10, then add the rest.”",
    dnm="10 + 5 is easier than 8 + 7, and they are the same. Split the SECOND number to fill the first up to 10.",
    model="Two ten frames: fill the first frame, the rest go in the second. Then a number line with a jump to 10.",
    avoid="Counting on in 1s on fingers; splitting the number the wrong way (8 + 5 as 4 + 1).",
    strands=["doubles (fluency)", "number bonds to 10 (last week)", "place value (last month)", "subtract (last term)"],
    checks=["6 + 4 = 10.", "10 + 3 = 13.", "5 = 2 + 3."],
    gate="if a student does not know the bonds to 10, run the instructional assistant pre-teach first with a ten frame.",
    vocab=[("make 10", "fill a ten frame: 10 in all"), ("number bond", "2 numbers that make a number"), ("partition", "split a number into parts")],
    words=["“How many more to make 10?”", "“How many are left?”", "“Why is 10 + 3 easy?”"],
    routine="Fill the frame → say the bond → count what is left → 10 + the rest.",
    route=["8 + 5 on 2 ten frames: 2 fill the frame, 3 are left: 13.", "9 + 4 on a number line: +1 to 10, then +3.",
           "Say it as 10 + ___: 9 + 7 is the same as 10 + 6.", "Which is easier: 9 + 6 or 10 + 5?"],
    ido_watch=["<b>Counts all 13 counters one by one:</b> “The frame is full. That is 10. Count on: 11, 12, 13.”",
               "<b>Splits 4 as 2 and 2:</b> “9 needs how many to make 10? 1.”"],
    talk="Partner A says: “7 needs 3 to make 10.” Partner B says: “3 are left. 10 + 3 = 13.” Swap.",
    wedo_watch=["<b>Writes 10 + 7 for 9 + 7:</b> “Move 1 to fill the frame. How many are left?”", "<b>Circles True for 8 + 6 = 10 + 5:</b> “Fill the frame: 2 move. How many are left?”"],
    stuck="Go back to real ten frames and counters. Move the counters one at a time to fill the frame.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and counters on the tables.",
    skip="Protect: the ten frame problems (★) and the “same as 10 + ___” sentences. Leave the Explain problem if needed.",
    exits=["2, 3, 13. Shows: breaks apart to make 10, then adds the rest.", "6. Shows: knows 9 + 7 is the same as 10 + 6."],
    show="True or false: 8 + 6 = 10 + 5. “How do you know?” (False: 8 + 6 = 10 + 4.)",
    stems="“___ needs ___ to make 10.” “___ are left.” “___ + ___ is the same as 10 + ___.”",
    support="Ten frames (2 per student), 2 colors of counters, a 0 to 20 number line, a part-whole mat.",
)
finish_warm(L, WARM4, "Counters for box 1; a ten frame for box 2; rods and cubes for box 3; a number line for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: make 10, number bond, break apart.",
                      point="A full ten frame is 10. When we fill it first, the rest is easy to add: 10 + 3 is 13. So 8 + 5 is the same as 10 + 3.",
                      ell="Point to the full frame: “make 10”. Split 5 counters into 2 and 3: “break apart”. Choral, partner, alone.",
                      student="“8 needs 2 to make 10. 3 are left. 10 + 3 = 13.”",
                      tier2="Real ten frames and 2 colors of counters. Move 1 counter at a time into the first frame.",
                      watch="Students who count all from 1. Response: “The frame is full: 10. Count on from 10.”")

attach(L, {
    "prereq": [
        N("In this problem we find a bond to 10.", "6 and 4 make 10: 4 spaces are empty in the frame.", ["Show 6 on a ten frame.", "Count the empty spaces: 4.", "Write 4."],
          "Frame: “6 and ___ make 10.”", "Ten frame with 6 counters.", "Writing 16. Response: “Count the empty spaces.”", tools=[TF_T(6)]),
        N("In this problem we add 10 and ones.", "10 + 3 is 1 ten and 3 ones: 13.", ["Say 10.", "Count on 3: 11, 12, 13.", "Write 13."],
          "Frame: “10 + 3 = ___.”", "A full frame and 3 more.", "Writing 103. Response: “10 and 3 is 13.”", tools=[TF_T(10, 3)]),
        N("In this problem we break apart 5.", "5 is 2 and 3: the parts make the whole.", ["Start at 2.", "Count on to 5: 3.", "Write 3."],
          "Frame: “5 is 2 and ___.”", "5 cubes; break off 2.", "Writing 7. Response: “The parts make 5.”",
          stuck="Gate: if bonds to 10 are not secure, run the instructional assistant pre-teach.", tools=[PW_T(5, [2, "?"])]),
    ],
    "ido": [
        N("In this problem we fill the ten frame.", "8 needs 2 more to fill the frame. Then 3 are left. 10 and 3 is 13.",
          ["Show 8 red.", "Move 2 blue to fill the frame.", "3 blue are left.", "10 + 3 = 13."],
          "Point to the full frame. Frame: “8 needs 2 to make 10.”", "Real ten frames; move 1 counter at a time.",
          "Counting all from 1. Response: “The frame is full: 10.”", say="“How many more to make 10?”", tools=[TF_T(8, 5)]),
        N("In this problem we jump to 10.", "9 needs 1 to make 10, so 4 splits into 1 and 3.",
          ["Jump +1 to 10.", "4 = 1 + 3.", "Jump +3 to 13.", "Write 13."], "Frame: “I add 1 to get to 10. Then I add 3 more.”",
          "A number line with every number.", "Jumping 4 from 10 (14). Response: “We used 1 already. How many are left?”",
          say="“How many are left?”", tools=[NL_T(0, 20, 1, jumps=[[9, 10, "+1"], [10, 13, "+3"]])]),
    ],
    "wedo": [
        N("In this problem we add 7 and 6.", "7 needs 3 to make 10; 6 is 3 and 3, so 10 + 3 = 13.", ["7 + 3 = 10.", "3 are left.", "10 + 3 = 13."],
          "Partners say the 2 steps.", "Ten frames.", "Writing 10 + 6. Response: “3 moved. How many are left?”", tools=[TF_T(7, 6)]),
        N("In this problem we say it as 10 + ___.", "9 + 7: 1 moves to fill the 10, 6 are left: 10 + 6. 8 + 6: 2 move, 4 are left: 10 + 4.",
          ["How many fill the 10?", "How many are left?", "Write the number left."], "Frame: “9 + 7 is the same as 10 + ___.”",
          "Ten frames: 9 and 7.", "Writing 7. Response: “1 moved. How many are left?”", tools=[TF_T(9, 7)]),
        N("In this problem we check 2 facts.", "8 + 6: 2 fill the frame, 4 are left: 10 + 4, not 10 + 5. 9 + 3: 1 fills, 2 are left: 10 + 2.",
          ["Fill the frame.", "Count what is left.", "Circle False, then True."], "Frame: “It is false because ___.”",
          "Ten frames.", "Circling True for 8 + 6 = 10 + 5. Response: “Both sides must be the same: 14 and 15?”", tools=[TF_T(8, 6)]),
    ],
    "youdo": [
        N("In this problem we fill the ten frame.", "9 needs 1; 3 is 1 and 2: 10 + 2 = 12.", ["9 + 1 = 10.", "2 are left.", "10 + 2 = 12."],
          "Frame: “9 needs ___ to make 10.”", "Ten frames.", "Writing 13. Response: “1 moved. How many are left?”", tell="“Fill the frame first.”", tools=[TF_T(9, 3)]),
        N("In this problem we fill the ten frame.", "6 needs 4; 5 is 4 and 1: 10 + 1 = 11.", ["6 + 4 = 10.", "1 is left.", "10 + 1 = 11."],
          "Frame: “6 needs ___ to make 10.”", "Ten frames.", "Writing 10 + 5. Response: “4 moved. How many are left?”", tell="“Count the empty spaces.”", tools=[TF_T(6, 5)]),
        N("In this problem we read 2 jumps.", "8 + 2 = 10, then 5 more: 15.", ["Read +2 to 10.", "Read +5.", "Write 15."],
          "Frame: “I add 2 to get to 10.”", "Point to each jump.", "Writing 7. Response: “Read the end of the jumps.”", tell="“Look where the jumps stop.”",
          tools=[NL_T(0, 20, 1, jumps=[[8, 10, "+2"], [10, 15, "+5"]])]),
        N("In this problem we write 10 + ___.", "7 + 5: 3 fill the 10, 2 are left. 9 + 8: 1 fills the 10, 7 are left.", ["How many fill the 10?", "How many are left?"],
          "Frame: “___ + ___ is the same as 10 + ___.”", "Ten frames.", "Writing 5 (the second number). Response: “Some moved. How many are left?”",
          tell="“Some go to fill the 10.”", tools=[TF_T(7, 5)]),
        N("In this problem we add in a column.", "9 + 5: 9 needs 1 to make 10, 4 are left: 14. Write 1 ten and 4 ones.", ["9 + 1 = 10.", "4 are left: 14.", "Write 1 in tens, 4 in ones."],
          "Frame: “9 + 5 = ___.”", "Ten frames beside the column.", "Writing 14 in the ones box. Response: “1 ten, 4 ones: 1 digit in each box.”",
          tell="“1 digit in each box.”", tools=[COL_T("+", 9, 5)]),
        N("In this problem we circle all that make 13.", "9 + 4 = 10 + 3, 8 + 5 = 10 + 3, 6 + 7 = 10 + 3. 7 + 5 = 10 + 2 = 12.",
          ["Make 10 for each.", "Is it 10 + 3?", "Circle a), b) and d)."], "Frame: “___ + ___ = 10 + 3.”", "Ten frames.", "Circling only one. Response: “Check every one.”",
          tell="“Check all 4.”", tools=[TF_T(9, 4)]),
        N("In this problem we add 3 numbers.", "9 + 5 makes 10 + 4 = 14. Then 2 more: 16.", ["9 + 5 = 14.", "14 + 2 = 16.", "16 cars."],
          "Pre-teach “then 2 more come”. Frame: “There are ___ cars now.”", "Counters: red, blue, then 2 more.",
          "Adding only 9 + 5. Response: “More cars came.”", tell="“Do 1 step at a time.”", reveals="Makes 10 in a story. Skip if overloaded.", tools=[TF_T(9, 5)]),
        N("In this problem we explain.", "9 + 6 is the same as 10 + 5: both are 15. 10 + 5 is easier because we just say 15.",
          ["9 + 6 = 15.", "10 + 5 = 15.", "Say why 10 + 5 is easier."], "Frame: “10 + 5 is easier because ___.”", "Ten frames for both.",
          "Saying they are different. Response: “Count both. Are they the same?”", tell="“Work out both first.”",
          reveals="Sees why making 10 helps. Skip if overloaded.", tools=[TF_T(9, 6)]),
    ],
    "exit": [
        N("In this problem we make 10 to add.", "8 needs 2, 3 are left: 13.", ["8 + 2 = 10, 10 + 3 = 13."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 + 5. Note it.", reveals="Breaks apart to make 10."),
        N("In this problem we fill in the blank.", "1 fills the 10, 6 are left: 10 + 6.", ["9 + 1 = 10, 6 left."], "Read the question aloud.",
          "Read aloud.", "Writing 7. Note it.", reveals="Knows 9 + 7 is the same as 10 + 6."),
    ],
})


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, exit tools, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _m10(a, b):
    f = 10 - a; r = b - f
    return dict(concrete=[f"Put {a} red counters on a ten frame and {b} blue on another.", f"Move {f} blue to fill the first frame.", f"Count the full frame as 10, then {r} more: {a + b}."],
                visual=[f"Draw a part-whole model: {b} is {f} and {r}.", f"Draw a jump from {a} to 10, then {r} more to {a + b}."],
                say=f"“{a} needs {f} to make 10. {r} are left. 10 + {r} = {a + b}.”",
                tools=[TF_T(a, b), NL_T(0, 20, 1, jumps=[[a, 10, f"+{f}"], [10, a + b, f"+{r}"]]), PW_T(b, [f, r])])


_sup(L["prereq"][0], concrete=["Put 6 counters on a ten frame.", "Count the empty squares: 4."], visual=["Draw a ten frame with 6 dots.", "Draw dots in the empty squares: 4."],
     say="“6 and 4 make 10.”", tools=[TF_T(6), PW_T(10, [6, "?"])])
_sup(L["prereq"][1], concrete=["Show a full ten frame and 3 counters.", "Say 10, then count on: 11, 12, 13."], visual=["Draw 1 ten stick and 3 dots.", "Write 1 ten and 3 ones: 13."],
     say="“10 and 3 is 13.”", tools=[TF_T(10, 3), {"k": "bundles", "tens": 1, "ones": 3}])
_sup(L["prereq"][2], concrete=["Make a tower of 5 cubes.", "Snap off 2.", "Count the rest: 3."], visual=["Draw a part-whole model: 5, then 2 and ?", "Draw 5 dots, ring 2. Count the rest."],
     say="“5 is 2 and 3.”", tools=[PW_T(5, [2, "?"]), {"k": "counters", "n": 5}])
_sup(L["ido"][0], **_m10(8, 5))
_sup(L["ido"][1], **_m10(9, 4))
_sup(L["wedo"][0], **_m10(7, 6))
_sup(L["wedo"][1], concrete=["Put 9 and 7 on two ten frames. Move 1: 10 and 6.", "Put 8 and 6 on two ten frames. Move 2: 10 and 4."],
     visual=["Draw part-whole models: 7 is 1 and 6. 6 is 2 and 4.", "Write 10 + 6 and 10 + 4."],
     say="“Same counters, moved. So 9 + 7 is the same as 10 + 6.”", tools=[TF_T(9, 7), TF_T(8, 6), PW_T(7, [1, 6])])
_settools(L["wedo"][2], [TF_T(8, 6), TF_T(9, 3), {"k": "compare", "a": 14, "b": 15}])
_sup(L["wedo"][2], concrete=["Put 8 and 6 on ten frames. Move 2: 10 and 4. So 10 + 5 is wrong.", "Put 9 and 3 on ten frames. Move 1: 10 and 2. True."],
     visual=["Work out each side: 14 and 15; 12 and 12.", "Same on both sides: true."], say="“Both sides must be the same amount.”",
     tools=[TF_T(8, 6), TF_T(9, 3), {"k": "compare", "a": 14, "b": 15}])
_sup(L["youdo"][0], **_m10(9, 3))
_sup(L["youdo"][1], **_m10(6, 5))
_sup(L["youdo"][2], **_m10(8, 7))
_settools(L["youdo"][3], [TF_T(7, 5), TF_T(9, 8)])
_sup(L["youdo"][3], concrete=["Put 7 and 5 on ten frames. Move 3: 10 and 2.", "Put 9 and 8 on ten frames. Move 1: 10 and 7."],
     visual=["Draw part-whole models: 5 is 3 and 2. 8 is 1 and 7.", "Write the part that is left in the box."], say="“Some move to fill the 10. The rest go in the box.”",
     tools=[TF_T(7, 5), TF_T(9, 8), PW_T(8, [1, 7])])
_sup(L["youdo"][4], concrete=["Put 9 and 5 on two ten frames. Move 1 to fill the frame: 10 and 4.", "Swap the full frame for 1 rod: 1 ten and 4 ones."],
     visual=["Draw the part-whole: 5 is 1 and 4.", "Write 1 in the tens box and 4 in the ones box."],
     say="“14 is 1 ten and 4 ones: 1 digit in each box.”", tools=[COL_T("+", 9, 5), {"k": "bundles", "tens": 1, "ones": 4}])
_settools(L["youdo"][5], [TF_T(9, 4), TF_T(8, 5), TF_T(7, 5), TF_T(6, 7)])
_sup(L["youdo"][5], concrete=["Build each on two ten frames.", "Fill the first frame. Is it 10 and 3?", "7 + 5 is 10 and 2: not 13."],
     visual=["Write each as 10 + ___.", "Circle the ones that are 10 + 3."], say="“13 is 10 + 3. Check all 4.”", tools=[TF_T(9, 4), TF_T(8, 5), TF_T(7, 5), TF_T(6, 7)])
_settools(L["youdo"][6], [TF_T(9, 5), NL_T(0, 20, 1, jumps=[[9, 10, "+1"], [10, 14, "+4"], [14, 16, "+2"]])])
_sup(L["youdo"][6], concrete=["Put 9 red and 5 blue cars (counters) on ten frames.", "Move 1 to fill the frame: 14.", "Add 2 more: 16."],
     visual=["Draw a bar: 9, 5 and 2.", "Jump to 10, then 4, then 2: 16."], say="“Make 10 first. Then add the rest, then the 2 more.”",
     tools=[TF_T(9, 5), NL_T(0, 20, 1, jumps=[[9, 10, "+1"], [10, 14, "+4"], [14, 16, "+2"]])])
_sup(L["youdo"][7], concrete=["Put 9 and 6 on ten frames. Move 1: 10 and 5.", "Count both: 15 and 15."], visual=["Draw the frames: 9 + 6 becomes 10 + 5.", "Write 15 under both."],
     say="“They are the same amount. 10 + 5 is easier: we just say 15.”", tools=[TF_T(9, 6), TF_T(10, 5)])
_settools(L["exit"][0], [TF_T(8, 5)])
_sup(L["exit"][0], **_m10(8, 5))
_settools(L["exit"][1], [TF_T(9, 7)])
_sup(L["exit"][1], **_m10(9, 7))

L["warm4_guides"] = [
    _gd(intro="In this box we add the double 5 + 5.", steps=["Show 5 fingers on each hand.", "Count them: 10.", "Write 10."], point="A double is 2 equal parts: 5 and 5 fill a ten frame.",
        ell="Frame: “5 + 5 = ___.”", tier2="Use fingers or a ten frame.", watch="Writing 55. Response: “5 and 5 more. Count them.”",
        tools=[TF_T(5, 0), {"k": "fingers", "n": 10}],
        support=dict(concrete=["Hold up 5 fingers on each hand.", "Count all: 10."], visual=["Draw a ten frame: 5 on top, 5 below.", "It is full: 10."],
                     say="“5 and 5 is 10. Double 5 is 10.”", tools=[{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}])),
    _gd(intro="In this box we find the bond to 10 for 7.", steps=["Show 7 on a ten frame.", "Count the empty squares: 3.", "Write 3."], point="7 and 3 make 10.",
        ell="Frame: “7 and ___ make 10.”", tier2="Use a ten frame.", watch="Writing 17. Response: “Count the empty squares.”",
        tools=[TF_T(7)],
        support=dict(concrete=["Put 7 counters on a ten frame.", "Fill the empty squares: 3."], visual=["Draw a part-whole model: 10, then 7 and ?", "Draw 10 dots, ring 7."],
                     say="“7 needs 3 to make 10.”", tools=[TF_T(7), PW_T(10, [7, "?"])])),
    _gd(intro="In this box we make a number from tens and ones.", steps=["4 tens is 40.", "3 ones is 3.", "40 and 3 is 43."], point="Tens first, then ones: 43.",
        ell="Frame: “4 tens and 3 ones is ___.”", tier2="Use rods and cubes.", watch="Writing 34 or 7. Response: “Tens digit first.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 3}],
        support=dict(concrete=["Build 4 rods and 3 cubes.", "Count in 10s, then on: 40, 41, 42, 43."], visual=["Draw 4 sticks and 3 dots.", "Write 4 under T and 3 under O."],
                     say="“4 tens and 3 ones is 43.”", tools=[{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}])),
    _gd(intro="In this box we take 4 from 9.", steps=["Show 9.", "Take away 4.", "Count what is left: 5."], point="Take away 4 from 9: 5 are left.",
        ell="Frame: “9 − 4 = ___.”", tier2="Use 9 cubes.", watch="Writing 13 (added). Response: “Take away means fewer.”",
        tools=[{"k": "counters", "n": 9}],
        support=dict(concrete=["Make a tower of 9 cubes.", "Snap off 4.", "Count the rest: 5."], visual=["Draw 9 dots. Cross out 4.", "Or jump back 4 on a number line."],
                     say="“9 take away 4 is 5.”", tools=[{"k": "counters", "n": 9}, NL_T(0, 10, 1, jumps=[[9, 5, "−4"]])])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 5}, {"k": "fingers", "n": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 10, "+5"]]}],
        [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "counters", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "jumps": [[9, 5, "−4"]]}, {"k": "tenframe", "count": 9}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, "?"]}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole", "hide": "part"}],
        [{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [10, 3], "answer": 13}],
        [{"k": "tenframe", "count": 2, "count2": 3}, {"k": "partwhole", "whole": 5, "parts": [2, "?"]}, {"k": "partmat", "whole": 5, "parts": [2, 3], "start": "whole", "hide": "part"}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}, {"k": "tenframe", "count": 9, "count2": 4}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        [{"k": "tenframe", "count": 9, "count2": 7}, {"k": "partwhole", "whole": 7, "parts": [1, 6]}, {"k": "partmat", "whole": 16, "parts": [9, 7], "start": "parts"}],
        [{"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "marks": [14, 15]}, {"k": "partwhole", "whole": 14, "parts": [8, 6]}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 9, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[9, 10, "+1"], [10, 12, "+2"]]}, {"k": "partwhole", "whole": 3, "parts": [1, 2]}],
        [{"k": "tenframe", "count": 6, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[6, 10, "+4"], [10, 11, "+1"]]}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}],
        [{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": 7, "parts": [2, 5]}],
        [{"k": "tenframe", "count": 7, "count2": 5}, {"k": "partwhole", "whole": 8, "parts": [1, 7]}, {"k": "partmat", "whole": 12, "parts": [7, 5], "start": "parts"}],
        [{"k": "column", "op": "+", "a": 9, "b": 5, "mode": "steps"}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 9, "b": 5, "op": "+", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 9, "count2": 4}, {"k": "partwhole", "whole": 13, "parts": [9, 4]}, {"k": "partmat", "whole": 13, "parts": [9, 4], "start": "parts"}],
        [{"k": "tenframe", "count": 9, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[9, 10, "+1"], [10, 14, "+4"], [14, 16, "+2"]]}, {"k": "partwhole", "whole": 14, "parts": [9, 5]}],
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}],
        [{"k": "tenframe", "count": 9, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[9, 10, "+1"], [10, 16, "+6"]]}, {"k": "partwhole", "whole": 7, "parts": [1, 6]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}),
        ({"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "counters", "n": 9}, {"k": "dotcards", "n": 9, "layout": "scatter"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 6, "count2": 4}),
        ({"k": "tenframe", "count": 10, "count2": 3}, {"k": "bundles", "tens": 1, "ones": 3}),
        ({"k": "cube", "towers": [2, 3]}, {"k": "partwhole", "whole": 5, "parts": [2, "?"]}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 8, "count2": 5}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}),
        ({"k": "tenframe", "count": 9, "count2": 4}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 7, "count2": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}),
        ({"k": "tenframe", "count": 9, "count2": 7}, {"k": "partwhole", "whole": 7, "parts": [1, 6]}),
        ({"k": "tenframe", "count": 8, "count2": 6}, {"k": "tenframe", "count": 9, "count2": 3}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 9, "count2": 3}, {"k": "partwhole", "whole": 3, "parts": [1, 2]}),
        ({"k": "tenframe", "count": 6, "count2": 5}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}),
        ({"k": "tenframe", "count": 8, "count2": 7}, {"k": "partwhole", "whole": 7, "parts": [2, 5]}),
        ({"k": "tenframe", "count": 7, "count2": 5}, {"k": "partwhole", "whole": 8, "parts": [1, 7]}),
        ({"k": "column", "op": "+", "a": 9, "b": 5, "mode": "steps"}, {"k": "bundles", "tens": 1, "ones": 4}),
        ({"k": "tenframe", "count": 9, "count2": 4}, {"k": "tenframe", "count": 8, "count2": 5}),
        ({"k": "tenframe", "count": 9, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "jumps": [[9, 10, "+1"], [10, 14, "+4"], [14, 16, "+2"]]}),
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "tenframe", "count": 10, "count2": 5}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 8, "count2": 5}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}),
        ({"k": "tenframe", "count": 9, "count2": 7}, {"k": "partwhole", "whole": 7, "parts": [1, 6]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 + 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 4 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 3 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 2, 'count2': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '8 + ___ = 10.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '10 + ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '10 + 3 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 2, 3 and 13 (or holds up the cards): 2; 3; 13', tool={'k': 'tenframe', 'count': 8, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '4 = 1 + ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '9 + 4 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 3 and 13 (or holds up the cards): 3; 13', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'jumps': [[9, 10, '+1'], [10, 13, '+3']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '7 + ___ = 10.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '10 + ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '10 + 3 = ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 3, 3 and 13 (or holds up the cards): 3; 3; 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '9 + 7 is the same as 10 + ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '8 + 6 is the same as 10 + ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 6 and 4 (or holds up the cards): 6; 4', tool={'k': 'tenframe', 'count': 9, 'count2': 7}),
        dict(mode='hold_up', card='word', prompt='Show true or false for each one, one at a time.', steps=[{'prompt': '8 + 6 = 10 + 5: true or false?', 'choices': ['true', 'false'], 'answer': 'false', 'card': 'word'}, {'prompt': '9 + 3 = 10 + 2: true or false?', 'choices': ['true', 'false'], 'answer': 'true', 'card': 'word'}], choices=['true', 'false'], answer='false', correct_when='Shows false: False: 8 + 6 = 10 + 4. True.', tool={'k': 'tenframe', 'count': 8, 'count2': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '9 + ___ = 10.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '10 + ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '10 + 2 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 1, 2 and 12 (or holds up the cards): 1; 2; 12', tool={'k': 'tenframe', 'count': 9, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 + ___ = 10.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '10 + ___ = ...', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '10 + 1 = ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 4, 1 and 11 (or holds up the cards): 4; 1; 11', tool={'k': 'tenframe', 'count': 6, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '7 + 5 is the same as 10 + ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '9 + 8 is the same as 10 + ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 2 and 7 (or holds up the cards): 2; 7', tool={'k': 'tenframe', 'count': 7, 'count2': 5}),
        dict(mode='build', prompt='Make 10 to help, using straw bundles.', correct_when='Builds it: 14', tool={'k': 'bundles', 'tens': 0, 'ones': 9}),
        dict(mode='tap', card='word', prompt='Point to all that make 13.', choices=['9 + 4', '8 + 5', '7 + 5', '6 + 7'], answers=['9 + 4', '8 + 5', '6 + 7'], correct_when='Points to a), b) and d). 7 + 5 = 12.', tool={'k': 'tenframe', 'count': 9, 'count2': 4}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='9 + 5 = ___, ___ + 2 = ___', correct_when='Says 14, 14, 2, 16 and 16 (or holds up the cards): 14; 14 + 2 = 16. 16 cars.', tool={'k': 'tenframe', 'count': 9, 'count2': 5}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='9 + 6 = ___, 10 + 5 = ___', correct_when='Says 15; 15. 10 + 5 is easier: 10 and 5 is 15. They are the same. (or holds up the cards): 15; 15. 10 + 5 is ...', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
    ],
    "exit": [
        dict(mode='build', prompt='Make 10 to add 8 + 5, using counters on the ten frame.', correct_when='Builds it: 2; 3; 13', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 9, 'count2': 7}),
    ],
})
