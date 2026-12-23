"""Grade 2 · Read and write numbers to 1,000 in words, numerals and expanded form.
Custom CCSS lesson #8 (2.NBT.A.3: read and write numbers to 1000 using base-ten numerals, number names and expanded
form). No White Rose step exists. Sources: the CCSS standard and its Essential Element from the site data,
EE.2.NBT.3 (identify numerals 1 to 30), used for the Tier 2 access notes. Pictures are our own: base-ten blocks and a
hundreds / tens / ones chart; word lines for number names."""
import svg
from lessons import _gd, lines, coins_svg, yes_no
from defs._cc_b1 import w4, pv_table, b10, tiles, rect, fr, frs, choices, vis, big, words, expanded

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
EXP = fr("{S} + {S} + {S}")
EXP2 = fr("{S} + {S}")
NUM = fr("{B}")
WORDS = lines(1)


def PV(n, show="hidden"):
    return {"k": "pvchart", "digits": n, "show": show}


BUN = lambda h, t, o: {"k": "pvchart", "digits": h * 100 + t * 10 + o, "show": "hidden"}
W4, WARM = w4([
    dict(q=f'Circle the time.{vis(svg.clock(7, 30))}{choices(["7 o’clock", "half past 7"])}', a="half past 7", slide="Circle the time: 7 o’clock or half past 7?", strand="Time", when="last term"),
    dict(q=f'Circle the shape cut into 2 <b>equal</b> parts.{vis(svg.side_by_side(tiles([(rect(0, 0, 1, 1), "blue"), (rect(1, 0, 1, 1), "blue")], cell=34), tiles([(rect(0, 0, 0.6, 1), "blue"), (rect(0.6, 0, 1.4, 1), "blue")], cell=34), gap=30))}',
         a="the first shape", slide="Circle the shape cut into 2 equal parts.", strand="Fractions", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([10, 10, 5]))}<p class="big"><span class="box sm"></span> dirhams</p>', a="25 dirhams", slide="10 dh, 10 dh and 5 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=big("56 − 23 = {B}"), a="33", slide="56 − 23 = ___", strand="Subtract", when="last term", calc=True),
])

