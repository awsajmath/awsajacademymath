"""Grade 2 · Break apart numbers to 100 (G2 W03, support block).
Sources: WRM Y3 Autumn Block 1 (Place value) Step 2 and its Guide D teaching guide (Curriculum Hub).
A 2-digit number is made of a value of tens and a value of ones (53 = 50 + 3, not 5 + 3), and it can be broken apart in
more than one way by breaking a ten into 10 ones (53 = 40 + 13 = 20 + 33). Models: base 10 beside a big part-whole
model, then numbers only. Write it both ways: 50 + 3 = 53 and 53 = 50 + 3. No numbers over 100, no column methods.
Test formats practised: 4-option multiple choice, "circle all", True / False, "Explain". Year build yb75."""
import svg
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pwb, nc, W, trk,
                        B10_T, PW_T, PV_T)
from lessons import coins_svg, yes_no

B = lambda t, o, s=17: nc(svg.base10(t, o, s=s))
BPW = lambda t, o, whole, parts, s=15, r=50: W(svg.side_by_side(B(t, o, s), pwb(whole, parts, r=r), gap=36))

WARM4 = [
    calc("60 + 10 =", "70", "Add tens", "fluency"),
    calc("15 − 7 =", "8", "Subtract facts", "last month"),
    Wm(wq("Find the total.", coins_svg([10, 10, 5], grade="Grade 2"), "{B} dh"), "25 dh", "Find the total: 10, 10 and 5 dh.", "Money", "last term"),
    Wm(wq("Count in 10s.", trk([30, 40, 50, None], cell=80, h=64, fs=32)), "60", "30, 40, 50, ___", "Counting", "last week"),
]

