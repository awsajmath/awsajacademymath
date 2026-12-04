"""Grade 1 · Write numbers to 100 in expanded form.
Sources: WRM Y2 Autumn Block 1 (Place value) Step 8 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). A 2-digit number written as the value of its tens plus the value of its ones: 53 = 5 tens + 3 ones
= 50 + 3 (not 5 + 3). Tens rods and ones cubes, then the part-whole model, then the number sentence; + can sit on
either side of = (84 = 4 + 80). Pictures are our own.
CCSS test items (1.NBT.B.2, 2.NBT.A.3): a base-ten picture (8 tens + 1 one): write the tens and ones; draw your own
base-ten picture; expanded form to standard form and back; "Explain why 45 = 40 + 5". Test formats: circle all that
apply, multiple choice, True / False with "Explain". Year build yb72."""
import svg
from lessons import coins_svg
from defs._yb72 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, W, INK
from defs._yb01 import tens_ones
from defs.g1_partition_numbers_to_100 import PW

BUN = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PWT = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
TO = lambda t, o, s=20: nc(tens_ones(t, o, s=s))


def drawbox(w=420, h=200, label="Draw here."):
    """an empty frame to draw tens and ones in."""
    b = (f'<rect x="4" y="4" width="{w}" height="{h}" rx="10" fill="white" stroke="#7a8794" stroke-width="2.4" stroke-dasharray="9 6"/>'
         f'<text x="16" y="32" font-family="Andika, sans-serif" font-size="20" fill="#7a8794">{label}</text>')
    return W(svg._svg(w + 8, h + 8, b))