L = dict(
    id="G2_Read_write_numbers_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "rod", "cube", "hundred"],
    grade="Grade 2",
    title="Read and write numbers to 1,000 in words, numerals and expanded form",
    ican="I can read and write numbers to 1,000 in numerals, words and expanded form.",
    ccss="2.NBT.A.3",
    wrm="Custom CCSS lesson · #8",
    warm_domains=["Time", "Fractions", "Money", "Subtract"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count. How many?{vis(svg.base10(3, 6, s=10))}{big("{B}")}', a="36", slide="3 tens and 6 ones. How many?"),
        dict(q=f'<p>How many tens are in 100?</p>{fr("{B} tens")}', a="10 tens", slide="100 = ___ tens"),
        dict(q=f'Write the number.{vis(pv_table(3, 4, 2, cw=80, hh=50, fs=30))}{big("{B}")}', a="342", slide="3 hundreds, 4 tens, 2 ones. Write the number."),
    ],
    intro=dict(
        vocab=[("numeral", "a number in digits: 345"), ("number word", "three hundred forty-five"), ("expanded form", "300 + 40 + 5")],
        svg=svg.side_by_side(b10(3, 4, 5, s=8), pv_table(3, 4, 5, cw=90, hh=56, fs=34), gap=30),
        rule="Read the hundreds first, then the tens and ones. A 0 means none: 405 = 400 + 5.",
        stem="___ hundreds, ___ tens and ___ ones is ___.",
    ),
    ido=[
        dict(prompt="1. Write the numeral. 2. Write it in expanded form.", svg=b10(2, 4, 6, s=8), work=NUM + EXP, a="246 · 200 + 40 + 6",
             notes="DO: Count the flats: 100, 200. The rods: 210, 220, 230, 240. The cubes: 241 ... 246. SAY: “2 hundreds, 4 tens and 6 ones is 246.” Then: “246 = 200 + 40 + 6.”"),
        dict(prompt="Write 317 in words.", svg=pv_table(3, 1, 7, cw=90, hh=56, fs=34), work=WORDS, a="three hundred seventeen",
             notes="THINK ALOUD: “3 hundreds: three hundred. 1 ten and 7 ones is a teen number: seventeen.” Write: three hundred seventeen. No “and”."),
        dict(prompt="1. Write the numeral. 2. Write it in expanded form.", svg=pv_table(5, 0, 8, cw=90, hh=56, fs=34), work=NUM + EXP2, a="508 · 500 + 8",
             notes="ASK: “How many tens?” (0.) SAY: “0 holds the tens place. In expanded form we skip it: 500 + 8.” Read it: five hundred eight."),
    ],
    wedo=[
        dict(prompt="Write the numeral for four hundred twenty-three.", svg=pv_table("four hundred", "twenty", "three", cw=190, hh=60, fs=28), work=NUM, a="423",   # picture option: each word in its place
             notes="Partners: A reads the words, B builds it with blocks. ASK: “How many hundreds? Tens? Ones?”"),
        dict(prompt="Write 762 in expanded form.", svg=b10(7, 6, 2, s=6), work=EXP, a="700 + 60 + 2",
             notes="ASK: “What is the 7 worth?” (700.) “The 6?” (60.) Point to each digit."),
        dict(prompt="Write the numeral for 600 + 5.", work=NUM, a="605",
             notes="ASK: “How many tens?” (0.) Write 0 in the tens place. Watch for 65."),
        dict(prompt="Circle the numeral for six hundred fifty.", work=choices([615, 650, 6050]), a="650",
             notes="ASK: “Fifty is 5 tens.” Check each choice: 615 is six hundred fifteen."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the numeral.", svg=pv_table(1, 5, 3, cw=90, hh=56, fs=34), work=NUM, a="153"),
        dict(stars=1, prompt="Write 482 in expanded form.", work=EXP, a="400 + 80 + 2"),
        dict(stars=1, prompt="Write the numeral for two hundred thirty-nine.", work=NUM, a="239"),
        dict(stars=2, prompt="Write 560 in words.", work=WORDS, a="five hundred sixty"),
        dict(stars=2, prompt="Write the numeral for 40 + 7 + 900.", work=NUM, a="947"),
        dict(stars=2, prompt="Write 805 in expanded form.", work=EXP2, a="800 + 5"),
        dict(stars=3, prompt="Khawla writes three hundred four as 3004. Is Khawla right? Circle Yes or No.", work=yes_no() + fr("three hundred four = {B}"), a="No. Three hundred four is 304."),
        dict(stars=3, prompt="Circle the 2 that are the same as 470.", work=choices(["400 + 70", "four hundred seven", "four hundred seventy", "4 + 7 + 0"]),
             a="400 + 70 and four hundred seventy"),
    ],
    exit=[
        dict(prompt="1. Write 359 in expanded form. 2. Write it in words.", work=EXP + WORDS, a="300 + 50 + 9 · three hundred fifty-nine"),
        dict(prompt="325 = 300 + 20 + 5. Complete.", work='<p class="frame">325 has</p>' + frs("{S} hundreds", "{S} tens", "{S} ones"),
             a="325 has 3 hundreds, 2 tens and 5 ones. 300 + 20 + 5 shows the same number."),
    ],
)
L["student_intro"] = "In this lesson we will read and write numbers to 1,000 in numerals, words and expanded form."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.NBT.A.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>One number, three ways: numeral (345), number word (three hundred forty-five) and expanded form (300 + 40 + 5): “___ hundreds, ___ tens and ___ ones is ___.”</p>
<div class="dnm"><b>Do not miss:</b> 0 holds a place (305, not 35). Teen words (seventeen) cover the tens and ones together. No “and” in the word name.</div>
<h4>Key model</h4><p>Base-ten blocks and a hundreds / tens / ones chart; a word card for each number word (one to nineteen, twenty to ninety, hundred).</p>
<h4>Avoid</h4><p>Comparing and ordering (next lesson). Numbers past 1,000.</p>
<h4>Standard and EE</h4><p>2.NBT.A.3. EE.2.NBT.3: identify numerals 1 to 30.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: time, fractions, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Tens and ones to 100.</li><li>100 = 10 tens.</li><li>Hundreds, tens and ones to a numeral.</li></ul>
<div class="dnm"><b>Gate:</b> if 2-digit place value is shaky (36 = 3 tens and 6 ones), build 2-digit numbers with rods and cubes first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numeral</b> = a number in digits: 345</li><li><b>number word</b> = three hundred forty-five</li><li><b>expanded form</b> = 300 + 40 + 5</li></ul>
<h4>Teacher words</h4><ul><li>“What is the 4 worth?”</li><li>“How many hundreds? Tens? Ones?”</li><li>“Is there a 0? It holds the place.”</li></ul>
<h4>Routine</h4><p>Build it, say it, write it three ways. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Blocks to numeral to expanded form.</li><li>Numeral to words, with a teen.</li><li>A 0 in the tens: numeral and expanded form.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 50080 for 500 + 80:</b> “3 places only: hundreds, tens, ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says a number word. B writes the numeral and the expanded form. Swap.</p>
<h4>Watch for</h4><ul><li><b>65 for 600 + 5:</b> “How many tens? Write 0.”</li><li><b>Fifteen for fifty:</b> stretch the ending: fif-TY is 5 tens.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base-ten blocks, a place value chart and word cards on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: numerals and expanded form. Leave word writing to the word cards (copy the words) if writing is slow.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>300 + 50 + 9 and three hundred fifty-nine. Shows: expanded form and words.</li><li>3 hundreds, 2 tens, 5 ones. Shows: explains expanded form with place value.</li></ul>
<h4>Show call</h4><p>Show “seven hundred twelve = 70012”. “Is it right? How do you know?” (No: 712, three digits.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ hundreds, ___ tens and ___ ones is ___.” “The ___ is worth ___.”</p><h4>Support</h4><p>Base-ten blocks, a place value chart, number word cards. EE access: read and match numerals 1 to 30 first.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: make 10 (8 + 2 + 5); fold a paper strip in half; count the coins in 10s then 5; subtract tens, then ones.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count tens and ones.", steps=["Count the rods in tens: 10, 20, 30.", "Count on the cubes: 31 ... 36.", "Write 36."], tools=[PV(36)],
        point="2-digit place value: a rod is 10 ones, so 3 rods and 6 cubes are 30 + 6 = 36.", say="“Tens first, then ones.”", ell="Frame: “3 tens and 6 ones is 36.”", tier2="EE access: read and match numerals to 30 first.",
        watch="Writing 9 (counts pieces). Response: “A rod is 10.”", stuck="Gate: build 2-digit numbers with rods and cubes first."),
    _gd(intro="In this problem we find how many tens make 100.", steps=["Count in tens to 100.", "Count the tens: 10."], tools=[{"k": "hundred", "end": 100, "multiples": 10}],
        point="A flat is 10 rods joined, so 100 = 10 tens.", say="“Count in tens to 100.”", ell="Choral count in tens.", tier2="Lay 10 rods on a flat.", watch="Writing 100. Response: “How many rods?”"),
    _gd(intro="In this problem we write the number from the chart.", steps=["Hundreds: 3.", "Tens: 4.", "Ones: 2.", "Write 342."], tools=[PV(342)],
        point="The column tells the value: 3 hundreds, 4 tens, 2 ones is 300 + 40 + 2 = 342.", say="“Read the chart from the left.”", ell="Frame: “3 hundreds, 4 tens, 2 ones is 342.”", tier2="Build it with blocks.", watch="Writing 243. Response: “Hundreds first.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: numeral, number word and expanded form.", point="One number, three ways.",
                       ell="Pre-teach 3 words: numeral, number word, expanded form. Hold up 3 cards for 345 and point as you name each.",
                       student="“___ hundreds, ___ tens and ___ ones is ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: read numerals 1 to 30 on cards; build each number with blocks before writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write a number from blocks.", steps=["Count the flats: 200.", "Count on the rods: 240.", "Count on the cubes: 246.", "Write 246 and 200 + 40 + 6."],
        tools=[PV(246)], point="Each block shows a place: 2 flats are 200, 4 rods are 40, 6 cubes are 6, so 246 = 200 + 40 + 6.", say="“Hundreds, then tens, then ones.”", student="“2 hundreds, 4 tens and 6 ones is 246.”",
        ell="Point to each block type as you name it.", tier2="Build it with real blocks.", watch="Writing 2 + 4 + 6. Response: “The 2 is worth 200.”"),
    _gd(intro="In this problem we write 317 in words.", steps=["3 hundreds: three hundred.", "17 is a teen: seventeen.", "Write: three hundred seventeen."], tools=[PV(317, "number")],
        point="Say the hundreds, then the last 2 digits: 17 is a teen number, so three hundred seventeen.", say="“1 ten and 7 ones is seventeen.”", student="“317 is three hundred seventeen.”", ell="Use word cards: three, hundred, seventeen.",
        tier2="Copy the words from word cards.", watch="Writing “three hundred ten seven”. Response: “Teens are one word: seventeen.”"),
    _gd(intro="In this problem the tens place is 0.", steps=["Hundreds: 5. Tens: 0. Ones: 8.", "Write 508.", "Expanded: 500 + 8."], tools=[PV(508)],
        point="0 holds the tens place: there are no tens, so 508 = 500 + 8 and we still write the 0 in the numeral.", say="“How many tens? 0.”", student="“508 is 500 + 8.”", ell="Frame: “There are 0 tens.”", tier2="Build it: no rods.",
        watch="Writing 58. Response: “Where are the hundreds? 3 places.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we write a numeral from words.", steps=["four hundred: 4 hundreds.", "twenty-three: 2 tens and 3 ones.", "Write 423."], tools=[PV(423)],
        point="The words name each place: four hundred = 4 hundreds, twenty-three = 2 tens 3 ones, so 423.", say="“How many hundreds? Tens? Ones?”", student="“Four hundred twenty-three is 423.”", ell="Read the words together.", tier2="Build it with blocks.",
        watch="Writing 40023. Response: “Only 3 places.”"),
    _gd(intro="In this problem we write 762 in expanded form.", steps=["7 is worth 700.", "6 is worth 60.", "2 is worth 2.", "Write 700 + 60 + 2."], tools=[PV(762)],
        point="Each digit is worth its place: 7 hundreds = 700, 6 tens = 60, 2 ones = 2.", say="“What is the 7 worth?”", student="“762 = 700 + 60 + 2.”", ell="Frame: “The 7 is worth 700.”", tier2="Use place value arrow cards.",
        watch="Writing 7 + 6 + 2. Response: “What is each digit worth?”"),
    _gd(intro="In this problem we write a numeral from 600 + 5.", steps=["6 hundreds.", "0 tens.", "5 ones: 605."], tools=[PV(605)],
        point="600 + 5 has no tens, so a 0 holds the tens place: 605, not 65.", say="“How many tens?”", student="“600 + 5 is 605.”", ell="Frame: “There are 0 tens.”", tier2="Put 605 in a place value chart.",
        watch="Writing 65. Response: “Write 0 in the tens place.”"),
    _gd(intro="In this problem we find six hundred fifty.", steps=["six hundred: 6.", "fifty: 5 tens, 0 ones.", "Circle 650."], tools=[PV(650)],
        point="Fifty is 5 tens, so the tens digit is 5: 650.", say="“Fifty is 5 tens.”", student="“Six hundred fifty is 650.”", ell="Stretch: fif-TY.", tier2="Forced choice: 615 or 650.", watch="Circling 615. Response: “615 is six hundred fifteen.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the numeral from the chart.", steps=["Read the hundreds, tens, ones.", "Write 153."], tools=[PV(153)],
        point="★ The chart columns give each digit its place: 1 hundred, 5 tens, 3 ones is 153.", tell="“Hundreds first.”", ell="Frame: “1 hundred, 5 tens, 3 ones is 153.”", tier2="Build it with blocks.", watch="Writing 351. Response: “Read from the left.”"),
    _gd(intro="In this problem we write 482 in expanded form.", steps=["4 is worth 400.", "8 is worth 80.", "Write 400 + 80 + 2."], tools=[PV(482)],
        point="★ Each digit is worth its place: 4 is 400, 8 is 80, 2 is 2.", tell="“What is each digit worth?”", ell="Frame: “The 8 is worth 80.”", tier2="Use arrow cards.", watch="Writing 4 + 8 + 2. Response: “The 4 is in the hundreds.”"),
    _gd(intro="In this problem we write a numeral from words.", steps=["two hundred: 2.", "thirty-nine: 3 tens, 9 ones.", "Write 239."], tools=[PV(239)],
        point="★ The words name each place: 2 hundreds, 3 tens, 9 ones is 239.", tell="“Read the words in parts.”", ell="Read aloud first.", tier2="Use word cards and blocks.", watch="Writing 20039. Response: “3 places only.”"),
    _gd(intro="In this problem we write 560 in words.", steps=["5 hundreds: five hundred.", "6 tens: sixty.", "0 ones: say nothing.", "Write: five hundred sixty."], tools=[PV(560, "number")],
        point="★★ We say the hundreds, then the tens; 0 ones is not said: five hundred sixty.", tell="“A 0 in the ones: we do not say it.”", ell="Give word cards: five, hundred, sixty.", tier2="Copy from word cards.",
        watch="Writing “five hundred six”. Response: “6 tens is sixty.”"),
    _gd(intro="In this problem the parts are in a new order.", steps=["Find the hundreds: 900.", "Tens: 40. Ones: 7.", "Write 947."], tools=[PV(947)],
        point="★★ Addition can be in any order; put each part in its place: 900 + 40 + 7 = 947.", tell="“Find the hundreds first.”", ell="Frame: “900 + 40 + 7 is 947.”", tier2="Sort the parts on arrow cards.",
        watch="Writing 479. Response: “Which part is hundreds?”"),
    _gd(intro="In this problem we write 805 in expanded form.", steps=["8 is worth 800.", "0 tens: skip.", "Write 800 + 5."], tools=[PV(805)],
        point="★★ 805 has 0 tens, so there is no tens part: 800 + 5.", tell="“We do not write + 0.”", ell="Frame: “There are 0 tens.”", tier2="Use arrow cards.", watch="Writing 800 + 50. Response: “The 5 is in the ones.”"),
    _gd(intro="In this problem Khawla writes 3004 for three hundred four.", steps=["Three hundred: 3 in the hundreds.", "No tens: 0.", "Four: 4 ones. 304.", "Circle No."], tools=[PV(304)],
        point="★★★ Three hundred four has 3 hundreds, 0 tens, 4 ones: 3 places, so 304, not 3004.", tell="“How many places does a hundreds number have?”", ell="Frame: “Khawla is wrong. It is 304.”", tier2="Build it with blocks.",
        watch="Circling Yes. Response: “3004 has 4 places. Too big.”", reveals="Writes numerals with 0 correctly. Skip if overloaded."),
    _gd(intro="In this problem we find 2 ways to show 470.", steps=["470 = 400 + 70.", "Say it: four hundred seventy.", "Circle those 2."], tools=[PV(470)],
        point="★★★ The same number can be written in different forms: 470 = 400 + 70 = four hundred seventy.", tell="“Check what each digit is worth.”", ell="Read each choice aloud.", tier2="Build 470 with blocks.",
        watch="Circling four hundred seven. Response: “Seventy is 7 tens.”", reveals="Links all three forms. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 359 two ways.", steps=["Expanded: 300 + 50 + 9.", "Words: three hundred fifty-nine."], tools=[PV(359)],
        point="Expanded form shows what each digit is worth; the words say the same number: three hundred fifty-nine.", reveals="300 + 50 + 9; three hundred fifty-nine.", ell="Read the prompt aloud.", tier2="Allow word cards.", watch="3 + 5 + 9. Note it for tomorrow."),
    _gd(intro="In this problem we explain why 325 = 300 + 20 + 5.", steps=["Find the hundreds, tens and ones in 325.", "Write 3, 2 and 5.", "Read: 3 hundreds is 300, 2 tens is 20."], tools=[PV(325)],
        point="325 has 3 hundreds, 2 tens and 5 ones, and 3 hundreds is 300, 2 tens is 20, 5 ones is 5, so 300 + 20 + 5 is the same number.", reveals="3, 2, 5: explains expanded form with place value.", ell="Read the prompt and the frame aloud.", tier2="Allow blocks and a place value chart.", watch="Writing 300, 20, 5 in the boxes. Note it: “How many hundreds?”"),
]): p["guide"] = g