L = dict(
    id="G2_Partition_numbers_to_100", warm_h=30, check_h=46,
    tools=["partwhole", "bundles", "pvchart", "numbertrack"],
    grade="Grade 2",
    title="Break apart numbers to 100",
    ican="I can break apart a number to 100 in more than one way.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 3 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=wq("Write how many tens.", B(4, 7, 15), "{B} tens"), a="4 tens", slide="47: how many tens?"),
        dict(q=wq("Find the missing part.", pwb(20, [None, 5], r=40)), a="15", slide="The whole is 20. One part is 5. What is the other part?"),
        dict(q=wq("Write what 6 tens are worth.", B(6, 0, 15), "{B}"), a="60", slide="What are 6 tens worth?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("whole", "all of it: 53"), ("part", "a piece of the whole: 50 or 3")],
        svg=BPW(5, 3, 53, [50, 3]),
        rule="53 has 5 tens and 3 ones. 53 = 50 + 3. The 5 is worth 50.",
        stem="The whole is ___. One part is ___. The other part is ___.",
    ),
    ido=[
        dict(prompt="Break apart 32 into tens and ones.", svg=BPW(3, 2, 32, [None, None]), work=fr("32 = {B} + {B}"), a="30 and 2; 32 = 30 + 2",
             notes="3 rods are 3 tens: worth 30. 2 cubes are 2 ones. Write 30 and 2. Say it both ways: “30 + 2 = 32” and “32 = 30 + 2.”"),
        dict(prompt="Break 1 ten into 10 ones. Break apart 53 a new way.", svg=BPW(4, 13, 53, [40, None]), work=fr("53 = 40 + {B}"), a="13",
             notes="Start with 5 tens 3 ones. Break 1 ten into 10 ones: now 4 tens and 13 ones. 53 = 40 + 13. Same whole, new parts."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=BPW(6, 5, 65, [None, None]), a="60 and 5"),
        dict(prompt="Write it 2 ways.", work=frs("{B} + 8 = 78", "78 = 70 + {B}"), a="70; 8"),
        dict(prompt="Break apart 34 a different way.", svg=BPW(2, 14, 34, [20, None]), work=fr("34 = 20 + {B}"), a="14"),
        dict(prompt="Talal says: “43 = 4 + 3.” Is Talal right? Circle Yes or No.", svg=B(4, 3, 15), work=yes_no(), a="No. 43 = 40 + 3. The 4 is worth 40."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=BPW(4, 6, 46, [None, None]), a="40 and 6"),
        dict(stars=1, prompt="Find the missing part.", svg=pwb(91, [90, None], r=56), work=fr("91 = 90 + {B}"), a="1"),
        dict(stars=1, prompt="Find the whole.", svg=pwb(None, [70, 4], r=56), work=fr("70 + 4 = {B}"), a="74"),
        dict(stars=2, prompt="Circle the one that is the same as 58.", work=mc(["5 + 8", "50 + 8", "80 + 5", "58 + 10"]), a="b) 50 + 8"),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("62 = 50 + {B}", "62 = {B} + 32"), a="12; 30"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("45 = 30 + 15", "45 = 20 + 15", "45 = 35 + 10"), a="True; False (35); True"),
        dict(stars=3, prompt="Find 3 ways to break apart 45.", work=frs("45 = 40 + {B}", "45 = 30 + {B}", "45 = 20 + {B}"), a="5; 15; 25", multistep=True),
        dict(stars=3, prompt="26 = 10 + 16. Look at the base 10. Complete.", svg=B(1, 16, 15), work=fr("1 ten and {B} ones make {B}."),
             a="1 ten and 16 ones make 26: 16 ones is 1 ten and 6 ones, so 10 + 16 = 2 tens 6 ones = 26.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 67.", work=frs("67 has {B} tens and {B} ones.", "67 = {B} + {B}"), a="6 tens 7 ones; 60 + 7"),
        dict(wide=True, prompt="Break apart 67 a different way.", work=fr("67 = 50 + {B}"), a="17"),
    ],
)
L["student_intro"] = "In this lesson we will break apart numbers to 100 into tens and ones. We find more than 1 way."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 2 · Break apart numbers to 100"
L["guide_url"] = "https://drive.google.com/file/d/1hbi0u4QvELpiMTMpBcoWdwG_VyT3JZta/view"
L["guide"] = guide(
    one="A 2-digit number is a value of tens and a value of ones and can be broken apart in more than one way: “There are ___ tens and ___ ones. The whole is ___, one part is ___, the other part is ___.”",
    dnm="digits carry value: 53 = 50 + 3, not 5 + 3. Break a ten into 10 ones for a new way to break apart: 53 = 40 + 13.",
    model="Base 10 beside a big part-whole model; then the part-whole model and numbers only.",
    avoid="Column or expanded written methods; numbers over 100.",
    strands=["add tens (fluency)", "subtract facts (last month)", "money (last term)", "count in 10s (last week)"],
    checks=["47 is 4 tens 7 ones.", "20 = 15 + 5.", "6 tens = 60."],
    gate="if a child says “32 is 3 and 2”, stop: build 34 in base 10 and name 3 tens = 30 and 4 ones = 4 before any part-whole work.",
    vocab=[("partition", "split into parts"), ("whole", "all of it"), ("part", "a piece of the whole")],
    words=["“How many tens? How many ones?”", "“What is this digit worth?”", "“Show me 53 = 50 + 3 with base 10.”", "“Can you break it apart a different way?”"],
    routine="Build it, say the value, write the addition, break a ten, say the new parts.",
    route=["Add tens: 60 + 10.", "Read a number as tens and ones.", "Standard way to break apart in a part-whole model: 50 and 3.",
           "Write it both ways: 50 + 3 = 53, 53 = 50 + 3.", "Break a ten for a new way to break apart: 53 = 40 + 13.", "Find all ways (45 = 40 + 5 = 30 + 15 ...)."],
    ido_watch=["<b>Writes 3 and 2 for 32:</b> “3 and 2 make 5. What are 3 rods worth?”", "<b>Thinks 53 lost value:</b> “Count the cubes again: 13 ones.”"],
    talk="Partner A builds a number. Partner B breaks 1 ten into 10 ones and says the new parts. Swap.",
    wedo_watch=["<b>Writes 34 = 20 + 4:</b> “Count the ones: 14.”", "<b>Says Yes to Talal:</b> “4 + 3 is 7, not 43.”"],
    stuck="Give base 10 and a part-whole mat. Forced choice: “Is this part 40 or 4?”",
    indep="Check every student's first ★ problem within 2 minutes. Base 10 and part-whole mats on the tables.",
    skip="Protect: standard way to break apart with base 10 (★). Leave the 26 = 10 + 16 item until breaking a ten is secure.",
    exits=["6 tens 7 ones; 60 + 7. Shows: digit values.", "17. Shows: a non-standard way to break apart."],
    show="Show 43 = 4 + 3. “What mistake is here? How do you know?”",
    stems="“There are ___ tens and ___ ones.” “The whole is ___, one part is ___.” “I broke 1 ten into 10 ones, so ___ = ___ + ___.”",
    support="Base 10, a part-whole mat, a T | O place value chart.",
)
finish_warm(L, WARM4, "Tens rods for box 1; 2 ten frames for box 2; coins for box 3; a 100 square for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, whole and part.",
                      point="The 5 in 53 stands for 5 rods, 5 tens, so it is worth 50. The parts are 50 and 3 because the rods and cubes together make 53.",
                      ell="Point to the rods: “tens, 50”. Point to the cubes: “ones, 3”. Students echo the stem.",
                      student="“The whole is 53. One part is 50. The other part is 3.” Choral, partner, alone.",
                      tier2="Build 53 on a part-whole mat: rods in one part, cubes in the other.",
                      watch="Students who write 5 and 3. Response: “5 and 3 make 8. What are 5 tens worth?”")