WARM4 = [
    calc("8 + 5 =", "13", "Addition facts", "fluency"),
    calc("14 − 6 =", "8", "Subtract across 10", "last week"),
    Wm(wq("Count the tens and ones.", TO(6, 2, 12), "{B}"), "62", "6 tens and 2 ones. What number?", "Place value", "last month"),
    Wm(wq("Count the tens and ones.", svg.base10(3, 5), "{B}"), "35", "Count the tens and ones: 3 tens and 5 ones.",
       "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]

L = dict(
    id="G1_Write_numbers_to_100_in_expanded_form", warm_h=30, check_h=46,
    tools=["bundles", "partwhole", "pvchart", "hundred"],
    grade="Grade 1",
    title="Write numbers to 100 in expanded form",
    ican="I can write a number to 100 in expanded form.",
    ccss="1.NBT.B.2, 2.NBT.A.3",
    wrm="WRM Year 2 · Autumn Block 1 · Step 8",
    prereq=[
        dict(q=wq("Count the tens and ones.", TO(5, 3, 16), "{B} tens {B} ones"), a="5 tens 3 ones", slide="How many tens? How many ones?"),
        dict(q=big("50 + 3 = {B}"), a="53", slide="50 + 3 = ___"),
        dict(q=wq("Count the tens.", TO(4, 0, 16), "{B}"), a="40", slide="4 tens = ___"),
    ],
    intro=dict(
        vocab=[("expanded form", "a number written as tens + ones: 50 + 3"), ("value", "what a digit is worth: the 5 in 53 is 50"),
               ("is equal to", "the same as: ="), ],
        svg=svg.side_by_side(TO(5, 3), PW(53, [50, 3], r=46), gap=60),
        rule="53 is 5 tens and 3 ones. 53 = 50 + 3. Write what each digit is worth.",
        stem="___ is equal to ___ plus ___.",
    ),
    ido=[
        dict(prompt="How many tens? How many ones? Complete.", svg=TO(5, 3), work=frs("53 = {B} tens + {B} ones", "53 = {B} + {B}"),
             a="5 tens + 3 ones; 50 + 3", notes="Count the tens: 5 tens is 50. Count the ones: 3. 53 is equal to 50 plus 3."),
        dict(prompt="Complete.", svg=TO(7, 6), work=big("76 = {B} + {B}"), a="70 + 6",
             notes="7 tens is 70, 6 ones is 6. 76 = 70 + 6. The 7 is worth 70, so we write 70, not 7."),
    ],
    wedo=[
        dict(prompt="How many tens? How many ones? Write the number.", svg=TO(8, 1),
             work=frs("{B} tens {B} ones", "{B} + {B} = {B}"), a="8 tens 1 one; 80 + 1 = 81"),
        dict(prompt="Complete.", svg=PW(44, [None, None], r=50), work=big("44 = {B} + {B}"), a="40 + 4"),
        dict(prompt="Salma says the missing number is 48. Circle True or False. What is the number?", work=TF + big("{B} = 4 + 80"),
             a="False. 4 + 80 = 84."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=TO(3, 6), work=big("36 = {B} + {B}"), a="30 + 6"),
        dict(stars=1, prompt="Complete.", svg=PW(29, [None, None], r=50), work=big("29 = {B} + {B}"), a="20 + 9"),
        dict(stars=1, prompt="Write the number.", work=big("60 + 7 = {B}"), calc=False, a="67"),
        dict(stars=2, prompt="Write 52 in expanded form.", work=big("52 = {B} + {B}"), a="50 + 2"),
        dict(stars=2, prompt="Draw 47 with tens and ones. Then complete.", svg=drawbox(), work=big("47 = {B} + {B}"),
             a="4 tens and 7 ones; 40 + 7"),
        dict(stars=2, prompt="Circle all that are equal to 58.", work=choices(["50 + 8", "5 + 8", "8 + 50", "80 + 5"]),
             a="50 + 8 and 8 + 50"),
        dict(stars=3, prompt="Explain why 45 = 40 + 5.", work=frs("45 has {B} tens and {B} ones.", "4 tens is {B}."),
             a="4 tens and 5 ones; 4 tens is 40, so 45 = 40 + 5"),
        dict(stars=3, prompt="Which is equal to 93? Circle it.", work=mc(["9 + 3", "90 + 3", "30 + 9"]), a="b) 90 + 3"),
    ],
    exit=[
        dict(wide=True, prompt="Write 68 in expanded form.", work=big("68 = {B} + {B}"), a="60 + 8"),
        dict(wide=True, prompt="Is 7 + 60 = 76? Circle True or False.", work=TF, a="False. 7 + 60 = 67."),
    ],
)
L["student_intro"] = "In this lesson we will write numbers to 100 in expanded form. We write what each digit is worth: 53 = 50 + 3."
finish_warm(L, WARM4, "Give counters for box 1, a ten frame for box 2, tens rods and ones cubes for box 3 and tens rods and ones cubes for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 8 · Write numbers to 100 in expanded form"
L["guide_url"] = "https://drive.google.com/file/d/12ap5qPwHMWDR1NkBlxlK1d74rV-Kmq1a/view"
L["guide"] = guide(
    one="We write a 2-digit number in expanded form, the value of the tens plus the value of the ones: “53 is equal to 50 plus 3.”",
    dnm="write the VALUE of each digit (50, not 5), joined by +. Read = as “is equal to”, never “makes”.",
    model="Tens rods and ones cubes, then the part-whole model, then the number sentence beside it.",
    avoid="Writing 45 = 4 + 5 (digits, not values); reading = as “makes”; column addition and 3-digit numbers.",
    strands=["addition facts (fluency)", "subtract across 10 (last week)", "place value (last month)", "tens and ones (last term)"],
    checks=["53 is 5 tens and 3 ones.", "50 + 3 = 53.", "4 tens = 40."],
    gate="if a student cannot say “53 is 5 tens and 3 ones” or what the 5 is worth, stop. Build 53 with tens rods and ones cubes first.",
    vocab=[("expanded form", "a number written as tens + ones: 50 + 3"), ("value", "what a digit is worth: the 5 in 53 is 50"),
           ("is equal to", "the same as: =")],
    words=["“How many tens? How many ones?”", "“What is the tens digit worth?”", "“How do you write that as a number sentence?”",
           "“How does the part-whole model match the sentence?”"],
    routine="Count the tens, count the ones, write ___ tens + ___ ones, write the values, say the sentence.",
    route=["Read the number as tens and ones.", "Write ___ tens + ___ ones.", "Write the values: 50 + 3, not 5 + 3.",
           "Say “53 is equal to 50 plus 3.”", "Match the part-whole model to the sentence (We Do).", "Then + on either side: 84 = 4 + 80."],
    ido_watch=["<b>45 = 4 + 5:</b> “The 4 is in the tens. What is it worth? 40.”", "<b>Says “makes”:</b> “= means is equal to. Say it again.”"],
    talk="Partner A points to the tens and says the value. Partner B points to the ones and says the value. Both say the sentence.",
    wedo_watch=["<b>Agrees with Salma (48):</b> “Read 4 + 80. What is 80 + 4?”", "<b>Swaps tens and ones (18 for 81):</b> “Count the rods first.”"],
    stuck="Use tens rods and ones cubes. Write “___ tens + ___ ones” first, then the values.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: 53 = 50 + 3 said and written. Leave the Explain why and the multiple choice (★★★) until it is secure.",
    exits=["68 = 60 + 8.", "7 + 60 = 76 is False (7 + 60 = 67)."],
    show="Show “___ = 4 + 80” and Salma's answer 48. “Is Salma right? What is the missing number?”",
    stems="“___ is equal to ___ plus ___.” “The ___ is worth ___.” “___ is a part, ___ is a part, the whole is ___.”",
    support="Tens rods and ones cubes, a part-whole mat, a place value chart, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: expanded form, value and is equal to.",
                      point="53 is 5 tens and 3 ones. 5 tens is worth 50, so 53 = 50 + 3. Expanded form shows the value of each digit.",
                      ell="Point to the 5 rods: “50”. Point to the 3 cubes: “3”. Students echo “53 is equal to 50 plus 3.”",
                      student="“53 is equal to 50 plus 3.” Choral, partner, alone.",
                      tier2="Build 53 with tens rods and ones cubes. Pull the rods to one side: 50. The cubes: 3.",
                      watch="Students who write 5 + 3. Response: “5 + 3 is 8. What is the 5 in 53 worth?”")

attach(L, {
    "prereq": [
        N("In this problem we count tens and ones.", "5 rods are 5 tens, 3 cubes are 3 ones: that is 53.", ["Count the rods.", "Count the cubes."],
          "Frame: “There are ___ tens and ___ ones.”", "Touch each rod as you count.", "Counting each rod as 1 one. Response: “A rod is 1 ten.”",
          tools=[BUN(5, 3)]),
        N("In this problem we join tens and ones.", "50 is 5 tens, 3 is 3 ones: together 53.", ["Read 50.", "Add 3 ones."], "Frame: “50 + 3 = ___.”",
          "Tens rods and ones cubes.", "Writing 8 (5 + 3). Response: “50 is 5 tens. Show it.”", tools=[BUN(5, 3)]),
        N("In this problem we find the value of tens.", "4 tens is 10, 20, 30, 40.", ["Count in 10s 4 times."], "Frame: “4 tens is ___.”",
          "Count 4 rods in 10s.", "Writing 4. Response: “Count in 10s: 10, 20, 30, 40.”", tools=[BUN(4, 0)]),
    ],
    "ido": [
        N("In this problem we write 53 two ways.", "5 tens and 3 ones. The 5 tens are worth 50. So 53 = 50 + 3.",
          ["Count the tens: 5.", "Count the ones: 3.", "Write 5 tens + 3 ones.", "Write 50 + 3."], "Frame: “53 is equal to 50 plus 3.”",
          "Tens rods and ones cubes.", "Writing 5 + 3. Response: “What is 5 tens worth?”", say="“What is the same? What is different?”",
          tools=[BUN(5, 3), PWT(53, [50, 3])]),
        N("In this problem we write 76 in expanded form.", "7 tens is 70, 6 ones is 6. 76 = 70 + 6.", ["Count the tens.", "Write the value: 70.", "Write the ones: 6."],
          "Frame: “76 is equal to ___ plus ___.”", "Count rods in 10s.", "Writing 7 + 6. Response: “The 7 is in the tens. It is worth 70.”",
          tools=[BUN(7, 6)]),
    ],
    "wedo": [
        N("In this problem we count a base-ten picture.", "8 rods and 1 cube: 8 tens and 1 one. 80 + 1 = 81.", ["Count the rods: 8.", "Count the cubes: 1.", "80 + 1 = 81."],
          "Frame: “There are ___ tens and ___ one.”", "Count the rods in 10s.", "Writing 18. Response: “The tens come first.”", tools=[BUN(8, 1)]),
        N("In this problem we use a part-whole model.", "44 has parts 40 and 4. 44 = 40 + 4.", ["Read the parts.", "Write the sentence."],
          "Frame: “44 is equal to ___ plus ___.”", "Part-whole mat with rods and cubes.", "Writing 4 + 4. Response: “Which 4 is the tens?”",
          tools=[PWT(44, [40, 4])]),
        N("In this problem we check Salma.", "4 + 80: 80 is 8 tens, 4 is 4 ones. That is 84, not 48.", ["Read each part.", "Tens first: 80.", "84. Circle False."],
          "Frame: “Salma is wrong because ___.”", "Build 80 and 4 with rods and cubes.", "Agreeing with Salma. Response: “Which part is the tens?”",
          tools=[BUN(8, 4)]),
    ],
    "youdo": [
        N("In this problem we write 36.", "3 tens is 30, 6 ones is 6. 36 = 30 + 6.", ["Count the tens.", "Count the ones.", "Write the values."],
          "Frame: “36 is equal to ___ plus ___.”", "Tens rods and ones cubes.", "Writing 3 + 6. Response: “What are 3 tens worth?”",
          tell="“Write what each digit is worth.”", tools=[BUN(3, 6)]),
        N("In this problem we read a part-whole model.", "The parts are 20 and 9. 29 = 20 + 9.", ["Read the parts.", "Write the sentence."],
          "Frame: “29 is equal to ___ plus ___.”", "Point to each part.", "Writing 2 + 9. Response: “Look at the part: 20.”",
          tell="“The parts are in the circles.”", tools=[PWT(29, [20, 9])]),
        N("In this problem we write the number.", "60 is 6 tens, 7 is 7 ones: 67.", ["6 tens.", "7 ones.", "67."], "Frame: “60 + 7 = ___.”",
          "Build it with rods and cubes.", "Writing 607. Response: “6 tens and 7 ones. How many digits?”", tell="“Tens digit first, then ones.”",
          tools=[BUN(6, 7)]),
        N("In this problem we write 52 in expanded form.", "5 tens is 50, 2 ones is 2. 52 = 50 + 2.", ["Find the tens: 50.", "Find the ones: 2."],
          "Frame: “52 is equal to ___ plus ___.”", "Place value chart.", "Writing 5 + 2. Response: “5 + 2 is 7, not 52.”", tell="“The tens part ends in 0.”",
          tools=[BUN(5, 2), {"k": "pvchart", "cols": ["T", "O"], "digits": 52}]),
        N("In this problem we draw 47.", "Draw 4 rods (sticks) and 7 cubes (dots). 47 = 40 + 7.", ["Draw 4 tens.", "Draw 7 ones.", "Write 40 + 7."],
          "Frame: “I drew ___ tens and ___ ones.”", "Show how to draw a rod as a long stick and a cube as a dot.",
          "Drawing 47 cubes. Response: “Draw a ten as 1 stick.”", tell="“A stick is 10. A dot is 1.”", tools=[BUN(4, 7)]),
        N("In this problem we circle all that are equal to 58.", "58 = 50 + 8. 8 + 50 is the same (order does not matter). 5 + 8 = 13, 80 + 5 = 85.",
          ["Read each one.", "Find the value.", "Circle every one that is 58."], "Frame: “___ is equal to 58.”", "Rods and cubes for each.",
          "Circling 5 + 8. Response: “5 + 8 is 13.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we explain.", "45 has 4 tens and 5 ones. 4 tens is 40, so 45 = 40 + 5.", ["Count the tens and ones.", "Write the value of the tens."],
          "Frame: “45 has ___ tens and ___ ones. 4 tens is ___.”", "Build 45 with rods and cubes.", "Writing 4. Response: “4 tens: count 10, 20, 30, 40.”",
          tell="“Use the frame.”", tools=[BUN(4, 5)], reveals="Explains expanded form with place value."),
        N("In this problem we choose the expanded form.", "93 is 9 tens and 3 ones: 90 + 3.", ["Find the tens value: 90.", "Find the ones: 3.", "Circle b)."],
          "Frame: “93 is equal to ___ plus ___.”", "Place value chart.", "Circling 9 + 3. Response: “9 + 3 is 12.”", tell="“Check each one.”"),
    ],
    "exit": [
        N("In this problem we write 68 in expanded form.", "68 = 60 + 8.", ["Tens, then ones."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6 + 8. Note it.", reveals="Writes values, not digits."),
        N("In this problem we check a sentence.", "7 + 60 is 67, not 76.", ["Find 7 + 60.", "Compare with 76."], "Read the question aloud.", "Read aloud.",
          "Circling True. Note it.", reveals="Reads both sides of = by value."),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}


def _ex(t, o, say=None, draw=False):
    n = 10 * t + o
    c = [f"Build {n}: {t} rods and {o} cubes." if not draw else f"Build {n} with {t} rods and {o} cubes, then draw them: a stick for each rod, a dot for each cube.",
         f"Slide the rods to one side and count in 10s: {', '.join(str(10 * i) for i in range(1, t + 1)) if t else '0'}.", f"Slide the cubes to the other side: {o}.", f"{n} = {10 * t} + {o}."]
    return _s(c, [f"Draw a part-whole model: {n} at the top.", f"Write {10 * t} in one part and {o} in the other.", f"Write {n} = {10 * t} + {o}."],
              say or f"“The {t} is in the tens, so it is worth {10 * t}. {n} is equal to {10 * t} plus {o}.”", [BUN(t, o), PWT(n, [10 * t, o]), PV(n)],
              "Use arrow cards: put the 3 card on top of the 50 card to make 53, then pull them apart.")


_add("prereq", [_ex(5, 3, "“5 rods are 5 tens. 3 cubes are 3 ones.”"), _ex(5, 3, "“50 is 5 tens. 50 and 3 make 53.”"),
                _s(["Line up 4 rods.", "Count in 10s: 10, 20, 30, 40."], ["Jump 4 times in 10s on a number line."], "“4 tens is worth 40.”", [BUN(4, 0), {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}])])
_add("ido", [_ex(5, 3), _ex(7, 6)])
_add("wedo", [_ex(8, 1), _ex(4, 4, "“Both digits are 4, but the tens 4 is worth 40. 44 = 40 + 4.”"),
              _ex(8, 4, "“80 is the tens part even when it is written second. 4 + 80 = 84, not 48.”")])
_add("youdo", [_ex(3, 6), _ex(2, 9), _ex(6, 7, "“60 is 6 tens and 7 is 7 ones: 67.”"), _ex(5, 2), _ex(4, 7, draw=True),
               _s(["Build 58: 5 rods and 8 cubes.", "Build each choice: 50 + 8, 5 + 8, 8 + 50, 80 + 5.", "Which ones look the same as 58? 50 + 8 and 8 + 50."], ["Draw a part-whole model for 58: 50 and 8.", "Check each choice against the parts."],
                  "“The order of the parts does not change the whole.”", [BUN(5, 8), PWT(58, [50, 8])]),
               _ex(4, 5, "“45 has 4 tens and 5 ones. 4 tens is 40, so 45 = 40 + 5.”"), _ex(9, 3, "“9 tens is 90, so 93 = 90 + 3, not 9 + 3.”")])
_add("exit", [_ex(6, 8), _ex(6, 7, "“7 + 60: 60 is 6 tens, 7 is 7 ones. That is 67, not 76.”")])
for p, t in zip([L["youdo"][5], L["youdo"][7]] + L["exit"], [[BUN(5, 8), PWT(58, [50, 8])], [BUN(9, 3), PV(93)], [BUN(6, 8), PV(68)], [BUN(6, 7), PWT(67, [60, 7])]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 8 and 5.", steps=["8 needs 2 to make 10.", "5 is 2 and 3.", "10 + 3 = 13."], point="Make 10 first: 8 + 2 = 10, then 3 more is 13.",
          ell="Frame: “8 and 5 make ___.”", tier2="2 ten frames.", watch="Writing 12. Response: “5 is 2 and 3. 10 and 3?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_s(["Put 8 counters on a ten frame.", "Add 5: 2 fill it, 3 go on the next frame.", "10 and 3: 13."], ["Draw a number line 8 to 13. Jump +2, then +3."], "“Fill the ten first.”", [{"k": "tenframe", "count": 8}])),
    _gd26(intro="In this box we take 6 from 14.", steps=["14 − 4 = 10.", "6 is 4 and 2.", "10 − 2 = 8."], point="Take away to 10 first, then the rest.",
          ell="Frame: “14 take away 6 is ___.”", tier2="2 ten frames.", watch="Writing 20. Response: “Take away makes fewer.”",
          tools=[{"k": "numberline", "from": 6, "to": 14, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}],
          support=_s(["Put 14 counters on 2 ten frames.", "Take the 4 loose ones: 10.", "Take 2 more: 8."], ["Draw a number line 6 to 14. Jump −4, then −2."], "“6 is 4 and 2. 14 − 4 = 10, 10 − 2 = 8.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}])),
    _gd26(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 60.", "Count on the cubes: 61, 62.", "Write 62."], point="6 tens and 2 ones is 62.",
          ell="Frame: “6 tens and 2 ones is ___.”", tier2="Rods and cubes.", watch="Writing 8. Response: “Each rod is 10.”",
          tools=[BUN(6, 2)], support=_ex(6, 2, "“Count the rods in 10s, then count on the ones: 62.”")),
    _gd26(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30.", "Count on the ones to 35.", "Write 35."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “3 tens and 5 ones is 35.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 5}],
          support=_s(["Take 3 ten rods and 5 cubes.", "Count the rods in 10s, then count on the cubes."], ["Draw 3 sticks and 5 dots.", "Count the sticks in 10s, then the dots."], "“3 tens and 5 ones is 35.”", [{"k": "bundles", "tens": 3, "ones": 5}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "numberline", "from": 6, "to": 14, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}],
        [{"k": "bundles", "tens": 6, "ones": 2}, {"k": "partwhole", "whole": 62, "parts": [60, 2]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 62}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 35}],
    ],
    "prereq": [
        [{"k": "arrowcards", "n": 53, "split": True}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 53, "split": True}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "base10", "a": 50, "b": 3, "op": "+", "cols": ["T", "O"], "answer": 53}],
        [{"k": "arrowcards", "n": 40, "split": True}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "arrowcards", "n": 53, "split": True}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 76, "split": True}, {"k": "bundles", "tens": 7, "ones": 6}, {"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}],
    ],
    "wedo": [
        [{"k": "arrowcards", "n": 81, "split": True}, {"k": "bundles", "tens": 8, "ones": 1}, {"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 44, "split": True}, {"k": "bundles", "tens": 4, "ones": 4}, {"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 84, "split": True}, {"k": "bundles", "tens": 8, "ones": 4}, {"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "arrowcards", "n": 36, "split": True}, {"k": "bundles", "tens": 3, "ones": 6}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 29, "split": True}, {"k": "bundles", "tens": 2, "ones": 9}, {"k": "base10", "a": 29, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 67, "split": True}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 52, "split": True}, {"k": "bundles", "tens": 5, "ones": 2}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 47, "split": True}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 58, "split": True}, {"k": "bundles", "tens": 5, "ones": 8}, {"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 45, "split": True}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 93, "split": True}, {"k": "bundles", "tens": 9, "ones": 3}, {"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}],
    ],
    "exit": [
        [{"k": "arrowcards", "n": 68, "split": True}, {"k": "bundles", "tens": 6, "ones": 8}, {"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}],
        [{"k": "arrowcards", "n": 67, "split": True}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "base10", "a": 7, "b": 60, "op": "+", "cols": ["T", "O"], "answer": 67}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 62, "parts": [60, 2]}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}),
    ],
    "prereq": [
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 53, "parts": [50, 3]}),
        ({"k": "base10", "a": 50, "b": 3, "op": "+", "cols": ["T", "O"], "answer": 53}, {"k": "partwhole", "whole": 53, "parts": [50, 3]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}),
    ],
    "ido": [
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 53, "parts": [50, 3]}),
        ({"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 76, "parts": [70, 6]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 81, "parts": [80, 1]}),
        ({"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 44, "parts": [40, 4]}),
        ({"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 84, "parts": [80, 4]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 36, "parts": [30, 6]}),
        ({"k": "base10", "a": 29, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 29, "parts": [20, 9]}),
        ({"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 67, "parts": [60, 7]}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 52, "parts": [50, 2]}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 47, "parts": [40, 7]}),
        ({"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 58, "parts": [50, 8]}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 45, "parts": [40, 5]}),
        ({"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 93, "parts": [90, 3]}),
    ],
    "exit": [
        ({"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 68, "parts": [60, 8]}),
        ({"k": "base10", "a": 7, "b": 60, "op": "+", "cols": ["T", "O"], "answer": 67}, {"k": "partwhole", "whole": 67, "parts": [60, 7]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 6, 'to': 14, 'jumps': [[14, 10, '−4'], [10, 8, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[61, 62, 63], answer=62, correct_when='Shows 62 (the number cards): 62', tool={'k': 'bundles', 'tens': 6, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 tens ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 5 and 3 (or holds up the cards): 5 tens 3 ones', tool={'k': 'arrowcards', 'n': 53, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 3 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'arrowcards', 'n': 53, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'arrowcards', 'n': 40, 'split': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '53 = ___ tens + ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '53 = 5 tens + ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '53 = ___ + ...', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '53 = 50 + ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 5, 3, 50 and 3 (or holds up the cards): 5 tens + 3 ones; 50 + 3', tool={'k': 'arrowcards', 'n': 53, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '76 = ___ + ...', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': '76 = 70 + ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 70 and 6 (or holds up the cards): 70 + 6', tool={'k': 'arrowcards', 'n': 76, 'split': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '8 tens ___ ones.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': '80 + ___ = ...', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '80 + 1 = ___.', 'choices': [80, 81, 82], 'answer': 81, 'card': 'number'}], correct_when='Says 8, 1, 80, 1 and 81 (or holds up the cards): 8 tens 1 one; 80 + 1 = 81', tool={'k': 'arrowcards', 'n': 81, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '44 = ___ + ...', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '44 = 40 + ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 40 and 4 (or holds up the cards): 40 + 4', tool={'k': 'arrowcards', 'n': 44, 'split': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 4 + 80 = 84.', tool={'k': 'arrowcards', 'n': 84, 'split': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '36 = ___ + ...', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '36 = 30 + ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 30 and 6 (or holds up the cards): 30 + 6', tool={'k': 'arrowcards', 'n': 36, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '29 = ___ + ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '29 = 20 + ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 20 and 9 (or holds up the cards): 20 + 9', tool={'k': 'arrowcards', 'n': 29, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[66, 67, 68], answer=67, correct_when='Shows 67 (the number cards): 67', tool={'k': 'arrowcards', 'n': 67, 'split': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '52 = ___ + ...', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '52 = 50 + ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 50 and 2 (or holds up the cards): 50 + 2', tool={'k': 'arrowcards', 'n': 52, 'split': True}),
        dict(mode='build', prompt='Use the arrow cards to show 47 with tens and ones.', correct_when='Builds it: 4 tens and 7 ones; 40 + 7', tool={'k': 'arrowcards', 'n': 47, 'split': True}),
        dict(mode='point', prompt='Point to all that are equal to 58.', correct_when='Points to 50 + 8 and 8 + 50', tool={'k': 'arrowcards', 'n': 58, 'split': True}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='45 has ___ tens and ___ ones., 4 tens is ___.', correct_when='Says 4 tens and 5 ones; 4 tens is 40, so 45 = 40 + 5 (or holds up the cards): 4 tens and 5 ones; 4 tens is ...', tool={'k': 'arrowcards', 'n': 45, 'split': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['9 + 3', '90 + 3', '30 + 9'], answer='90 + 3', correct_when='Points to or taps 90 + 3: b) 90 + 3', tool={'k': 'arrowcards', 'n': 93, 'split': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '68 = ___ + ...', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '68 = 60 + ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 60 and 8 (or holds up the cards): 60 + 8', tool={'k': 'arrowcards', 'n': 68, 'split': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 7 + 60 = 67.', tool={'k': 'arrowcards', 'n': 67, 'split': True}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_V = "Reteach the prerequisite: the value of the tens. Count the rods in 10s: 4 rods is 10, 20, 30, 40. Write 40, not 4."
# decision 7: a partly worked We Do 1 (the I Do 1 type): the tens and ones are counted; students write the values
add_problem(L, "wedo", dict(prompt="How many tens? How many ones? Complete.", svg=TO(6, 4), work=fr("64 = 6 tens + 4 ones") + fr("64 = {B} + {B}"),
                            a="60 + 4", notes="Partly worked: 64 = 6 tens + 4 ones is written. Students write the values: 60 + 4."),
            dict(intro="In this problem we finish the last step.", point="64 is 6 tens and 4 ones. 6 tens is worth 60, so 64 = 60 + 4.",
                 steps=["Read the first line: 6 tens + 4 ones.", "6 tens is worth 60.", "Students write 60 + 4."],
                 say="“6 tens and 4 ones is done. What are 6 tens worth? Write the values.”", student="“64 is equal to 60 plus 4.”",
                 ell="Frame: “64 is equal to ___ plus ___.”", tier2="Build 64 with tens rods and ones cubes. Count the rods in 10s.",
                 watch="Writing 6 + 4. Response: “6 + 4 is 10, not 64. What are 6 tens worth?”", stuck=_V, tools=[BUN(6, 4), PWT(64, [60, 4])]),
            _ex(6, 4), best=[BUN(6, 4), PWT(64, [60, 4]), PV(64)], tools=(BUN(6, 4), PWT(64, [60, 4])),
            nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                          steps=[{'prompt': '64 = ___ + 4.', 'choices': [6, 40, 60], 'answer': 60, 'card': 'number'}, {'prompt': '64 = 60 + ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}],
                          correct_when='Shows 60 and 4 (or holds up the cards): 60 + 4', tool=PWT(64, [60, 4])), at=0)
# decision 7: 3 ★ problems of one type in a row (a picture, then ___ = ___ + ___): 36, a new 42, 29
add_problem(L, "youdo", dict(stars=1, prompt="Complete.", svg=TO(4, 2), work=big("42 = {B} + {B}"), a="40 + 2"),
            dict(intro="In this problem we write 42.", point="4 tens is 40, 2 ones is 2. 42 = 40 + 2.", steps=["Count the tens.", "Count the ones.", "Write the values."],
                 tell="“Write what each digit is worth.”", ell="Frame: “42 is equal to ___ plus ___.”", tier2="Tens rods and ones cubes.",
                 watch="Writing 4 + 2. Response: “What are 4 tens worth?”", stuck=_V, tools=[BUN(4, 2)]),
            _ex(4, 2), best=[BUN(4, 2), PWT(42, [40, 2]), PV(42)], tools=(BUN(4, 2), PWT(42, [40, 2])),
            nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                          steps=[{'prompt': '42 = ___ + 2.', 'choices': [4, 20, 40], 'answer': 40, 'card': 'number'}, {'prompt': '42 = 40 + ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}],
                          correct_when='Shows 40 and 2 (or holds up the cards): 40 + 2', tool=PWT(42, [40, 2])), at=1)
_PWR = "Reteach the prerequisite: a part-whole model. Put the rods in one part and the cubes in the other, then push them together: the whole."
fill_teacher(L, {
    "prereq": [("“Count the rods. Count the cubes.”", "Reteach the prerequisite: a rod is 1 ten. Lay 10 cubes next to a rod: the same."),
               ("“50 is 5 tens. 3 more ones. What number?”", _V), ("“Count the rods in 10s.”", "Reteach the prerequisite: count in 10s to 100 on a hundred square.")],
    "ido": [(None, _V), ("“7 tens. What are they worth?”", _V)],
    "wedo": [(None, None), ("“Count the rods first. Then the cubes.”", _V), ("“Read the parts. Which part is the tens?”", _PWR),
             ("“Which part is the tens? Tens first.”", "Reteach the prerequisite: the tens part ends in 0. Build 80 and 4 with rods and cubes and count it.")],
    "youdo": [(None, _V), (None, None), (None, _PWR), (None, _V), (None, _V), (None, "Reteach the prerequisite: a stick is 10, a dot is 1. Build 47, then draw each rod as a stick."),
              (None, "Reteach the prerequisite: the parts can swap places. Build 50 and 8, then swap them: still 58."), (None, _V), (None, _V)],
    "exit": [("“Read it yourself. What is each digit worth?”", _V), ("“Read it yourself. Which part is the tens?”", _V)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "picture, then ___ = ___ + ___" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