# ---------- CCSS test gap (G2 NBT test Q12): Explain why 325 = 300 + 20 + 5, with a sentence frame (branch tgaps) ----------
from defs._tgaps import exit_swap
exit_swap(L, dict(wide=True, prompt="325 = 300 + 20 + 5. Complete the sentences.",
    work=frs("325 has {S} hundreds, {S} tens and {S} ones.", "3 hundreds = {S}. 2 tens = {S}. 5 ones = {S}."),
    a="325 has 3 hundreds, 2 tens and 5 ones. 3 hundreds = 300. 2 tens = 20. 5 ones = 5.",
    guide=_gd(intro="In this problem we explain expanded form in words: 325 = 300 + 20 + 5.",
        steps=["Name each digit's place: 3 hundreds, 2 tens, 5 ones.", "Write the value of each part: 300, 20, 5.",
               "The parts add back to 325, so both show the same number."],
        tools=[PV(325, "digits"), {"k": "flat"}],
        point="Expanded form shows the value of each digit. The 3 is worth 300 because it is in the hundreds place.",
        reveals="3, 2, 5 then 300, 20, 5. Students who write 3, 2, 5 in the second line see digits, not values: build 325 with blocks tomorrow.",
        ell="Read the frame aloud first. Point to each digit in a place value chart.", tier2="Read aloud; allow base 10 blocks.",
        watch="Writing 3 for “3 hundreds =”. Note it for tomorrow.")))
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, PV, PWM, MONEY, CLK, COL, FB, HUND

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    h, r = divmod(n, 100)
    out = [f"{_ONES[h]} hundred"] if h else []
    if r >= 20: out.append(_TENS[r // 10] + (f"-{_ONES[r % 10]}" if r % 10 else ""))
    elif r: out.append(_ONES[r])
    return " ".join(out)


def _parts(n):
    h, t, o = n // 100 * 100, n // 10 % 10 * 10, n % 10
    return [x for x in (h, t, o) if x]


def _exp(n):
    ps = _parts(n)
    return S([f"Build {n} with base 10 on a place value chart.", f"Count each column: {n // 100} hundreds, {n // 10 % 10} tens, {n % 10} ones.",
              f"Write what each column is worth: {' + '.join(map(str, ps))}."],
             [f"Draw a part-whole model: {n} in the middle, the parts {', '.join(map(str, ps))} round it."], "“Each digit is worth its place.”",
             [PV(n, show="hidden"), PWM(n, ps)])


def _num(n, said):
    zero = " Write 0 for an empty column." if 0 in (n // 10 % 10, n % 10) else ""
    return S([f"Say {said} slowly. Build each part with base 10.", f"Put the pieces on a place value chart.{zero}", f"Read the digits: {n}."],
             ["Draw the H T O chart. Write a digit in each column."], "“Hundreds, then tens, then ones.”", [PV(n, show="hidden")])


def _wrd(n):
    return S([f"Build {n} with base 10.", f"Say the hundreds: {words(n // 100 * 100)}.", f"Then say the rest: {words(n % 100)}."],
             [f"Write {n} in a place value chart. Under it write the words for each part."], f"“{words(n)}.”", [PV(n, show="number")])


sup(L, {
    "prereq": [
        S(["Count the rods in 10s, then the cubes in 1s: 10, 20, 30, 31 ... 36."], ["Draw 3 sticks and 6 dots. Count: 36."], "“Tens first, then ones.”",
          [BUN(36), PV(36, show="hidden")]),
        S(["Lay 10 rods on a hundred flat. They cover it exactly."], ["Draw a 100 square. Shade each row of 10. Count the rows: 10."], "“10 tens make 100.”",
          [HUND(multiples=10), BUN(100)]),
        _num(342, "3 hundreds, 4 tens and 2 ones"),
    ],
    "ido": [_exp(246), _wrd(317), _exp(508)],
    "wedo": [_num(423, "four hundred twenty-three"), _exp(762), _num(605, "600 + 5"),
             S(["Build each number with base 10: 615, 650, 6,050.", "Which one has 6 hundreds and 5 tens? 650."], ["Draw each one in a place value chart."],
               "“Six hundred fifty: 6 hundreds, 5 tens, 0 ones.”", [PV(650, show="hidden")])],
    "youdo": [S(["Build the chart with base 10: 1 hundred, 5 tens, 3 ones.", "Read the digits from the left: 153."], ["Write a digit under each column: H 1, T 5, O 3."],
                "“1 hundred, 5 tens and 3 ones is 153.”", [PV(153, show="hidden")]),_exp(482), _num(239, "two hundred thirty-nine"), _wrd(560), _num(947, "900 + 40 + 7"), _exp(805),
              _exp(325),
              S(["Build three hundred four: 3 flats and 4 cubes.", "The tens column is empty: write 0. 304."], ["Draw H T O. Write 3, 0, 4.", "3004 has 4 digits: too many."],
                "“304 has 3 hundreds, 0 tens, 4 ones.”", [PV(304, show="hidden")]),
              S(["Build 470 with base 10: 4 flats, 7 rods.", "Match each card to the build. 400 + 70 and four hundred seventy match."], ["Draw 470 in a place value chart."],
                "“470 is 4 hundreds and 7 tens.”", [PV(470, show="hidden"), PWM(470, [400, 70])])],
    "exit": [_exp(325), _exp(359)],
})

warm(L, [
    W("In this box we read the time.", ["The long hand points to 6: half past.", "The short hand is past 7.", "Half past 7."],
      "When the long hand points to 6, it is half past.", "Frame: “It is half past ___.”", "Use a real clock.",
      "Saying half past 8. Response: “The short hand has just passed 7.”", [CLK("7:30", digital=False, hands=True)],
      S(["Set a toy clock to 7 o’clock.", "Move the long hand half way around, to 6."], ["Draw a clock. Shade the half from 12 to 6."],
        "“Half way around is half past.”", [CLK("7:30", digital=False, hands=True)])),
    W("In this box we find 2 equal parts.", ["Look at each shape.", "Are the 2 parts the same size?", "Circle the equal one."],
      "Halves are 2 equal parts.", "Frame: “The parts are equal. It shows halves.”", "Fold a paper square in half. Check the parts match.",
      "Circling 2 parts that are not equal. Response: “Fold it. Do the parts match?”", [FB(2, 1)],
      S(["Fold a paper shape. Lay one part on the other.", "They match: 2 equal parts."], ["Draw a line down the middle. Check both sides are the same."],
        "“Equal parts match exactly.”", [FB(2, 1)])),
    W("In this box we count the money.", ["Start with the 10s: 10, 20.", "Count on 5: 25.", "Write 25 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 3 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[10, 10, 5])],
      S(["Lay out 10, 10 and 5 dh.", "Count on: 10, 20, 25."], ["Draw the coins. Jump on a number line: 10, 20, 25."], "“Big coins first. Count on.”",
        [MONEY(coins=[10, 10, 5]), NL(0, 30, 5, marks=[10, 20, 25])])),
    W("In this box we subtract 23 from 56.", ["Ones: 6 − 3 = 3.", "Tens: 5 − 2 = 3.", "Write 33."],
      "Subtract the ones, then the tens.", "Frame: “5 tens take away 2 tens is 3 tens.”", "Build 56 with base 10. Take away 23.",
      "Writing 79 (added). Response: “The sign is minus. Take away.”", [COL("-", 56, 23)],
      S(["Build 56. Take away 2 rods and 3 cubes.", "Count what is left: 33."], ["Draw 5 sticks and 6 dots. Cross out 2 sticks and 3 dots."],
        "“Take away the ones, then the tens.”", [BUN(56), COL("-", 56, 23)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first, then the place value chart, then arrow cards.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "clock", "time": "7:30", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "coins", "coins": [10, 10, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25]}, {"k": "pvchart", "digits": 10}],
        [{"k": "column", "op": "-", "a": 56, "b": 23}, {"k": "bundles", "tens": 5, "ones": 6}, {"k": "base10", "a": 56, "b": 23, "op": "-"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 36, "op": "show"}, {"k": "pvchart", "digits": 36, "show": "hidden"}, {"k": "arrowcards", "n": 36, "split": True}],
        [{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342, "show": "hidden"}, {"k": "arrowcards", "n": 342, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 246, "op": "show"}, {"k": "pvchart", "digits": 246, "show": "hidden"}, {"k": "arrowcards", "n": 246, "split": True}],
        [{"k": "base10", "a": 317, "op": "show"}, {"k": "pvchart", "digits": 317, "show": "number"}, {"k": "arrowcards", "n": 317, "split": True}],
        [{"k": "base10", "a": 508, "op": "show"}, {"k": "pvchart", "digits": 508, "show": "hidden"}, {"k": "arrowcards", "n": 508, "split": True}],
    ],
    "wedo": [
        [{"k": "base10", "a": 423, "op": "show"}, {"k": "pvchart", "digits": 423, "show": "hidden"}, {"k": "arrowcards", "n": 423, "split": True}],
        [{"k": "base10", "a": 762, "op": "show"}, {"k": "pvchart", "digits": 762, "show": "hidden"}, {"k": "arrowcards", "n": 762, "split": True}],
        [{"k": "base10", "a": 600, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 605, "show": "hidden"}, {"k": "arrowcards", "n": 605, "split": True}],
        [{"k": "base10", "a": 650, "op": "show"}, {"k": "pvchart", "digits": 650, "show": "hidden"}, {"k": "arrowcards", "n": 650, "split": True}],
    ],
    "youdo": [
        [{"k": "base10", "a": 153, "op": "show"}, {"k": "pvchart", "digits": 153, "show": "hidden"}, {"k": "arrowcards", "n": 153, "split": True}],
        [{"k": "base10", "a": 482, "op": "show"}, {"k": "pvchart", "digits": 482, "show": "hidden"}, {"k": "arrowcards", "n": 482, "split": True}],
        [{"k": "base10", "a": 239, "op": "show"}, {"k": "pvchart", "digits": 239, "show": "hidden"}, {"k": "arrowcards", "n": 239, "split": True}],
        [{"k": "base10", "a": 560, "op": "show"}, {"k": "pvchart", "digits": 560, "show": "number"}, {"k": "arrowcards", "n": 560, "split": True}],
        [{"k": "base10", "a": 947, "op": "show"}, {"k": "pvchart", "digits": 947, "show": "hidden"}, {"k": "arrowcards", "n": 947, "split": True}],
        [{"k": "base10", "a": 805, "op": "show"}, {"k": "pvchart", "digits": 805, "show": "hidden"}, {"k": "arrowcards", "n": 805, "split": True}],
        [{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325, "show": "hidden"}, {"k": "arrowcards", "n": 325, "split": True}],
        [{"k": "base10", "a": 304, "op": "show"}, {"k": "pvchart", "digits": 304, "show": "hidden"}, {"k": "arrowcards", "n": 304, "split": True}],
        [{"k": "base10", "a": 470, "op": "show"}, {"k": "pvchart", "digits": 470, "show": "hidden"}, {"k": "arrowcards", "n": 470, "split": True}],
    ],
    "exit": [
        [{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325, "show": "digits"}, {"k": "arrowcards", "n": 325, "split": True}],
        [{"k": "base10", "a": 359, "op": "show"}, {"k": "pvchart", "digits": 359, "show": "hidden"}, {"k": "arrowcards", "n": 359, "split": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "clock", "time": "7:30", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "coins", "coins": [10, 10, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25]}),
        ([{"k": "base10", "a": 56, "b": 23, "op": "-"}, {"k": "pvchart", "digits": 56}], {"k": "bundles", "tens": 5, "ones": 6}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 36, "op": "show"}, {"k": "pvchart", "digits": 36}], {"k": "bundles", "tens": 3, "ones": 6}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "hundred", "end": 100, "multiples": 10}),
        ([{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342}], {"k": "pvchart", "digits": 342, "show": "hidden"}),
    ],
    "ido": [
        ([{"k": "base10", "a": 246, "op": "show"}, {"k": "pvchart", "digits": 246}], {"k": "partwhole", "whole": 246, "parts": [200, 40, 6]}),
        ([{"k": "base10", "a": 317, "op": "show"}, {"k": "pvchart", "digits": 317}], {"k": "pvchart", "digits": 317, "show": "number"}),
        ([{"k": "base10", "a": 508, "op": "show"}, {"k": "pvchart", "digits": 508}], {"k": "partwhole", "whole": 508, "parts": [500, 8]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 423, "op": "show"}, {"k": "pvchart", "digits": 423}], {"k": "pvchart", "digits": 423, "show": "hidden"}),
        ([{"k": "base10", "a": 762, "op": "show"}, {"k": "pvchart", "digits": 762}], {"k": "partwhole", "whole": 762, "parts": [700, 60, 2]}),
        ([{"k": "base10", "a": 600, "b": 5, "op": "+"}, {"k": "pvchart", "digits": 600}], {"k": "pvchart", "digits": 605, "show": "hidden"}),
        ([{"k": "base10", "a": 650, "op": "show"}, {"k": "pvchart", "digits": 650}], {"k": "pvchart", "digits": 650, "show": "hidden"}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 153, "op": "show"}, {"k": "pvchart", "digits": 153}], {"k": "pvchart", "digits": 153, "show": "hidden"}),
        ([{"k": "base10", "a": 482, "op": "show"}, {"k": "pvchart", "digits": 482}], {"k": "partwhole", "whole": 482, "parts": [400, 80, 2]}),
        ([{"k": "base10", "a": 239, "op": "show"}, {"k": "pvchart", "digits": 239}], {"k": "pvchart", "digits": 239, "show": "hidden"}),
        ([{"k": "base10", "a": 560, "op": "show"}, {"k": "pvchart", "digits": 560}], {"k": "pvchart", "digits": 560, "show": "number"}),
        ([{"k": "base10", "a": 947, "op": "show"}, {"k": "pvchart", "digits": 947}], {"k": "pvchart", "digits": 947, "show": "hidden"}),
        ([{"k": "base10", "a": 805, "op": "show"}, {"k": "pvchart", "digits": 805}], {"k": "partwhole", "whole": 805, "parts": [800, 5]}),
        ([{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325}], {"k": "partwhole", "whole": 325, "parts": [300, 20, 5]}),
        ([{"k": "base10", "a": 304, "op": "show"}, {"k": "pvchart", "digits": 304}], {"k": "pvchart", "digits": 304, "show": "hidden"}),
        ([{"k": "base10", "a": 470, "op": "show"}, {"k": "pvchart", "digits": 470}], {"k": "pvchart", "digits": 470, "show": "hidden"}),
    ],
    "exit": [
        ([{"k": "base10", "a": 325, "op": "show"}, {"k": "pvchart", "digits": 325}], {"k": "partwhole", "whole": 325, "parts": [300, 20, 5]}),
        ([{"k": "base10", "a": 359, "op": "show"}, {"k": "pvchart", "digits": 359}], {"k": "partwhole", "whole": 359, "parts": [300, 50, 9]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='word', prompt="Show the card: 7 o'clock or half past 7?", choices=["7 o'clock", 'half past 7'], answer='half past 7', correct_when='Shows half past 7: half past 7', tool={'k': 'clock', 'time': '7:30', 'digital': False, 'hands': True}),
        dict(mode='point', prompt='Point to the shape cut into 2 equal parts.', correct_when='Points to the first shape', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['15 dirhams', '25 dirhams', '35 dirhams'], answer='25 dirhams', correct_when='Points to or taps 25 dirhams: 25 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 − 23 with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 (the number cards): 33', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show how many How many with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'base10', 'a': 36, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 tens (fingers or the 10 card): 10 tens', tool={'k': 'base10', 'a': 100, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[341, 342, 343], answer=342, correct_when='Shows 342 (number cards, arrow cards or base ten): 342', tool={'k': 'base10', 'a': 342, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[245, 246, 247], answer=246, correct_when='Shows 246 (number cards, arrow cards or base ten): 246 · 200 + 40 + 6', tool={'k': 'base10', 'a': 246, 'op': 'show'}),
        dict(mode='say', prompt='Say the number in words.', frame='It is ___.', correct_when='Says it: three hundred seventeen', tool={'k': 'base10', 'a': 317, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[507, 508, 509], answer=508, correct_when='Shows 508 (number cards, arrow cards or base ten): 508 · 500 + 8', tool={'k': 'base10', 'a': 508, 'op': 'show'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[422, 423, 424], answer=423, correct_when='Shows 423 (number cards, arrow cards or base ten): 423', tool={'k': 'base10', 'a': 423, 'op': 'show'}),
        dict(mode='say', prompt='Tell me your answer.', frame='762 = 700 + 60 + ___.', correct_when='Says it (or points while the adult says it): 700 + 60 + 2', tool={'k': 'base10', 'a': 762, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 600 + 5 with your number cards.', choices=[604, 605, 606], answer=605, correct_when='Shows 605 (number cards, arrow cards or base ten): 605', tool={'k': 'base10', 'a': 600, 'b': 5, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 (number cards, arrow cards or base ten): 650', tool={'k': 'base10', 'a': 650, 'op': 'show'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[152, 153, 154], answer=153, correct_when='Shows 153 (number cards, arrow cards or base ten): 153', tool={'k': 'base10', 'a': 153, 'op': 'show'}),
        dict(mode='say', prompt='Tell me your answer.', frame='400 + 80 + ___.', correct_when='Says it (or points while the adult says it): 400 + 80 + 2', tool={'k': 'base10', 'a': 482, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[238, 239, 240], answer=239, correct_when='Shows 239 (number cards, arrow cards or base ten): 239', tool={'k': 'base10', 'a': 239, 'op': 'show'}),
        dict(mode='say', prompt='Say the number in words.', frame='It is ___.', correct_when='Says it: five hundred sixty', tool={'k': 'base10', 'a': 560, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 7 + 900 with your number cards.', choices=[946, 947, 948], answer=947, correct_when='Shows 947 (number cards, arrow cards or base ten): 947', tool={'k': 'base10', 'a': 947, 'op': 'show'}),
        dict(mode='say', prompt='Tell me your answer.', frame='800 + ___.', correct_when='Says it (or points while the adult says it): 800 + 5', tool={'k': 'base10', 'a': 805, 'op': 'show'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 325 has 3 hundreds, 2 tens and 5 ones. 300 + 20 + 5 shows the same number.', tool={'k': 'base10', 'a': 325, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Three hundred four is 304.', tool={'k': 'base10', 'a': 304, 'op': 'show'}),
        dict(mode='point', prompt='Point to the 2 that are the same as 470.', correct_when='Points to 400 + 70 and four hundred seventy', tool={'k': 'base10', 'a': 470, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 325 has 3 hundreds, 2 tens and 5 ones. 3 hundreds = 300. 2 tens = 20. 5 ones = 5.', tool={'k': 'base10', 'a': 325, 'op': 'show'}),
        dict(mode='say', prompt='Say the number in words.', frame='It is ___.', correct_when='Says it: 300 + 50 + 9 · three hundred fifty-nine', tool={'k': 'base10', 'a': 359, 'op': 'show'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type, one question): the hundreds and tens parts are written; students finish the ones
add_problem(L, "wedo", dict(prompt="Write 351 in expanded form.", svg=b10(3, 5, 1, s=7), work=fr("351 = 300 + 50 + {S}"), a="300 + 50 + 1",
                            notes="Partly worked: the hundreds and tens parts are done. Students finish the ones part."),
            dict(intro="In this problem we finish the last step.", point="351 = 300 + 50 + 1. The hundreds and tens parts are done; the 1 is worth 1.",
                 steps=["Read the parts that are done: 300 and 50.", "Point to the cube: 1 one.", "Students write 1."],
                 say="“300 and 50 are done. What is the 1 worth? Write the last part.”", student="“351 = 300 + 50 + 1.”",
                 ell="Frame: “The 1 is worth ___.”", tier2="Build 351 with blocks first.", watch="Writing 100 or 10. Response: “Which place is the 1 in?”",
                 stuck="Reteach the prerequisite: the value of each digit. Put 351 on a place value chart and say each value.", tools=[PV(351)]),
            dict(concrete=["Build 351 with blocks: 3 flats, 5 rods, 1 cube.", "Say each value: 300, 50, 1."], visual=["Draw H T O. Write 3, 5, 1.", "Write 300 + 50 + 1."],
                 say="“Each digit has a value.”", tools=[PV(351, "digits")]),
            best=[{"k": "base10", "a": 351, "op": "show"}, PV(351, "digits")],
            tools=({"k": "base10", "a": 351, "op": "show"}, PV(351, "digits")),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show the last part on your fingers or a card.', choices=[0, 1, 10], answer=1, correct_when='Shows 1: 351 = 300 + 50 + 1', tool={'k': 'base10', 'a': 351, 'op': 'show'}),
            at=0)
# decision 7: 3 ★ problems of one type (write the numeral from the chart) before switching
for _n, _at in ((406, 1), (271, 2)):
    _h, _t, _o = _n // 100, _n // 10 % 10, _n % 10
    add_problem(L, "youdo", dict(stars=1, prompt="Write the numeral.", svg=pv_table(_h, _t, _o, cw=90, hh=56, fs=34), work=NUM, a=str(_n)),
                dict(intro="In this problem we write the numeral from the chart.", steps=[f"Hundreds: {_h}.", f"Tens: {_t}.", f"Ones: {_o}.", f"Write {_n}."],
                     point="Write the digits in order: hundreds, tens, ones." + (" 0 holds the tens place." if _t == 0 else ""),
                     tell="“Hundreds first, then tens, then ones.”", ell=f"Frame: “The numeral is ___.”", tier2="Build it with blocks.",
                     watch=f"Writing {_h}{_o}." if _t == 0 else f"Writing {_o}{_t}{_h}. Response: “Hundreds first.”",
                     stuck="Reteach the prerequisite: the order of the places. Put digit cards on an H T O chart and read them.", tools=[PV(_n)]),
                dict(concrete=[f"Build {_n} with blocks: {_h} flats, {_t} rods, {_o} cubes."], visual=["Read the chart: hundreds, tens, ones."], say="“Hundreds, tens, ones.”", tools=[PV(_n, "digits")]),
                best=[PV(_n, "digits"), {"k": "base10", "a": _n, "op": "show"}],
                tools=({"k": "base10", "a": _n, "op": "show"}, PV(_n, "digits")),
                nopencil=dict(mode='tap', card='number', prompt='Point to the right number.', choices=sorted({_n, _o * 100 + _t * 10 + _h, _h * 10 + _o if _t == 0 else _t * 100 + _h * 10 + _o}), answer=_n, correct_when=f'Points to or taps {_n}: {_n}', tool={'k': 'base10', 'a': _n, 'op': 'show'}),
                at=_at)
_V = "Reteach the prerequisite: the value of each digit. Build the number with blocks and say each value."
_W = "Reteach the prerequisite: number words. Read word cards: one to nineteen, twenty to ninety, hundred."
_Z = "Reteach the prerequisite: 0 holds a place. Build the number: an empty column is 0."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: 10 tens make 100. Lay 10 rods on a flat."), (None, "Reteach the prerequisite: the order of the places. Put digit cards on an H T O chart.")],
    "ido": [(None, _V), (None, _W), (None, _Z)],
    "wedo": [(None, None), (None, _W), (None, _V), (None, _Z), (None, _W)],
    "youdo": [(None, _V), (None, _Z), (None, _V), (None, _V), (None, _W), (None, _W), (None, _V), (None, _Z), (None, _V), (None, _Z), (None, _V)],
    "exit": [("“Read it yourself. Say each value.”", _V), ("“Read it yourself.”", _V)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the numeral" problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