attach(L, {
    "prereq": [
        N("In this problem we read tens.", "4 rods: 4 tens (and 7 ones).", ["Count the rods.", "Count the cubes."], "Frame: “4 tens and 7 ones.”",
          "Real base 10.", "Writing 7 tens. Response: “Rods are tens.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[B10_T(47)]),
        N("In this problem we find a missing part.", "20 − 5 = 15.", ["The whole is 20.", "20 − 5 = 15."], "Frame: “The other part is 15.”",
          "Counters on a part-whole mat.", "Writing 25. Response: “A part is smaller than the whole.”", tools=[PW_T(20, ["?", 5])]),
        N("In this problem we find the value of tens.", "6 tens: 10, 20 ... 60.", ["Count 6 rods in 10s."], "Frame: “6 tens is worth 60.”",
          "Count rods in 10s.", "Writing 6. Response: “Count in tens.”", tools=[B10_T(60)]),
    ],
    "ido": [
        N("In this problem we break apart 32.", "3 rods are worth 30, 2 cubes are worth 2. 32 = 30 + 2.", ["Count the rods: 30.", "Count the cubes: 2.", "Write the parts."],
          "Frame: “The whole is 32. One part is 30. The other part is 2.”", "Move rods and cubes into the parts on a mat.",
          "Writing 3 and 2. Response: “Does 3 + 2 make 32?”", say="“What is this digit worth?”", tools=[PW_T(32, [30, 2])]),
        N("In this problem we break a ten.", "1 ten becomes 10 ones: 4 tens and 13 ones. The whole is still 53.", ["Break 1 rod into 10 cubes.", "Count: 40 and 13.", "53 = 40 + 13."],
          "Frame: “I broke 1 ten into 10 ones.”", "Swap a real rod for 10 cubes.", "Writing 3 (old ones). Response: “Count the ones now.”",
          student="“53 = 40 + 13.”", tools=[B10_T(53)]),
    ],
    "wedo": [
        N("In this problem we complete a model.", "6 tens 5 ones: 60 and 5.", ["Count rods: 60.", "Count cubes: 5."], "Partners say the stem.",
          "Base 10.", "Writing 6 and 5. Response: “6 tens is 60.”", tools=[PW_T(65, [60, 5])]),
        N("In this problem we write it 2 ways.", "70 + 8 = 78 and 78 = 70 + 8: the = means the same.", ["Find the tens: 70.", "Find the ones: 8."],
          "Frame: “78 = 70 + 8.”", "Place value chart.", "Writing 7. Response: “What is the 7 worth?”", tools=[PV_T(78, ["T", "O"])]),
        N("In this problem we break apart 34 a new way.", "2 tens 14 ones: 34 = 20 + 14.", ["Count the rods: 20.", "Count the cubes: 14."], "Frame: “34 = 20 + 14.”",
          "Swap a rod for 10 cubes.", "Writing 4. Response: “Count every cube.”", tools=[B10_T(34)]),
        N("In this problem we check Talal.", "4 + 3 = 7, not 43. 43 = 40 + 3. Talal is not right.", ["What is 4 worth? 40.", "Circle No."], "Frame: “The 4 is worth 40.”",
          "Build 43.", "Circling Yes. Response: “Add 4 + 3. Is it 43?”", tools=[B10_T(43)]),
    ],
    "youdo": [
        N("In this problem we complete a model.", "40 and 6.", ["Rods: 40.", "Cubes: 6."], "Frame: “The whole is 46.”", "Base 10.",
          "Writing 4 and 6. Response: “4 tens is 40.”", tell="“Write the value.”", tools=[PW_T(46, [40, 6])]),
        N("In this problem we find a missing part.", "91 − 90 = 1.", ["Whole 91, part 90.", "Other part: 1."], "Frame: “91 = 90 + 1.”", "Base 10.",
          "Writing 9. Response: “90 + 9 is 99.”", tell="“What makes 91?”", tools=[PW_T(91, [90, "?"])]),
        N("In this problem we find the whole.", "70 + 4 = 74.", ["Put the parts together."], "Frame: “70 + 4 = 74.”", "Base 10.",
          "Writing 11. Response: “70 is 7 tens.”", tell="“Add the parts.”", tools=[PW_T("?", [70, 4])]),
        N("In this problem we choose.", "58 is 5 tens 8 ones: 50 + 8.", ["Find the tens value.", "Circle b)."], "Frame: “58 = 50 + 8.”", "Base 10.",
          "Circling a) 5 + 8. Response: “5 + 8 is 13.”", tell="“Digits have value.”", tools=[B10_T(58)]),
        N("In this problem we find missing numbers.", "62 = 50 + 12; 62 = 30 + 32.", ["62 − 50 = 12.", "62 − 32 = 30."], "Frame: “62 = ___ + ___.”",
          "Base 10: break a ten.", "Writing 2. Response: “50 + 2 is 52.”", tell="“Break a ten.”", tools=[B10_T(62)]),
        N("In this problem we check ways to break apart.", "30 + 15 = 45 True; 20 + 15 = 35 False; 35 + 10 = 45 True.", ["Add each.", "Circle."],
          "Frame: “This is false because ___.”", "Base 10.", "Circling True for 20 + 15. Response: “Add it.”", tell="“Add the parts.”", tools=[B10_T(45)]),
        N("In this problem we find 3 ways.", "45 = 40 + 5 = 30 + 15 = 20 + 25: 1 less ten means 10 more ones.", ["45 − 40.", "45 − 30.", "45 − 20."],
          "Frame: “45 = ___ + ___.”", "Break rods into cubes.", "Writing 5 every time. Response: “Count the ones now.”",
          tell="“Each time, 1 ten moves to the ones.”", reveals="Sees the pattern. Skip if overloaded.", tools=[B10_T(45)]),
        N("In this problem we explain.", "16 ones is 1 ten and 6 ones. With the 1 ten: 2 tens 6 ones = 26.", ["Count the ones: 16.", "Make a ten from 10 ones.", "Write why."],
          "Frame: “1 ten and 16 ones make 26.”", "Base 10.", "Saying 1 + 16 = 17. Response: “The 1 is a ten: 10.”",
          tell="“Use the base 10.”", reveals="Explains a non-standard way to break apart. Skip if overloaded.", tools=[B10_T(26)]),
    ],
    "exit": [
        N("In this problem we break apart 67.", "6 tens 7 ones; 60 + 7.", ["Tens then ones."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6 + 7. Note it.", reveals="Digit values."),
        N("In this problem we break apart 67 a different way.", "17.", ["67 − 50."], "Read the question aloud.", "Read aloud.",
          "Writing 7. Note it.", reveals="A non-standard way to break apart."),
    ],
})

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


STD = lambda n: _S([f"Build {n} with base 10: {n // 10} rods, {n % 10} cubes.", f"Move the rods to one part: {n - n % 10}.", f"Move the cubes to the other part: {n % 10}."],
                   [f"Draw a part-whole model: whole {n}.", f"Write {n - n % 10} and {n % 10} in the parts."], f"“The {n // 10} is worth {n - n % 10}.”", [PW_T(n, [n - n % 10, n % 10]), B10_T(n)])
NEW = lambda n, t, o: _S([f"Build {n}: {n // 10} rods, {n % 10} cubes.", "Swap 1 rod for 10 cubes.", f"Count: {t} and {o}."],
                         [f"Draw a part-whole model: whole {n}.", f"Write {t} and {o} in the parts.", f"Check: {t} + {o} = {n}."], "“I broke 1 ten into 10 ones. The whole is the same.”",
                         [PW_T(n, [t, o]), B10_T(n)])
_add_support(L, {
    "prereq": [
        _S(["Build 47: 4 rods, 7 cubes.", "Count the rods: 4 tens."], ["Draw 4 lines and 7 dots.", "Count the lines: 4."], "“Rods are tens.”", [B10_T(47)]),
        _S(["Put 20 counters on a part-whole mat.", "Move 5 to one part.", "Count the rest: 15."], ["Draw a bar of 20.", "Mark 5. The rest: 15."], "“Whole take away part is the other part.”", [PW_T(20, ["?", 5])]),
        _S(["Lay out 6 rods.", "Count in 10s: 60."], ["Draw 6 lines.", "Count in 10s."], "“6 tens is 60.”", [B10_T(60)]),
    ],
    "ido": [STD(32), NEW(53, 40, 13)],
    "wedo": [STD(65),
             _S(["Build 78: 7 rods, 8 cubes.", "7 rods are 70."], ["Draw a part-whole model: 78, 70, 8.", "Read it 2 ways."], "“70 + 8 = 78 and 78 = 70 + 8.”", [PV_T(78, ["T", "O"])]),
             NEW(34, 20, 14),
             _S(["Build 43: 4 rods, 3 cubes.", "Build 4 + 3: 7 cubes.", "Are they the same? No."], ["Draw a part-whole model: 43, 40, 3.", "Write 4 + 3 = 7, not 43."], "“The 4 is worth 40.”", [B10_T(43)])],
    "youdo": [STD(46),
              _S(["Build 91: 9 rods, 1 cube.", "Take the 9 rods: 90. 1 cube is left."], ["Draw a part-whole model: 91 and 90.", "91 − 90 = 1."], "“What makes 91 with 90?”", [PW_T(91, [90, "?"])]),
              _S(["Put 7 rods and 4 cubes together.", "Count: 70, 71 ... 74."], ["Draw a part-whole model: 70 and 4.", "70 + 4 = 74."], "“Add the parts.”", [PW_T("?", [70, 4])]),
              _S(["Build 58: 5 rods, 8 cubes.", "Build each card and compare."], ["Draw 58 in a part-whole model.", "Match the card 50 + 8."], "“58 is 5 tens and 8 ones.”", [B10_T(58)]),
              _S(["Build 62: 6 rods, 2 cubes.", "Swap 1 rod: 50 and 12.", "Swap 3 rods: 30 and 32."], ["Draw part-whole models for 62.", "Check each: 50 + 12, 30 + 32."], "“Break a ten. The whole stays 62.”",
                 [PW_T(62, [50, 12]), PW_T(62, [30, 32])]),
              _S(["Build each way to break apart with base 10.", "Count: is it 45?"], ["Add each pair on a number line.", "30 + 15 = 45. 20 + 15 = 35. 35 + 10 = 45."], "“Add the parts to check.”", [B10_T(45)]),
              _S(["Build 45: 4 rods, 5 cubes.", "Swap 1 rod: 30 and 15.", "Swap another: 20 and 25."], ["Draw 3 part-whole models of 45.", "Each time 10 moves to the ones."], "“1 less ten means 10 more ones.”",
                 [PW_T(45, [40, 5]), PW_T(45, [30, 15]), PW_T(45, [20, 25])]),
              _S(["Lay 1 rod and 16 cubes.", "Swap 10 cubes for 1 rod.", "Count: 2 rods, 6 cubes: 26."], ["Draw 1 ten and 16 ones.", "Ring 10 ones: a ten.", "2 tens 6 ones: 26."],
                 "“16 ones is 1 ten and 6 ones.”", [PW_T(26, [10, 16])])],
    "exit": [STD(67), NEW(67, 50, 17)],
})

L["warm4_guides"] = [
    _G26(intro="In this box we add 10 to 60.", steps=["60 is 6 tens.", "Add 1 ten.", "7 tens: 70."], point="Adding 10 adds 1 ten: the tens digit goes up by 1.",
         ell="Frame: “60 and 10 is 70.”", tier2="6 rods and 1 more.", watch="Writing 61. Response: “10 is a ten, not a one.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
         support=dict(concrete=["Lay out 6 rods.", "Add 1 rod.", "Count in 10s: 70."], visual=["Draw a number line in 10s.", "Jump 10 from 60."], say="“1 more ten.”",
                      tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 70, "+10"]]}])),
    _G26(intro="In this box we subtract 7 from 15.", steps=["Take 5 to get to 10.", "Take 2 more: 8.", "Write 8."], point="Break 7 into 5 and 2 so we stop at 10 first.",
         ell="Frame: “15 take away 7 is 8.”", tier2="2 ten frames: 15 counters.", watch="Writing 22 (added). Response: “Minus: take away.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}],
         support=dict(concrete=["Put 15 counters in 2 ten frames.", "Take 5 off the second frame, then 2 off the first.", "Count: 8."], visual=["Draw a number line.", "Jump back 5 to 10, then 2 to 8."],
                      say="“Back to 10 first.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}])),
    _G26(intro="In this box we find the total of coins.", steps=["10 and 10 make 20.", "Add 5: 25.", "Write 25 dh."], point="Count on from the biggest coins: 10, 20, then 25.",
         ell="Frame: “The total is 25 dh.”", tier2="Paper coins to touch.", watch="Writing 3 (counts coins). Response: “Read each coin.”", tools=[{"k": "coins", "coins": [10, 10, 5]}],
         support=dict(concrete=["Lay out 10 dh, 10 dh, 5 dh.", "Touch and count on: 10, 20, 25."], visual=["Draw a bar: 10, 10, 5.", "Count on: 25."], say="“Count on from the biggest coin.”",
                      tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10, 5], "unit": "dh", "answer": 25}])),
    _G26(intro="In this box we count in 10s.", steps=["Say 30, 40, 50.", "Add 10: 60."], point="Each step adds 1 ten.",
         ell="Frame: “After 50 comes 60.”", tier2="A hundred square: move down 1 row.", watch="Writing 51. Response: “Add 10, not 1.”", tools=[{"k": "hundred", "shade": [30, 40, 50, 60]}],
         support=dict(concrete=["Lay out 3 rods, then 1 more at a time.", "Say 30, 40, 50, 60."], visual=["Draw a number line in 10s.", "Jump from 50 to 60."], say="“1 more ten each time.”",
                      tools=[{"k": "numbertrack", "from": 30, "to": 70, "hide": [60]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The part-whole model first, then tens bundles, then arrow cards.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 70, "+10"]]}, {"k": "base10", "a": 60, "b": 10, "op": "+"}],
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 15, "parts": [7, "?"], "answer": 8}],
        [{"k": "coins", "coins": [10, 10, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10, 5], "unit": "dh", "answer": 25}, {"k": "numberline", "from": 10, "to": 25, "step": 5, "labels": [10, 20, 25], "jumps": [[10, 20, "+10"], [20, 25, "+5"]]}],
        [{"k": "hundred", "shade": [30, 40, 50, 60]}, {"k": "numbertrack", "from": 30, "to": 70, "hide": [60]}, {"k": "numberline", "from": 30, "to": 60, "step": 10, "labels": [30, 40, 50, 60], "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "arrowcards", "n": 47, "split": True}, {"k": "base10", "a": 47, "op": "show"}],
        [{"k": "partwhole", "whole": 20, "parts": ["?", 5]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": ["?", 5]}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "arrowcards", "n": 60, "split": True}, {"k": "base10", "a": 60, "op": "show"}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 32, "parts": [30, 2]}, {"k": "bundles", "tens": 3, "ones": 2}, {"k": "arrowcards", "n": 32, "split": True}],
        [{"k": "partwhole", "whole": 53, "parts": [40, 13]}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "arrowcards", "n": 53, "split": True}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 65, "parts": [60, 5]}, {"k": "bundles", "tens": 6, "ones": 5}, {"k": "arrowcards", "n": 65, "split": True}],
        [{"k": "bundles", "tens": 7, "ones": 8}, {"k": "arrowcards", "n": 78, "split": True}, {"k": "base10", "a": 78, "op": "show"}],
        [{"k": "partwhole", "whole": 34, "parts": [20, 14]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "arrowcards", "n": 34, "split": True}],
        [{"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "arrowcards", "n": 43, "split": True}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 46, "parts": [40, 6]}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "arrowcards", "n": 46, "split": True}],
        [{"k": "partwhole", "whole": 91, "parts": [90, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 91, "parts": [90, "?"]}],
        [{"k": "partwhole", "whole": "?", "parts": [70, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [70, 4]}],
        [{"k": "bundles", "tens": 5, "ones": 8}, {"k": "arrowcards", "n": 58, "split": True}, {"k": "base10", "a": 58, "op": "show"}],
        [{"k": "partwhole", "whole": 62, "parts": [50, 12]}, {"k": "bundles", "tens": 6, "ones": 2}, {"k": "arrowcards", "n": 62, "split": True}],
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "arrowcards", "n": 45, "split": True}, {"k": "base10", "a": 45, "op": "show"}],
        [{"k": "partwhole", "whole": 45, "parts": [40, 5]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "arrowcards", "n": 45, "split": True}],
        [{"k": "partwhole", "whole": 26, "parts": [10, 16]}, {"k": "bundles", "tens": 2, "ones": 6}, {"k": "arrowcards", "n": 26, "split": True}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 67, "parts": [60, 7]}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "arrowcards", "n": 67, "split": True}],
        [{"k": "partwhole", "whole": 67, "parts": [50, 17]}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "arrowcards", "n": 67, "split": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 60, "b": 10, "op": "+"}, {"k": "bundles", "tens": 6, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 70, "+10"]]}),
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}),
        ({"k": "coins", "coins": [10, 10, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10, 5], "unit": "dh", "answer": 25}),
        ({"k": "numbertrack", "from": 30, "to": 70, "hide": [60]}, {"k": "numberline", "from": 30, "to": 60, "step": 10, "labels": [30, 40, 50, 60], "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 47, "op": "show"}, {"k": "pvchart", "digits": 47}], {"k": "bundles", "tens": 4, "ones": 7}),
        ([{"k": "partmat", "whole": 20, "parts": [5, 15], "hide": "part"}, {"k": "partwhole", "whole": 20, "parts": ["?", 5]}], {"k": "partwhole", "whole": 20, "parts": ["?", 5]}),
        ([{"k": "base10", "a": 60, "op": "show"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 6, "ones": 0}),
    ],
    "ido": [
        ([{"k": "base10", "a": 32, "op": "show"}, {"k": "bundles", "tens": 3, "ones": 2}], {"k": "partwhole", "whole": 32, "parts": [30, 2]}),
        ([{"k": "base10", "a": 53, "op": "show"}, {"k": "bundles", "tens": 5, "ones": 3}], {"k": "partwhole", "whole": 53, "parts": [40, 13]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 65, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 5}], {"k": "partwhole", "whole": 65, "parts": [60, 5]}),
        ([{"k": "base10", "a": 78, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 8}], {"k": "pvchart", "digits": 78, "cols": ["T", "O"]}),
        ([{"k": "base10", "a": 34, "op": "show"}, {"k": "bundles", "tens": 3, "ones": 4}], {"k": "partwhole", "whole": 34, "parts": [20, 14]}),
        ([{"k": "base10", "a": 43, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 3}], {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 46, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "partwhole", "whole": 46, "parts": [40, 6]}),
        ({"k": "partwhole", "whole": 91, "parts": [90, "?"]}, {"k": "partwhole", "whole": 91, "parts": [90, "?"]}),
        ({"k": "partwhole", "whole": "?", "parts": [70, 4]}, {"k": "partwhole", "whole": "?", "parts": [70, 4]}),
        ([{"k": "base10", "a": 58, "op": "show"}, {"k": "pvchart", "digits": 58}], {"k": "bundles", "tens": 5, "ones": 8}),
        ([{"k": "base10", "a": 62, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 2}], {"k": "partwhole", "whole": 62, "parts": [50, 12]}),
        ([{"k": "base10", "a": 45, "op": "show"}, {"k": "pvchart", "digits": 45}], {"k": "bundles", "tens": 4, "ones": 5}),
        ([{"k": "base10", "a": 45, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "partwhole", "whole": 45, "parts": [40, 5]}),
        ([{"k": "base10", "a": 26, "op": "show"}, {"k": "pvchart", "digits": 26}], {"k": "bundles", "tens": 2, "ones": 6}),
    ],
    "exit": [
        ([{"k": "base10", "a": 67, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 7}], {"k": "partwhole", "whole": 67, "parts": [60, 7]}),
        ([{"k": "base10", "a": 67, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 7}], {"k": "partwhole", "whole": 67, "parts": [50, 17]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 10 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 7 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['15 dh', '25 dh', '35 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'shade': [30, 40, 50, 60]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 tens (fingers or the 4 card): 4 tens', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'partwhole', 'whole': 20, 'parts': ['?', 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "ido": [
        dict(mode='build', prompt='Use the part-whole model to break apart 32 into tens and ones.', correct_when='Builds it: 30 and 2; 32 = 30 + 2', tool={'k': 'partwhole', 'whole': 32, 'parts': [30, 2]}),
        dict(mode='build', prompt='Use the part-whole model to break apart 53 a new way.', correct_when='Builds it: 13', tool={'k': 'partwhole', 'whole': 53, 'parts': [40, 13]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 60 and 5', tool={'k': 'partwhole', 'whole': 65, 'parts': [60, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': '70 and ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 70; 8', tool={'k': 'bundles', 'tens': 7, 'ones': 8}),
        dict(mode='build', prompt='Use the part-whole model to break apart 34 a different way.', correct_when='Builds it: 14', tool={'k': 'partwhole', 'whole': 34, 'parts': [20, 14]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Talal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 43 = 40 + 3. The 4 is worth 40.', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 3], 'answer': 7}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 40 and 6', tool={'k': 'partwhole', 'whole': 46, 'parts': [40, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'partwhole', 'whole': 91, 'parts': [90, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 + 4 with your number cards.', choices=[73, 74, 75], answer=74, correct_when='Shows 74 (the number cards): 74', tool={'k': 'partwhole', 'whole': '?', 'parts': [70, 4]}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['5 + 8', '50 + 8', '80 + 5', '58 + 10'], answer='50 + 8', correct_when='Points to or taps 50 + 8: b) 50 + 8', tool={'k': 'bundles', 'tens': 5, 'ones': 8}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '12 and ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 12; 30', tool={'k': 'partwhole', 'whole': 62, 'parts': [50, 12]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True; False (35); True', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 and ___ and ....', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '5 and 15 and ___.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 5; 15; 25', tool={'k': 'partwhole', 'whole': 45, 'parts': [40, 5]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 1 ten and 16 ones make 26: 16 ones is 1 ten and 6 ones, so 10 + 16 = 2 tens 6 ones = 26.', tool={'k': 'partwhole', 'whole': 26, 'parts': [10, 16]}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answer, then show each number with your cards.', frame='___ tens ___ ones.', correct_when='Says 6 tens 7 ones (or holds up the number cards): 6 tens 7 ones; 60 + 7', tool={'k': 'partwhole', 'whole': 67, 'parts': [60, 7]}),
        dict(mode='build', prompt='Use the part-whole model to break apart 67 a different way.', correct_when='Builds it: 17', tool={'k': 'partwhole', 'whole': 67, 'parts': [50, 17]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _pw(n, at, wedo=False):
    t, o = divmod(n, 10)
    if wedo:   # partly worked: the tens part is done
        prob = dict(prompt=f"Break apart {n} into tens and ones.", svg=BPW(t, o, n, [t * 10, None]), work=fr(f"{n} = {t * 10} + {{B}}"), a=f"{o} ({n} = {t * 10} + {o})",
                    notes=f"Partly worked: the tens part ({t * 10}) is done. Students finish the ones part.")
        intro, say = "In this problem we finish the last step.", f"“The tens part is done: {t} tens is {t * 10}. How many ones? Write the ones part.”"
    else:
        prob = dict(stars=1, prompt="Complete the part-whole model.", svg=BPW(t, o, n, [None, None]), a=f"{t * 10} and {o}")
        intro, say = f"In this problem we break apart {n}.", f"“How many tens? What are they worth? How many ones?”"
    note = dict(intro=intro, point=f"{t} rods are {t} tens, worth {t * 10}. {o} cubes are {o} ones. {n} = {t * 10} + {o}.",
                steps=[f"Count the rods: {t} tens is {t * 10}.", f"Count the cubes: {o} ones.", f"Write {o}" + ("." if wedo else f" and {t * 10}.")],
                say=say, ell=f"Frame: “The whole is {n}. One part is {t * 10}. The other part is {o}.”", tier2=f"Build {n} with real base 10 on a part-whole mat.",
                watch=f"Writing {t} for the tens part. Response: “What are {t} rods worth?”",
                stuck="Reteach the prerequisite: the value of the tens digit. Count rods in 10s and say what they are worth.", tools=[B10_T(n)])
    sup = dict(concrete=[f"Build {n} with base 10: {t} rods, {o} cubes.", f"Move the rods to one part: {t * 10}.", f"Move the cubes to the other part: {o}."],
               visual=[f"Draw a part-whole model: whole {n}.", f"Write {t * 10} and {o} in the parts."], say=f"“The {t} is worth {t * 10}.”",
               tools=[PW_T(n, [t * 10, o]), B10_T(n)])
    if wedo:
        np = dict(mode='hold_up', card='fingers', prompt='Show the ones part on your fingers or a card.', choices=[o - 1, o, o + 1], answer=o, correct_when=f'Shows {o}: {n} = {t * 10} + {o}', tool={'k': 'partwhole', 'whole': n, 'parts': [t * 10, o]})
    else:
        np = dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [t * 10 - 1, t * 10, t * 10 + 1], 'answer': t * 10, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [o - 1, o, o + 1], 'answer': o, 'card': 'fingers'}], correct_when=f'Says them (or points while the adult says them): {t * 10} and {o}', tool={'k': 'partwhole', 'whole': n, 'parts': [t * 10, o]})
    add_problem(L, "wedo" if wedo else "youdo", prob, note, sup,
                best=[{"k": "partwhole", "whole": n, "parts": [t * 10, o]}, {"k": "bundles", "tens": t, "ones": o}, {"k": "arrowcards", "n": n, "split": True}],
                tools=([{"k": "base10", "a": n, "op": "show"}, {"k": "bundles", "tens": t, "ones": o}], {"k": "partwhole", "whole": n, "parts": [t * 10, o]}),
                nopencil=np, at=at)


_pw(57, 0, wedo=True)          # decision 7: a partly worked We Do 1 (the I Do 1 type)
_pw(72, 1); _pw(39, 2)         # decision 7: 3 ★ part-whole problems in a row before switching
_TO = "Reteach the prerequisite: the value of the tens digit. Count rods in 10s and say what they are worth."
_BR = "Reteach the prerequisite: 10 ones make 1 ten. Swap a real rod for 10 cubes and count the ones."
fill_teacher(L, {
    "prereq": [("“How many rods? Each rod is a ten.”", None), ("“The whole is 20. One part is 5. What is the other part?”", "Reteach the prerequisite: bonds to 20. Take 5 counters away from 20 and count the rest."),
               ("“Count the rods in 10s. What are 6 tens worth?”", "Reteach the prerequisite: count in 10s to 100 on a hundred square.")],
    "ido": [(None, _TO), (None, _BR)],
    "wedo": [(None, None), ("“How many tens? What are they worth? How many ones?”", _TO), ("“Say it both ways: 70 + 8 = 78 and 78 = 70 + 8.”", _TO),
             ("“Break 1 ten. How many tens now? How many ones now?”", _BR), ("“What is the 4 worth? Is Talal right?”", _TO)],
    "youdo": [(None, _TO), (None, None), (None, None), (None, "Reteach the prerequisite: whole take away a part. Take 90 away from 91 with base 10."),
              (None, "Reteach the prerequisite: add tens and ones. Put 7 rods and 4 cubes together and count."), (None, _TO), (None, _BR),
              (None, "Reteach the prerequisite: add the parts. Build each pair with base 10 and count."), (None, _BR), (None, _BR)],
    "exit": [("“Read it yourself. Tens first, then ones.”", _TO), ("“Read it yourself. Break 1 ten.”", _BR)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ part-whole problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
