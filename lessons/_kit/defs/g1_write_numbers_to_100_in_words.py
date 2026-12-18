"""Grade 1 · Write numbers to 100 in words.
Sources: WRM Y2 Autumn Block 1 (Place value) Step 6 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). A number to 100 is written as its tens word and its ones word joined with a hyphen: 7 tens =
seventy, 6 ones = six, 76 = seventy-six. Teens are one word; multiples of 10 have no ones word; twenty, thirty, forty,
fifty are special. A word bank (numerals over words) stays on the sheet. Pictures are our own.
CCSS test items (1.NBT.A.1, 2.NBT.A.3): words to numerals and numerals to words; count a big picture of single cubes in
rows of 10 with a short last row and write how many. Test formats: multiple choice, circle all that apply,
True / False with "Explain". Year build yb72."""
import svg
from lessons import lines
from defs._yb72 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, nc, T, INK
from defs._yb01 import tens_ones
from defs.g1_partition_numbers_to_100 import PW
from defs._k_w09 import trk

BUN = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PWT = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
TO = lambda t, o, s=20: nc(tens_ones(t, o, s=s))
WL = lines(1)

ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
TENS = ["", "ten", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def word(n):
    if n == 100: return "one hundred"
    if n < 10: return ONES[n] or "zero"
    if n < 20: return ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"][n - 10]
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")


def bank(cw=96, rh=58, fs=21):
    """a word bank: the ones words 1 to 9 on top, the tens words 10 to 90 below (numeral over word)."""
    b = ""
    for r, (vals, fill) in enumerate((([1, 2, 3, 4, 5, 6, 7, 8, 9], "#fde7e4"), ([10, 20, 30, 40, 50, 60, 70, 80, 90], "#fdf3cf"))):
        for c, v in enumerate(vals):
            x, y = 4 + c * cw, 4 + r * rh
            b += (f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
                  + T(x + cw / 2, y + rh * 0.42, str(v), fs + 2) + T(x + cw / 2, y + rh * 0.84, word(v), fs, w="400"))
    return svg._svg(8 + 9 * cw, 8 + 2 * rh, b)


def cubes(n, s=30, gap=4, per=10):
    """n single cubes in rows of 10 (the last row short): count them all."""
    b = ""
    for i in range(n):
        r, c = divmod(i, per)
        x, y = 4 + c * (s + gap) + (8 if c >= 5 else 0), 4 + r * (s + gap + 4)
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#4f9bd9" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    rows = (n + per - 1) // per
    return svg._svg(8 + per * (s + gap) + 8, 8 + rows * (s + gap + 4), b)


WARM4 = [
    calc("9 + 4 =", "13", "Addition facts", "fluency"),
    calc("15 − 7 =", "8", "Subtract across 10", "last week"),
    Wm(wq("Count the tens and ones.", TO(4, 7, 16), "{B}"), "47", "4 tens and 7 ones. What number?", "Place value", "last month"),
    Wm(wq("Count in 10s. What comes next?", trk([40, 50, 60, None], cell=70, h=60, fs=30)), "70", "40, 50, 60, ___", "Count in 10s", "last term"),
]

L = dict(
    id="G1_Write_numbers_to_100_in_words", warm_h=30, check_h=46,
    tools=["bundles", "partwhole", "hundred", "pvchart"],
    grade="Grade 1",
    title="Write numbers to 100 in words",
    ican="I can write numbers to 100 in words.",
    ccss="1.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 2 · Autumn Block 1 · Step 6",
    prereq=[
        dict(q=wq("Write 9 in words.") + WL, a="nine", slide="Write 9 in words."),
        dict(q=wq("Write 17 in words.") + WL, a="seventeen", slide="Write 17 in words."),
        dict(q=wq("Count the tens and ones.", TO(3, 5, 16), "{B} tens {B} ones"), a="3 tens 5 ones", slide="How many tens? How many ones?"),
    ],
    intro=dict(
        vocab=[("numeral", "a number in digits: 76"), ("number word", "how we write it in words: seventy-six"),
               ("hyphen", "a short line that joins 2 words: -")],
        svg=bank(),
        rule="Write the tens word. Write the ones word. Join them with a hyphen: seventy-six.",
        stem="___ tens is ___. ___ ones is ___. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="76 is 7 tens and 6 ones. Write 76 in words. Use the word bank.", svg=bank(rh=78, fs=26), work=WL, a="seventy-six",
             notes="7 tens is seventy. 6 ones is six. Join them with a hyphen: seventy-six."),
        dict(prompt="Write 83 in words.", svg=PW(83, [80, 3], r=50), work=WL, a="eighty-three",
             notes="80 is eighty. 3 is three. 83 is eighty-three. The word bank shows each word."),
        dict(prompt="Write fifty-eight as a numeral.", work=big("fifty-eight = {B}"), a="58",
             notes="fifty is 5 tens, eight is 8 ones. 58, not 508: 5 tens and 8 ones is a 2-digit number."),
    ],
    wedo=[
        dict(prompt="Write the number in numerals and in words.", svg=TO(4, 5), work=big("{B}") + WL, a="45; forty-five"),
        dict(prompt="Write 39 in words.", svg=PW(39, [30, 9], r=50), work=WL, a="thirty-nine"),
        dict(prompt="Count the cubes. Write how many.", svg=cubes(48), work=big("{B} cubes"), a="48 cubes (4 rows of 10 and 8)"),
        dict(prompt="Majid says: “The number after twenty-nine is twenty-ten.” Circle True or False. Write the number.", work=TF + WL,
             a="False. thirty"),
    ],
    youdo=[
        dict(stars=1, prompt="Write 70 in words.", svg=TO(7, 0), work=WL, a="seventy"),
        dict(stars=1, prompt="Write 21 in words.", work=WL, a="twenty-one"),
        dict(stars=1, prompt="Write the numeral.", work=big("sixty-four = {B}"), a="64"),
        dict(stars=2, prompt="Count the cubes. Write how many.", svg=cubes(36), work=big("{B} cubes"), a="36 cubes"),
        dict(stars=2, prompt="Write 87 in words.", work=WL, a="eighty-seven"),
        dict(stars=2, prompt="Which is forty-two? Circle it.", work=mc(["402", "42", "24"]), a="b) 42"),
        dict(stars=3, prompt="Circle all the words spelled the right way.", work=choices(["forty", "fourty", "twenty", "twoty"]),
             a="forty and twenty"),
        dict(stars=3, prompt="Joud writes 57 as “five-seven”. Circle True or False. Write it the right way.", work=TF + WL,
             a="False. fifty-seven"),
    ],
    exit=[
        dict(wide=True, prompt="Count the cubes. Write how many in numerals and in words.", svg=cubes(53), work=big("{B}") + WL,
             a="53; fifty-three"),
        dict(wide=True, prompt="Write the numeral.", work=big("ninety-one = {B}"), a="91"),
    ],
)
L["student_intro"] = "In this lesson we will write numbers to 100 in words. We write the tens word, then the ones word, with a hyphen."
finish_warm(L, WARM4, "Give counters for box 1, a ten frame for box 2, tens rods and ones cubes for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 6 · Write numbers to 100 in words"
L["guide_url"] = "https://drive.google.com/file/d/1ktVkW6nynEHFk75jNJZ9f09BFz8TVTCd/view"
L["guide"] = guide(
    one="We write a number to 100 in words: the tens word, then the ones word, joined with a hyphen (76 = seventy-six).",
    dnm="tens word + ones word with a hyphen. Teens are one word. Multiples of 10 have no ones word. twenty, thirty, forty, fifty are special.",
    model="Tens rods and ones cubes with the word bank (numerals over words) always on view.",
    avoid="Digit by digit words (“five-seven” for 57); “twenty-ten”; writing 508 for fifty-eight; “twoty”, “fourty”.",
    strands=["addition facts (fluency)", "subtract across 10 (last week)", "place value (last month)", "count in 10s (last term)"],
    checks=["9 is nine.", "17 is seventeen.", "35 is 3 tens and 5 ones."],
    gate="if words to 20 are not secure, stop. Read the word cards 11 to 20 in order and build each with rods and cubes first.",
    vocab=[("numeral", "a number in digits: 76"), ("number word", "how we write it in words: seventy-six"),
           ("hyphen", "a short line that joins 2 words: -")],
    words=["“How many tens? Write the tens word.”", "“How many ones? Write the ones word.”", "“Join them with a hyphen.”",
           "“Does twenty-ten make sense? What should it be?”"],
    routine="Read the numeral, find the tens word, find the ones word, say it, write it with a hyphen, check the word bank.",
    route=["How many tens? How many ones?", "Write the tens word: 7 tens is seventy.", "Write the ones word: 6 ones is six.",
           "Join with a hyphen: seventy-six.", "Words to numerals: fifty-eight is 58.", "Special cases: 70 (no ones word), teens."],
    ido_watch=["<b>“five-seven” for 57:</b> “5 tens is fifty, not five.”", "<b>508 for fifty-eight:</b> “5 tens and 8 ones. How many digits?”"],
    talk="Partner A says the tens word. Partner B says the ones word. Both say the whole number, then write it.",
    wedo_watch=["<b>Agrees with Majid:</b> “Count on: 28, 29, 30. What is 30 in words?”", "<b>Counts cubes 1 by 1 and loses count:</b> “Each full row is 10. Count the rows in 10s.”"],
    stuck="Use the word bank and word cards. Do a multiple of 10 first (seventy), then add the ones word.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Point to the word bank.",
    skip="Protect: tens word + ones word + hyphen. Leave the spelling and find-the-mistake problems (★★★) until this is secure.",
    exits=["53; fifty-three.", "ninety-one = 91."],
    show="Show Majid: “The number after twenty-nine is twenty-ten.” “Do you agree? What should it be?”",
    stems="“___ tens is ___.” “___ ones is ___.” “The number is ___.” “Each row is 10.”",
    support="Word bank, numeral and word cards, tens rods and ones cubes, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: numeral, number word and hyphen.",
                      point="76 is 7 tens and 6 ones. The tens word is seventy, the ones word is six. The word follows the tens and ones: seventy-six.",
                      ell="Point to 76: “numeral”. Point to seventy-six: “number word”. Point to the -: “hyphen”. Students echo.",
                      student="“7 tens is seventy. 6 ones is six. The number is seventy-six.” Choral, partner, alone.",
                      tier2="Two word cards, seventy and six. Slide them together and put a hyphen between them.",
                      watch="Students who say “seven-six”. Response: “7 tens is seventy. Find it in the word bank.”")

attach(L, {
    "prereq": [
        N("In this problem we write 9 in words.", "9 is nine.", ["Find 9 in the word bank.", "Write nine."], "Frame: “9 is ___.”",
          "Word cards 1 to 10.", "Writing “nien”. Response: “Copy it from the word bank.”"),
        N("In this problem we write 17 in words.", "17 is a teen: one word, seventeen.", ["Say it.", "Write seventeen."], "Frame: “17 is ___.”",
          "Word cards 11 to 20.", "Writing “seven-ten”. Response: “Teens are one word: seventeen.”"),
        N("In this problem we count tens and ones.", "3 rods and 5 cubes: 3 tens and 5 ones is 35.", ["Count the rods.", "Count the cubes."],
          "Frame: “There are ___ tens and ___ ones.”", "Touch each rod.", "Counting a rod as 1. Response: “A rod is 10.”", tools=[BUN(3, 5)]),
    ],
    "ido": [
        N("In this problem we write 76 in words.", "7 tens is seventy, 6 ones is six, so 76 is seventy-six.",
          ["Count the tens: seventy.", "Count the ones: six.", "Join with a hyphen."], "Frame: “7 tens is ___. 6 ones is ___.”",
          "Two word cards slide together.", "Writing “seven-six”. Response: “7 tens is seventy.”", say="“How many tens? Write the tens word.”",
          tools=[BUN(7, 6)]),
        N("In this problem we use a part-whole model.", "The parts 80 and 3 give the words eighty and three: eighty-three.",
          ["Read the tens part: eighty.", "Read the ones part: three.", "Join: eighty-three."], "Frame: “The number is ___.”",
          "Point to each part, then the word bank.", "Writing “eightythree”. Response: “Join with a hyphen.”", tools=[PWT(83, [80, 3])]),
        N("In this problem we write a numeral from words.", "fifty is 5 tens, eight is 8 ones: 58.", ["fifty: 5 tens.", "eight: 8 ones.", "Write 58."],
          "Frame: “fifty-eight is ___.”", "Build it with rods and cubes.", "Writing 508. Response: “5 tens and 8 ones. 2 digits.”", tools=[BUN(5, 8)]),
    ],
    "wedo": [
        N("In this problem we write a number 2 ways.", "4 tens and 5 ones: 45, forty-five.", ["Count the tens and ones.", "Write 45.", "Write forty-five."],
          "Frame: “The number is ___.”", "Word bank.", "Writing “fourty-five”. Response: “Check the word bank: forty.”", tools=[BUN(4, 5)]),
        N("In this problem we write 39 in words.", "30 is thirty, 9 is nine: thirty-nine.", ["Tens word.", "Ones word.", "Hyphen."],
          "Frame: “30 is ___. 9 is ___.”", "Point to each part.", "Writing “three-nine”. Response: “30 is thirty.”", tools=[PWT(39, [30, 9])]),
        N("In this problem we count cubes in rows of 10.", "4 full rows of 10 is 40, and 8 more: 48.", ["Count the full rows in 10s.", "Count on the last row.", "Write 48."],
          "Frame: “___ rows of 10 and ___ more is ___.”", "Cover the last row. Count in 10s.", "Counting 1 by 1 and losing count. Response: “Each row is 10.”",
          tools=[BUN(4, 8)]),
        N("In this problem we check Majid.", "After 29 comes 30. 30 is thirty, not twenty-ten.", ["Count on from 29.", "Write 30 in words.", "Circle False."],
          "Frame: “The number after 29 is ___.”", "Hundred square: find 29, then the next number.", "Agreeing with Majid. Response: “10 ones make a new ten.”"),
    ],
    "youdo": [
        N("In this problem we write 70 in words.", "7 tens is seventy. There are no ones, so there is no ones word.", ["Count the tens.", "Write seventy."],
          "Frame: “7 tens is ___.”", "Word bank.", "Writing “seventy-zero”. Response: “No ones: just seventy.”",
          tell="“0 ones: no ones word.”", tools=[BUN(7, 0)]),
        N("In this problem we write 21 in words.", "2 tens is twenty, 1 one is one: twenty-one.", ["Tens word.", "Ones word.", "Hyphen."],
          "Frame: “21 is ___.”", "Word bank.", "Writing “twoty-one”. Response: “2 tens is twenty.”", tell="“Use the word bank.”", tools=[BUN(2, 1)]),
        N("In this problem we write a numeral.", "sixty is 6 tens, four is 4 ones: 64.", ["sixty: 6.", "four: 4.", "64."], "Frame: “sixty-four is ___.”",
          "Build it.", "Writing 604. Response: “2 digits: tens and ones.”", tell="“Tens digit, then ones digit.”", tools=[BUN(6, 4)]),
        N("In this problem we count cubes.", "3 full rows of 10 is 30, and 6 more: 36.", ["Count the rows in 10s.", "Count on.", "Write 36."],
          "Frame: “___ rows of 10 and ___ more.”", "Cover the last row.", "Counting 1 by 1. Response: “Count the rows in 10s.”",
          tell="“Each full row is 10.”", tools=[BUN(3, 6)]),
        N("In this problem we write 87 in words.", "8 tens is eighty, 7 ones is seven: eighty-seven.", ["Tens word.", "Ones word.", "Hyphen."],
          "Frame: “87 is ___.”", "Word bank.", "Writing “eight-seven”. Response: “8 tens is eighty.”", tell="“Join with a hyphen.”", tools=[BUN(8, 7)]),
        N("In this problem we choose the numeral.", "forty is 4 tens, two is 2 ones: 42.", ["Find the tens: 4.", "Find the ones: 2.", "Circle b)."],
          "Frame: “forty-two is ___.”", "Rods and cubes.", "Circling 402. Response: “2 digits, not 3.”", tell="“Check every choice.”"),
        N("In this problem we check spelling.", "forty has no u. twenty, not twoty. These words are special.", ["Read each word.", "Check the word bank.", "Circle all the right ones."],
          "Frame: “___ is spelled the right way.”", "Word bank.", "Circling fourty. Response: “Look at the word bank: forty.”",
          tell="“There can be more than 1 answer.”"),
        N("In this problem we check Joud.", "57 is 5 tens and 7 ones: fifty-seven, not five-seven.", ["5 tens: fifty.", "7 ones: seven.", "Circle False."],
          "Frame: “5 tens is ___.”", "Rods and cubes.", "Circling True. Response: “What are 5 tens?”", tell="“Say the tens word.”",
          tools=[BUN(5, 7)], reveals="Words follow place value."),
    ],
    "exit": [
        N("In this problem we count and write.", "5 rows of 10 and 3: 53, fifty-three.", ["Count.", "Numeral.", "Words."], "Read the question aloud.",
          "Read aloud; no prompting.", "Counting wrong or “five-three”. Note it.", reveals="Counts in 10s and writes the words."),
        N("In this problem we write a numeral.", "ninety is 9 tens, one is 1: 91.", ["Write 91."], "Read the question aloud.", "Read aloud.",
          "Writing 901. Note it.", reveals="Words to numerals."),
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


def _w(n, to_num=False, say=None):
    t, o = divmod(n, 10)
    tw, ow = TENS[t], ONES[o]
    c = [f"Build {n}: {t} rods and {o} cubes." if o else f"Build {n}: {t} rods, no cubes.", f"Put the word card “{tw}” on the rods.",
         (f"Put the word card “{ow}” on the cubes." if o else "No cubes: no ones word."), (f"Slide the cards together with a hyphen: {word(n)}." if o else f"The word is {tw}.")]
    if to_num: c = [f"Read “{word(n)}”: find {tw} and {ow} in the word bank." if o else f"Find {tw} in the word bank.", f"Build {t} rods" + (f" and {o} cubes." if o else "."), f"Put a digit card on each: {t} and {o}. The numeral is {n}."]
    return _s(c, [f"Draw a part-whole model: {n}, {10 * t} and {o}." if o else f"Draw {t} sticks for {t} tens.", f"Write the word under each part: {tw}" + (f", {ow}." if o else "."), "Check each word in the word bank."],
              say or f"“{t} tens is {tw}." + (f" {o} ones is {ow}. The number is {word(n)}.”" if o else "”"), [BUN(t, o), PWT(n, [10 * t, o]) if o else PV(n), {"k": "hundred", "shade": [n]}],
              "Make number word cards for 1 to 9 and 10 to 90 to build any number.")


_add("prereq", [
    _s(["Put 9 cubes in a line.", "Find the card that says nine.", "Copy the word."], ["Find 9 in the word bank: nine."], "“9 is nine.”", [{"k": "tenframe", "count": 9}]),
    _s(["Build 17: 1 rod and 7 cubes.", "Teens are one word: seventeen.", "Copy it from the word card."], ["Find 17 on a number track and read its word."], "“17 is 1 ten and 7 ones. We say seventeen, one word.”", [BUN(1, 7), {"k": "tenframe", "count": 10, "frames": 2, "count2": 7}]),
    _w(35, say="“3 rods are 3 tens. 5 cubes are 5 ones.”"),
])
_add("ido", [_w(76), _w(83), _w(58, True, "“fifty is 5 tens, eight is 8 ones: 58, a 2-digit number.”")])
_add("wedo", [_w(45), _w(39),
              _s(["Lay out 48 cubes in rows of 10.", "Put a rod beside each full row: 4 rods.", "Count: 10, 20, 30, 40, then 41 … 48."], ["Ring each full row of 10.", "Count the rings in 10s, then the single cubes."], "“Each full row is 10. Count the rows in 10s.”", [BUN(4, 8), {"k": "hundred", "shade": [48]}]),
              _s(["Count on with cubes: 28, 29.", "Add 1 more cube: 10 ones make a new ten. 3 tens.", "3 tens is thirty, not twenty-ten."], ["Find 29 on a 100 square. The next square is 30."], "“After twenty-nine comes thirty. There is no ten ones word.”", [BUN(2, 9), {"k": "hundred", "window": [21, 40], "shade": [29, 30]}])])
_add("youdo", [_w(70, say="“7 tens is seventy. 0 ones: no ones word.”"), _w(21), _w(64, True),
               _s(["Lay out 36 cubes in rows of 10.", "Put a rod beside each full row: 3 rods.", "Count: 10, 20, 30, then 31 … 36."], ["Ring each full row of 10. Count in 10s, then the ones."], "“3 full rows and 6 more is 36.”", [BUN(3, 6), {"k": "hundred", "shade": [36]}]),
               _w(87), _w(42, True, "“forty is 4 tens, two is 2 ones: 42. Not 402, not 24.”"),
               _s(["Put out the cards forty, fourty, twenty, twoty.", "Check each card against the word bank.", "forty and twenty match."], ["Underline the start of each word: for-, twen-."], "“forty has no u. twenty starts with twen.”", [BUN(4, 0), BUN(2, 0)]),
               _w(57, say="“5 tens is fifty, not five. 57 is fifty-seven.”")])
_add("exit", [_w(53), _w(91, True)])
for p, t in zip([L["prereq"][0], L["prereq"][1], L["wedo"][3], L["youdo"][5], L["youdo"][6]] + L["exit"],
                [[{"k": "tenframe", "count": 9}], [BUN(1, 7)], [{"k": "hundred", "window": [21, 40], "shade": [29, 30]}], [BUN(4, 2), PV(42)], [BUN(4, 0), BUN(2, 0)], [BUN(5, 3), PV(53)], [BUN(9, 1), PV(91)]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 9 and 4.", steps=["9 needs 1 to make 10.", "4 is 1 and 3.", "10 + 3 = 13."], point="Make 10 first: 9 + 1 = 10, then 3 more is 13.",
          ell="Frame: “9 and 4 make ___.”", tier2="2 ten frames.", watch="Writing 12. Response: “4 is 1 and 3. 10 and 3?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_s(["Put 9 counters on a ten frame.", "Add 4: 1 fills it, 3 go on the next frame.", "10 and 3: 13."], ["Draw a number line 8 to 14. Jump +1, then +3."], "“Fill the ten first.”", [{"k": "tenframe", "count": 9}])),
    _gd26(intro="In this box we take 7 from 15.", steps=["15 − 5 = 10.", "7 is 5 and 2.", "10 − 2 = 8."], point="Take away to 10 first, then the rest.",
          ell="Frame: “15 take away 7 is ___.”", tier2="2 ten frames.", watch="Writing 22. Response: “Take away makes fewer.”",
          tools=[{"k": "numberline", "from": 6, "to": 16, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}],
          support=_s(["Put 15 counters on 2 ten frames.", "Take the 5 loose ones: 10.", "Take 2 more: 8."], ["Draw a number line 6 to 16. Jump −5, then −2."], "“7 is 5 and 2. 15 − 5 = 10, 10 − 2 = 8.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}])),
    _gd26(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 40.", "Count on the cubes: 41 … 47.", "Write 47."], point="4 tens and 7 ones is 47.",
          ell="Frame: “4 tens and 7 ones is ___.”", tier2="Rods and cubes.", watch="Writing 11. Response: “Each rod is 10.”",
          tools=[BUN(4, 7)], support=_s(["Build 47: 4 rods and 7 cubes.", "Count the rods in 10s, then count on the cubes."], ["Draw 4 sticks and 7 dots. Count 10, 20, 30, 40, 41 … 47."], "“4 tens and 7 ones is 47.”", [BUN(4, 7), PV(47)])),
    _gd26(intro="In this box we count in 10s.", steps=["Say 40, 50, 60.", "1 more ten: 70.", "Write 70."], point="Counting in 10s adds 1 ten each time.",
          ell="Frame: “After 60 comes ___.”", tier2="Ten rods.", watch="Writing 61. Response: “Add a ten, not a one.”",
          tools=[{"k": "hundred", "multiples": 10}],
          support=_s(["Line up 4 rods, then add rods one at a time: 50, 60, 70."], ["Count down the 10s column of a 100 square."], "“Each rod is 10 more.”", [BUN(7, 0), {"k": "hundred", "multiples": 10}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 4], "answer": 13}],
        [{"k": "numberline", "from": 6, "to": 16, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [7, "?"], "answer": 8}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}],
        [{"k": "hundred", "multiples": 10}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "countingstick", "step": 10, "from": 0}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 9}, {"k": "counters", "n": 9, "rows": 5}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "arrowcards", "n": 17, "split": True}, {"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "arrowcards", "n": 35, "split": True}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 7, "ones": 6}, {"k": "arrowcards", "n": 76, "split": True}, {"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 8, "ones": 3}, {"k": "arrowcards", "n": 83, "split": True}, {"k": "base10", "a": 83, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 5, "ones": 8}, {"k": "arrowcards", "n": 58, "split": True}, {"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "arrowcards", "n": 45, "split": True}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 9}, {"k": "arrowcards", "n": 39, "split": True}, {"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 4, "ones": 8}, {"k": "arrowcards", "n": 48, "split": True}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 2, "ones": 9}, {"k": "arrowcards", "n": 29, "split": True}, {"k": "base10", "a": 29, "op": "show", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "arrowcards", "n": 70, "split": True}, {"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 2, "ones": 1}, {"k": "arrowcards", "n": 21, "split": True}, {"k": "base10", "a": 21, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "arrowcards", "n": 64, "split": True}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "arrowcards", "n": 36, "split": True}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 8, "ones": 7}, {"k": "arrowcards", "n": 87, "split": True}, {"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "arrowcards", "n": 42, "split": True}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "arrowcards", "n": 40, "split": True}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 5, "ones": 7}, {"k": "arrowcards", "n": 57, "split": True}, {"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 5, "ones": 3}, {"k": "arrowcards", "n": 53, "split": True}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 9, "ones": 1}, {"k": "arrowcards", "n": 91, "split": True}, {"k": "base10", "a": 91, "op": "show", "cols": ["T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 6, "to": 16, "jumps": [[15, 10, "−5"], [10, 8, "−2"]]}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 9}, {"k": "counters", "n": 9, "rows": 5}),
        ({"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 7}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 35, "parts": [30, 5]}),
    ],
    "ido": [
        ({"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 76, "parts": [70, 6]}),
        ({"k": "base10", "a": 83, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 83, "parts": [80, 3]}),
        ({"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 58, "parts": [50, 8]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 45, "parts": [40, 5]}),
        ({"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 39, "parts": [30, 9]}),
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "hundred", "shade": [48]}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "hundred", "window": [21, 40], "shade": [29, 30]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 0}),
        ({"k": "base10", "a": 21, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 21, "parts": [20, 1]}),
        ({"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 64, "parts": [60, 4]}),
        ({"k": "bundles", "tens": 3, "ones": 6}, {"k": "hundred", "shade": [36]}),
        ({"k": "base10", "a": 87, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 87, "parts": [80, 7]}),
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 42, "parts": [40, 2]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "bundles", "tens": 2, "ones": 0}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 57, "parts": [50, 7]}),
    ],
    "exit": [
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 53, "parts": [50, 3]}),
        ({"k": "base10", "a": 91, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 91, "parts": [90, 1]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 4 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 7 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 6, 'to': 16, 'jumps': [[15, 10, '−5'], [10, 8, '−2']]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'hundred', 'multiples': 10}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the word for 9.', choices=['eight', 'nine', 'ten'], answer='nine', correct_when='Points to or taps nine: nine', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='word', prompt='Point to the word for 17.', choices=['sixteen', 'seventeen', 'eighteen'], answer='seventeen', correct_when='Points to or taps seventeen: seventeen', tool={'k': 'bundles', 'tens': 1, 'ones': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 tens ___ ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 3 and 5 (or holds up the cards): 3 tens 5 ones', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the word for 76.', choices=['seventy-five', 'seventy-six', 'seventy-seven'], answer='seventy-six', correct_when='Points to or taps seventy-six: seventy-six', tool={'k': 'bundles', 'tens': 7, 'ones': 6}),
        dict(mode='tap', card='word', prompt='Point to the word for 83.', choices=['eighty-two', 'eighty-three', 'eighty-four'], answer='eighty-three', correct_when='Points to or taps eighty-three: eighty-three', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[57, 58, 59], answer=58, correct_when='Shows 58 (the number cards): 58', tool={'k': 'bundles', 'tens': 5, 'ones': 8}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___', correct_when='Says 45; forty-five (or holds up the cards): 45; forty-five', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='tap', card='word', prompt='Point to the word for 39.', choices=['thirty-eight', 'thirty-nine', 'forty'], answer='thirty-nine', correct_when='Points to or taps thirty-nine: thirty-nine', tool={'k': 'bundles', 'tens': 3, 'ones': 9}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48 cubes (4 rows of 10 and 8)', tool={'k': 'bundles', 'tens': 4, 'ones': 8}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. thirty', tool={'k': 'bundles', 'tens': 2, 'ones': 9}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the word for 70.', choices=['sixty', 'seventy', 'eighty'], answer='seventy', correct_when='Points to or taps seventy: seventy', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the word for 21.', choices=['twenty', 'twenty-one', 'twenty-two'], answer='twenty-one', correct_when='Points to or taps twenty-one: twenty-one', tool={'k': 'bundles', 'tens': 2, 'ones': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[63, 64, 65], answer=64, correct_when='Shows 64 (the number cards): 64', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36 cubes', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='tap', card='word', prompt='Point to the word for 87.', choices=['eighty-six', 'eighty-seven', 'eighty-eight'], answer='eighty-seven', correct_when='Points to or taps eighty-seven: eighty-seven', tool={'k': 'bundles', 'tens': 8, 'ones': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[402, 42, 24], answer=42, correct_when='Points to or taps 42: b) 42', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
        dict(mode='tap', card='word', prompt='Point to all the words spelled the right way.', choices=['forty', 'fourty', 'twenty', 'twoty'], answers=['forty', 'twenty'], correct_when='Points to forty and twenty', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. fifty-seven', tool={'k': 'bundles', 'tens': 5, 'ones': 7}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___', correct_when='Says 53; fifty-three (or holds up the cards): 53; fifty-three', tool={'k': 'bundles', 'tens': 5, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[90, 91, 92], answer=91, correct_when='Shows 91 (the number cards): 91', tool={'k': 'bundles', 'tens': 9, 'ones': 1}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# (the support helper _w is reused as a loop name above, so the 2 new support cards are written out)
_WB = "Reteach the prerequisite: the tens words. Point to each rod and read the word bank: 10 ten, 20 twenty, 30 thirty."
# decision 7: a partly worked We Do 1 (the I Do 1 type): the tens word and the ones word are found; students join them with a hyphen
add_problem(L, "wedo", dict(wide=True, prompt="Write 54 in words. Use the word bank.", svg=bank(rh=78, fs=26),
                            work=fr("5 tens is fifty. 4 ones is four.") + WL, a="fifty-four",
                            notes="Partly worked: the tens word (fifty) and the ones word (four) are found. Students join them with a hyphen: fifty-four."),
            dict(intro="In this problem we finish the last step.", point="5 tens is fifty. 4 ones is four. Join them with a hyphen: fifty-four.",
                 steps=["Read the first line: fifty, four.", "Join the 2 words with a hyphen.", "Students write fifty-four."],
                 say="“The tens word is fifty. The ones word is four. Join them with a hyphen.”", student="“54 is fifty-four.”",
                 ell="Frame: “5 tens is ___. 4 ones is ___. The number is ___.”", tier2="Two word cards, fifty and four, slide together.",
                 watch="Writing “five-four”. Response: “5 tens is fifty. Find it in the word bank.”", stuck=_WB, tools=[BUN(5, 4), PWT(54, [50, 4])]),
            _s(["Build 54: 5 rods and 4 cubes.", "Put the word card “fifty” on the rods.", "Put the word card “four” on the cubes.", "Slide the cards together with a hyphen: fifty-four."], ["Draw a part-whole model: 54, 50 and 4.", "Write the word under each part: fifty, four.", "Check each word in the word bank."], "“5 tens is fifty. 4 ones is four. The number is fifty-four.”", [BUN(5, 4), PWT(54, [50, 4]), {"k": "hundred", "shade": [54]}], "Make number word cards for 1 to 9 and 10 to 90 to build any number."),
            best=[BUN(5, 4), PWT(54, [50, 4]), PV(54)], tools=(BUN(5, 4), PWT(54, [50, 4])),
            nopencil=dict(mode='tap', card='word', prompt='Point to the right word.', choices=['five-four', 'fifty-four', 'forty-five'], answer='fifty-four',
                          correct_when='Points to or taps fifty-four: fifty-four', tool=BUN(5, 4)), at=0)
# decision 7: 3 ★ problems of one type in a row (write a number in words): 70, 21 and a new 62
add_problem(L, "youdo", dict(stars=1, prompt="Write 62 in words.", svg=TO(6, 2), work=WL, a="sixty-two"),
            dict(intro="In this problem we write 62 in words.", point="6 tens is sixty, 2 ones is two: sixty-two.", steps=["Tens word.", "Ones word.", "Hyphen."],
                 tell="“Use the word bank.”", ell="Frame: “62 is ___.”", tier2="Word bank.", watch="Writing “six-two”. Response: “6 tens is sixty.”",
                 stuck=_WB, tools=[BUN(6, 2)]),
            _s(["Build 62: 6 rods and 2 cubes.", "Put the word card “sixty” on the rods.", "Put the word card “two” on the cubes.", "Slide the cards together with a hyphen: sixty-two."], ["Draw a part-whole model: 62, 60 and 2.", "Write the word under each part: sixty, two.", "Check each word in the word bank."], "“6 tens is sixty. 2 ones is two. The number is sixty-two.”", [BUN(6, 2), PWT(62, [60, 2]), {"k": "hundred", "shade": [62]}], "Make number word cards for 1 to 9 and 10 to 90 to build any number."),
            best=[BUN(6, 2), PWT(62, [60, 2]), PV(62)], tools=(BUN(6, 2), PWT(62, [60, 2])),
            nopencil=dict(mode='tap', card='word', prompt='Point to the right word.', choices=['six-two', 'sixty-two', 'twenty-six'], answer='sixty-two',
                          correct_when='Points to or taps sixty-two: sixty-two', tool=BUN(6, 2)), at=2)
_NM = "Reteach the prerequisite: a 2-digit number has 2 digits. Build it with rods and cubes, then put a digit card on the rods and one on the cubes."
_R10 = "Reteach the prerequisite: count in 10s. Put a rod next to each full row and count the rods: 10, 20, 30."
fill_teacher(L, {
    "prereq": [("“Find 9 in the word bank. Copy the word.”", "Reteach the prerequisite: number words to 10. Match word cards to dot cards."),
               ("“Teens are one word. Say it with me: seventeen.”", "Reteach the prerequisite: teen words. Build 17 with 1 rod and 7 cubes and say “seventeen”."),
               ("“Count the rods in tens. Then the cubes.”", "Reteach the prerequisite: a rod is 10 cubes. Lay 10 cubes next to a rod.")],
    "ido": [(None, _WB), ("“Read the tens part. Read the ones part. Join them.”", _WB), ("“fifty is how many tens? eight is how many ones?”", _NM)],
    "wedo": [(None, None), ("“Write the number. Now write the tens word and the ones word.”", _WB), ("“30 is thirty. 9 is nine. Join them.”", _WB),
             ("“Count the full rows in 10s. Then count on.”", _R10), ("“What comes after 29? Is it twenty-ten?”", "Reteach the prerequisite: 10 ones make a new ten. Build 29, add 1 cube, swap 10 cubes for a rod: 30.")],
    "youdo": [(None, _WB), (None, _WB), (None, None), (None, _NM), (None, _R10), (None, _WB), (None, _NM), (None, _WB), (None, _WB)],
    "exit": [("“Read it yourself. Count the rows in 10s.”", _R10), ("“Read it yourself. Tens digit, then ones digit.”", _NM)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "write a number in words" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
