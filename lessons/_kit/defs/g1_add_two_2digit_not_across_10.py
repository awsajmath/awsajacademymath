"""G1 · Add two 2-digit numbers (not across a 10).
Sources: WRM Y2 Autumn Block 2 Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 set out in a Tens / Ones
chart (rods in the tens, cubes in rows of 5 in the ones), packs of 10 for the word problems."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, digit_chart, draw_box, place, ns, eq, named, pick_pair, fit
from defs._cc_b1 import w4
from defs._yb14 import intros, curly

W4, WARM = w4([
    dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'How many? Count the tens, then the ones.<div class="vis">{svg.base10(5, 3)}</div><p class="big">{SBOX}</p>', a="53",
         slide="5 tens and 3 ones. How many?", strand="Place value", when="last week"),
    dict(q=f'Circle the <b>greater</b> number.<div class="vis">{svg.side_by_side(svg.base10(4, 7), svg.base10(7, 4), gap=40)}</div>{choices([47, 74])}', a="74",
         slide="Circle the greater number: 47 or 74.", strand="Compare", when="last month"),
    dict(q='<p class="big">16 − 9 =</p>', a="7", slide="16 − 9 = ___", strand="Subtract", when="last term", calc=True),
])

def _packs_fit(tens, ones, loose="stick", per_row=5):
    """Like svg.packs, but all loose ones sit in ONE row beside the last row of packs, so 6 to 9 ones are never cut off."""
    W, H, g = 40, 46, 10
    rows = (tens + per_row - 1) // per_row if tens else 1
    body = ""
    for t in range(tens):
        x, y = 4 + (t % per_row) * (W + g), 4 + (t // per_row) * (H + g)
        body += (f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="4" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+W/2}" y="{y+H/2+8}" font-family="Andika, sans-serif" font-weight="700" font-size="21" text-anchor="middle">10</text>')
    lx = 4 + min(tens, per_row) * (W + g) + 6 if tens else 4
    ly = 4 + (rows - 1) * (H + g)
    step = 16 if loose == "stick" else 18
    for o in range(ones):
        x = lx + o * step
        if loose == "stick":
            body += f'<rect x="{x}" y="{ly+4}" width="7" height="38" rx="2" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<circle cx="{x+6}" cy="{ly+26}" r="6.5" fill="white" stroke="#222" stroke-width="1.8"/>'
    w = max(lx + ones * step + 4, 4 + min(tens, per_row) * (W + g))
    return svg._svg(w, rows * (H + g) + 2, body)


L = dict(
    id="G1_Add_two_2digit_not_across_10", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "numberline", "hundred"],
    grade="Grade 1",
    title="Add two 2-digit numbers (not across a 10)",
    ican="I can add two 2-digit numbers: ones with ones, tens with tens.",
    ccss="1.NBT.C.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 15",
    warm_domains=["Time", "Data", "Length", "Shapes"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Write the tens and ones.<p class="frame">42 = {SBOX} tens {SBOX} ones</p>', a="4 tens 2 ones", slide="42 = ___ tens ___ ones"),
        dict(q=f'Add the tens.<p class="big">3 tens + 4 tens</p><p class="frame">= {SBOX} tens</p>', a="7 tens", slide="3 tens + 4 tens = ___ tens"),
        dict(q=f'Add 3 tens.<p class="big">42 + 30</p><p class="frame">= {SBOX}</p>', a="72", slide="42 + 30 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("tens", "a rod is worth 10"), ("ones", "single cubes"), ("altogether", "the total when we add")],
        svg=to_chart([(3, 4), (2, 5)]),
        rule="Add the ones to the ones. Add the tens to the tens. Then put them together.",
        stem="___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Use base 10. Work out 34 + 25.", svg=fit(to_chart([(3, 4), (2, 5)]), 300),
             work=place("+", "ones") + place("+", "tens") + ns("+", 34, 25), a="4 + 5 = 9 ones · 3 + 2 = 5 tens · 34 + 25 = 59",
             notes="DO: Build 34 and 25 in the Tens / Ones chart. SAY: 'Ones first. 4 ones + 5 ones = 9 ones.' Point to the cubes. 'Now the tens. 3 tens + 2 tens = 5 tens.' Point to the rods. '5 tens and 9 ones is 59. So 34 + 25 = 59.'"),
        dict(prompt="Bilal says 21 + 46 = 58. Is Bilal correct?", svg=fit(to_chart([(2, 1), (4, 6)]), 380), work=choices(["Yes", "No"]) + ns("+", 21, 46), a="No. 21 + 46 = 67",
             notes="SAY: 'Bilal's base 10 was not in order, so Bilal counted wrong.' Set it out in the chart: '1 one + 6 ones = 7 ones. 2 tens + 4 tens = 6 tens. 67.' ASK: 'Why does setting out the base 10 help?'"),
    ],
    wedo=[
        dict(prompt="Use base 10. Work out 41 + 35.", svg=fit(to_chart([(4, 1), (3, 5)]), 300), work=ns("+", 41, 35),
             a="6 ones · 7 tens · 41 + 35 = 76",
             notes="ASK: 'Which do we add first?' (the ones). Partners say the ones sentence, then the tens sentence, then the whole number sentence."),
        dict(prompt="Omar has 46 pencils. Ali has 23. How many pencils altogether?", svg=named([("Omar", _packs_fit(4, 6)), ("Ali", _packs_fit(2, 3))]),
             work=ns("+", 46, 23), a="46 + 23 = 69 pencils",
             notes="ASK: 'How many packs of 10 altogether? How many single pencils?' (6 tens, 9 ones). SAY: '6 tens and 9 ones is 69.'"),
        dict(prompt="Work out the whole. Does the order matter?", svg=svg.part_whole(None, [11, 36]),
             work=ns("+", 11, 36) + ns("+", 36, 11), a="47 · 47. The order does not matter.",
             notes="SAY: 'Yousef started with 11 and added 36. Huda started with 36 and added 11.' Work out both. ASK: 'Which way do you prefer? Why?' (start with the larger number)."),
        dict(prompt="Mariam has 12 marbles. Khalid has 13 more than Mariam. How many does Khalid have? How many altogether?",
             svg=fit(named([("Mariam", svg.packs(1, 2, "ball")), ("Khalid: 13 more", svg.packs(1, 3, "ball"))], lw=180), 300),
             work=eq("Khalid: 12 + 13 = {B}") + eq("Altogether: 12 + {B} = {B}"), a="Khalid has 25 · altogether 12 + 25 = 37",
             notes="ASK: 'Does Khalid have 13?' (no, 13 MORE than Mariam). Work out Khalid first: 12 + 13 = 25. Then altogether: 12 + 25 = 37. Joud said 25 altogether: that is only Khalid."),
    ],
    youdo=[
        dict(stars=1, prompt="Use base 10. Work out 32 + 15.", svg=to_chart([(3, 2), (1, 5)]), work=ns("+", 32, 15), a="32 + 15 = 47"),
        dict(stars=1, prompt="Add.", work=eq("21 + 13 = {B}") + eq("17 + 32 = {B}"), a="34 · 49"),
        dict(stars=2, calc=False, prompt="Hamad has 11 stickers. Noor has 14 more than Hamad. How many does Noor have? How many altogether?",
             work=eq("Noor: 11 + 14 = {B}") + eq("Altogether: 11 + {B} = {B}"), a="Noor has 25 · altogether 36"),
        dict(stars=2, prompt="Draw the missing base 10. Complete.", svg=svg.side_by_side(to_chart([(3, 4)], s=11), draw_box(230, 150)),
             work=eq("34 + {B} = 76"), a="42 (4 tens and 2 ones)"),
        dict(stars=2, prompt="Amna says 31 + 14 = 54. Is Amna correct?", svg=to_chart([(3, 1), (1, 4)]), work=choices(["Yes", "No"]) + ns("+", 31, 14), a="No. 31 + 14 = 45"),
        dict(stars=3, prompt="Find the missing digits.", work=eq("{S}2 + {S}3 = 65"),
             a="Any tens that make 6: 12 + 53, 22 + 43, 32 + 33, 42 + 23, 52 + 13"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 43 + 25. Add the ones, then the tens.",
             work=ns("+", 43, 25), a="8 ones · 6 tens · 43 + 25 = 68"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 15 · Add two 2-digit numbers (not across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1BDZQHsdJnxRFijZHjfyvy0qjKBZlDxT7/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add two 2-digit numbers, add the ones to the ones and the tens to the tens, then put them together: “___ ones + ___ ones = ___ ones; ___ tens + ___ tens = ___ tens; so ___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> like with like. Ones with ones, tens with tens, then recombine. In this step the ones stay under 10, so there is no exchange.</div>
<h4>Key model</h4><p>Base 10 set out in a Tens / Ones chart.</p>
<h4>Avoid</h4><p>The column method with carrying, and any example where the ones make 10 or more. That is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Spaced review: addition facts, tens and ones (last week), compare numbers (last month), subtraction facts (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart: 42 is 4 tens and 2 ones.</li><li>Add tens: 3 tens + 4 tens = 7 tens.</li><li>Add a multiple of 10: 42 + 30 = 72.</li></ul>
<div class="dnm"><b>Gate:</b> if adding tens to tens (3 tens + 4 tens, 30 + 40) is shaky, stop and run the instructional assistant pre-teach first: make 42, then add 3 tens to get 72.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = a rod worth ten</li><li><b>ones</b> = single cubes</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Add the ones to the ones. How many ones altogether?”</li><li>“Now add the tens to the tens. How many tens?”</li><li>“So how many tens and how many ones? What is the whole?”</li><li>“Does the order matter? Which number will you start with?”</li></ul>
<h4>Routine</h4><p>Build it, combine the ones, combine the tens, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make both numbers in base 10 in a Tens / Ones chart.</li><li>Combine the ones: “___ ones altogether.”</li><li>Combine the tens: “___ tens altogether.”</li><li>Recombine: “___ tens and ___ ones is ___.”</li><li>Write the number sentence.</li><li>Only then: word problems, order, missing numbers.</li></ol>
<h4>Watch for</h4><ul><li><b>Base 10 not organized (Bilal):</b> “Line them up under Tens and Ones, then count.”</li><li><b>Adds a ten to a one:</b> “Ones live with ones, tens with tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the ones sentence, partner B the tens sentence; swap.</p>
<h4>Watch for</h4><ul><li><b>“13 more than” read as the total:</b> “13 more than Mariam: Khalid has 12 + 13.”</li><li><b>Counts every cube one by one:</b> “Count the tens in tens: 10, 20, 30.”</li></ul>
<h4>If stuck</h4><p>Use smaller numbers first (13 + 24), then return. Cover the tens column while combining the ones.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a Tens / Ones chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build, combine ones, combine tens, recombine, number sentence. Leave the ★★★ missing digits problem until the base 10 method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>43 + 25: 8 ones, 6 tens, 68. Shows: combines each place and recombines.</li></ul>
<h4>Show call</h4><p>True or false: “26 + 51 = 77.” Prove it with tens and ones. (True: 6 + 1 = 7 ones, 2 + 5 = 7 tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.”</p><h4>Support</h4><p>Base 10 and a Tens / Ones chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together: “How do you know?”"],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key words: tens, ones, greater.",
    tier2="Read every box aloud. Help: make 10 for 8 + 7 (8 + 2 + 5); count back to 10 for 16 − 9 (16 − 6 − 3); count the rods in tens; compare the tens digits first.")
for p, g in zip(L["prereq"], [
    _gd(point="Break apart a 2-digit number into tens and ones.", say="“42 is how many tens and ones?”",
        ell="Hold up a rod (“ten”) and a cube (“one”). Frame: “42 is ___ tens and ___ ones.”",
        tier2="Make 42 with 4 rods and 2 cubes.",
        watch="Writing 2 tens 4 ones. Response: “Count the rods first. How many tens?”"),
    _gd(point="Add tens to tens.", say="“3 tens + 4 tens. Count the rods: 1, 2… 7 tens.”",
        ell="Frame: “3 tens and 4 tens make ___ tens.” Choral, then partners.",
        tier2="Count in tens on the rods.",
        watch="Writing 70 tens or 7 ones. Response: “We count rods. How many rods?”",
        stuck="Gate: if adding tens is shaky, run the instructional assistant pre-teach (make 42, add 3 tens) before the main lesson."),
    _gd(point="Add a multiple of 10: only the tens change.", say="“30 more than 42?”",
        ell="“Add 30 means add 3 tens.”",
        tier2="Build 42 and add 3 rods, counting on in tens: 52, 62, 72.",
        watch="42 + 30 = 45 (added 3 ones). Response: “30 is 3 tens. Add rods, not cubes.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tens, ones and altogether.", point="Add like with like: ones with ones, tens with tens, then put them together.",
                       ell="Pre-teach 3 words only: tens, ones, altogether. Hold up a rod (“ten”) and a cube (“one”); students repeat.",
                       student="“___ ones + ___ ones = ___ ones. ___ tens + ___ tens = ___ tens. So ___ + ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: lay base 10 in a labeled Tens / Ones chart before any writing. Keep it visible.")
for p, g in zip(L["ido"], [
    _gd(point="Ones first, then tens, then recombine.", say="“Add the ones to the ones. How many ones altogether?”", student="“4 ones + 5 ones = 9 ones. 3 tens + 2 tens = 5 tens. 34 + 25 = 59.”",
        ell="Point to the Ones column, then the Tens column, as you say each sentence; students echo.",
        tier2="Cover the tens column while combining the ones, then reveal it.",
        watch="Adding the tens first: fine today, but start with the ones to build the habit for exchanging."),
    _gd(point="Organize the base 10 to count it correctly.", say="“Is Bilal correct? How do you know?”", student="“Bilal is wrong. 21 + 46 = 67.”",
        ell="Pre-teach “correct” with thumbs up and down. Frame: “Bilal is not correct because…”",
        tier2="Rebuild 21 and 46 in the chart with real base 10, then count tens then ones.",
        watch="Agreeing with Bilal: rebuild it in the chart and count again.", reveals="Whether students check by setting out the base 10."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Say the two place sentences, then the number sentence.", say="“Which do we add first?”",
        ell="Partner A says the ones sentence, partner B the tens sentence.",
        tier2="Students build 41 and 35 on their own chart and push the ones together first.",
        watch="Adding a ten to a one: “Ones live with ones.”"),
    _gd(point="Packs of 10 are tens; single pencils are ones.", say="“How many packs of 10 altogether? How many single pencils?”", student="“6 tens and 9 ones is 69.”",
        ell="Pre-teach “altogether” with a sweeping two-hand gesture. Frame: “Altogether there are ___ pencils.”",
        tier2="Circle the packs in one color and the single pencils in another, then count each.",
        watch="Counting each pack as 1. Response: “Each pack is 10. Count the packs in tens.”"),
    _gd(point="Addition can be done in any order.", say="“Does the order matter? Which number will you start with?”", student="“I can start with either number. The total is the same.”",
        ell="Pre-teach “order” by swapping two cards. Frame: “The order does not matter. Both are ___.”",
        tier2="Build both orders with base 10 and compare.",
        watch="Thinking a different order gives a different answer. Response: “Count both. Same rods, same cubes?”"),
    _gd(point="“13 more than” is not the total.", say="“Does Khalid have 13? 13 more than Mariam.”",
        ell="Act out “more than”: give Khalid the same as Mariam, then 13 more. Frame: “Khalid has 12 and 13 more.”",
        tier2="Two steps on two lines: cover the altogether line until Khalid is done.",
        watch="Stopping at 25 for altogether: “25 is Khalid's amount. Now add Mariam's 12.”", stuck="Draw two bars: Mariam 12, Khalid 12 and 13 more."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Base 10 to the place sentences.",
        steps="1. Add the ones: 2 + 5 = 7 ones. 2. Add the tens: 3 + 1 = 4 tens. 3. Put them together: 47.",
        tell="“Ones first, then tens. Ones with ones, tens with tens.”",
        ell="Frame: “2 ones + 5 ones = ___ ones. 3 tens + 1 ten = ___ tens.”",
        tier2="Build it with real base 10 first.",
        watch="Writing 74 (tens and ones swapped). Response: “Tens digit first. How many tens?”"),
    _gd(point="Add with the digits only.",
        steps="1. Read the ones digits and add them. 2. Read the tens digits and add them. 3. Write tens then ones.",
        tell="“Look out: the second one has no picture. Use base 10 if you need it.”",
        ell="Point to the ones digit, then the tens digit, in each number; say “ones” and “tens”.",
        tier2="Use the Tens / Ones chart or base 10.",
        watch="Adding a tens digit to a ones digit. Response: “Which digits are the ones? Add those together.”"),
    _gd(point="★★ “14 more than” then altogether.",
        steps="1. Noor has 11 and 14 more: 11 + 14 = 25. 2. Altogether is Hamad and Noor: 11 + 25 = 36.",
        tell="“There are two questions. Find Noor first, then altogether.”",
        ell="Pre-teach “more than” and “altogether”. Frame: “Noor has ___. Altogether they have ___.”",
        tier2="Give base 10 for each person; build Noor as 11 plus 14 more.",
        watch="Answering 25 for altogether. Response: “25 is Noor. Add Hamad too.”", stuck="Draw it: Hamad 11, Noor 11 and 14 more."),
    _gd(point="★★ Find the missing part: what do you add to 34 to make 76?",
        steps="1. Ones: 4 and how many make 6? Draw 2 cubes. 2. Tens: 3 and how many make 7? Draw 4 rods. 3. Write 42.",
        tell="“Think: what is missing? Find the ones, then the tens.”",
        ell="Pre-teach “missing”. Frame: “34 + ___ = 76. I drew ___ tens and ___ ones.”",
        tier2="Build 76 next to 34 and see what is missing: 4 tens and 2 ones.",
        watch="Drawing 76 in full. Response: “34 is already there. What do we add to it?”",
        reveals="Thinks about tens and ones separately."),
    _gd(point="★★ Amna swaps the tens and ones.", student="“Amna is wrong. 1 one + 4 ones = 5 ones, 3 tens + 1 ten = 4 tens. 45.”",
        steps="1. Add the ones: 5. 2. Add the tens: 4. 3. Write 45 and compare with Amna's 54.",
        tell="“Check the tens digit and the ones digit in Amna's answer.”",
        ell="Frame: “Amna is ___ because the answer is ___.”",
        tier2="Build 31 + 14 and count; forced choice “54 or 45?”",
        watch="Agreeing with Amna. Response: “How many rods? So the tens digit is…”",
        reveals="Place value in the answer."),
    _gd(point="★★★ The tens must add to 6; the ones already make 5.",
        steps="1. Ones: 2 + 3 = 5. Done. 2. Tens must make 6. 3. Find two digits that make 6.",
        tell="“The ones are done for you. Think about the tens only.”",
        ell="Frame: “The tens could be ___ and ___ because ___ + ___ = 6.”",
        tier2="Give 6 rods to split into two groups, then write the digits.",
        watch="Choosing tens that make 65 together (6 and 5). Response: “65 has 6 tens. The tens digits add to 6.”",
        reveals="Can reason about each place. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Combine each place and recombine.",
        ell="Say it first: “3 ones + 5 ones = ___ ones. 4 tens + 2 tens = ___ tens.”",
        tier2="Base 10 and a Tens / Ones chart on the table: build 43 and 25, then push the ones together, then the tens.",
        watch="Writing 86 (tens and ones mixed). Response: “Ones with ones. Which digits are ones?”",
        reveals="8 ones, 6 tens, 68."),
]): p["guide"] = g

curly(L)
intros(L, "prereq", ["In this problem we find the tens and ones in 42.", "In this problem we add tens to tens.", "In this problem we add 3 tens to 42."])
intros(L, "ido", ["In this problem we add 34 and 25 with base 10.", "In this problem we check Bilal's answer."])
intros(L, "wedo", ["In this problem we add 41 and 35 with base 10.", "In this problem we find how many pencils altogether.",
                   "In this problem we add in two orders.", "In this problem we find how many Khalid has, then how many altogether."])
intros(L, "youdo", ["In this problem we add 32 and 15 with base 10.", "In this problem we add 53 and 24 with base 10.",
                    "In this problem we add with digits.", "In this problem we find how many Noor has, then how many altogether.",
                    "In this problem we draw the missing base 10.", "In this problem we check Bilal's answer.",
                    "In this problem we find the missing digits."])
intros(L, "exit", ["In this problem we add 43 and 25: the ones, then the tens."])
L["student_intro"] = "In this lesson we will add two 2-digit numbers. We add the ones, then the tens."

# the first ★★ and first ★★★ stay on the sheet: the shorter picture problems go first (5-page cap)
L["youdo"] = [L["youdo"][i] for i in (0, 1, 4, 2, 3, 5)]

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, CMP, HUND, COL, ADD2, BARPW, BARCMP, PW  # noqa: E402

add_support(L, {
    "prereq": [
        S(["Build 42 with rods and cubes.", "Count the rods: 4 tens. Count the cubes: 2 ones."], ["Draw 4 sticks and 2 dots.", "Write 4 under T and 2 under O."],
          "“42 is 4 tens and 2 ones.”", [BUN(42), PV(42)]),
        S(["Put out 3 rods, then 4 more rods.", "Count the rods: 7 tens."], ["Draw 3 sticks and 4 sticks.", "Count all the sticks: 7."],
          "“3 tens and 4 tens is 7 tens.”", [BUN(30), BUN(40), HUND([30, 40, 70])]),
        S(["Build 42 with rods and cubes.", "Add 3 rods. Count in 10s from 42: 52, 62, 72."], ["Find 42 on a hundred square.", "Jump down 3 rows: 72."],
          "“30 is 3 tens. Only the tens change.”", [BUN(42), HUND([42, 52, 62, 72])]),
    ],
    "ido": [
        ADD2(34, 25),
        ADD2(21, 46, say="“Check it: 1 + 6 = 7 ones. 2 + 4 = 6 tens. 67, not 58.”"),
    ],
    "wedo": [
        ADD2(41, 35),
        ADD2(46, 23, say="“Put together: add. 69 pencils.”", extra=[BARPW("?", [46, 23], "pencils")]),
        S(["Build 11 and 36 with rods and cubes.", "Count: 47.", "Swap the 2 groups round. Count again: 47."], ["Draw 11 then 36 as sticks and dots.", "Draw 36 then 11. Same sticks, same dots."],
          "“The order does not matter. Same total.”", [BUN(11), BUN(36), COL("+", 11, 36), PW(47, [11, 36])]),
        S(["Build Mariam's 12.", "Build 13 more for Khalid: 12 + 13 = 25.", "Put both piles together: 12 + 25 = 37."], ["Draw 2 bars: Mariam 12, Khalid 12 and 13 more.", "Add the bars: 37."],
          "“13 more than 12 is 25. Then add both.”", [BARCMP("Khalid", 25, "Mariam", 12, diff=13), COL("+", 12, 13), COL("+", 12, 25)]),
    ],
    "youdo": [
        ADD2(32, 15),
        S(["Build 21 and 13 with rods and cubes. Count: 34.", "Build 17 and 32. Count: 49."], ["Draw sticks and dots for each.", "Count the sticks, then the dots."],
          "“Ones with ones. Tens with tens.”", [COL("+", 21, 13), COL("+", 17, 32), BUN(49)]),
        ADD2(31, 14, say="“1 + 4 = 5 ones. 3 + 1 = 4 tens. 45, not 54.”"),
        S(["Build Hamad's 11.", "Build 14 more for Noor: 11 + 14 = 25.", "Put both together: 11 + 25 = 36."], ["Draw 2 bars: Hamad 11, Noor 11 and 14 more.", "Add the bars: 36."],
          "“14 more than 11 is 25. Then add both.”", [BARCMP("Noor", 25, "Hamad", 11, diff=14), COL("+", 11, 14), COL("+", 11, 25)]),
        S(["Build 34 with rods and cubes.", "Add rods and cubes until you have 76.", "Count what you added: 4 rods, 2 cubes."], ["Draw 34 as sticks and dots.", "Draw more until 76: 4 sticks and 2 dots."],
          "“76 is the whole. 34 is one part. Find the other part.”", [BUN(34), BUN(76), PW(76, [34, "?"])]),
        S(["Put out 2 cubes and 3 cubes: 5 ones.", "65 has 6 tens. Split 6 rods into 2 piles: 1 and 5, 2 and 4 ..."], ["Draw the column: ?2 + ?3.", "Ones: 2 + 3 = 5. The tens must make 6."],
          "“The tens digits make 6.”", [BUN(65), COL("+", 22, 43)]),
    ],
    "exit": [
        ADD2(43, 25),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 7.", ["Show 8 on a ten frame.", "Move 2 from the 7 to fill it.", "10 and 5 is 15."], "Make 10 first: 7 is 2 and 5.",
      "Frame: “8 + 7 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(8, 7)],
      S(["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(8, 7), NL(0, 20, [8, 10, "+2"], [10, 15, "+5"])])),
    W("In this box we find 5 tens and 3 ones.", ["5 tens is 50.", "3 ones is 3.", "Write 53."], "Tens digit first, then the ones digit.",
      "Frame: “5 tens and 3 ones is ___.”", "Build it with rods and cubes.", "Writing 35. Response: “Which digit tells the tens?”", [BUN(53), PV(53)],
      S(["Build 5 rods and 3 cubes.", "Count in 10s, then on: 53."], ["Write 5 under T and 3 under O.", "Read it: 53."], "“5 tens and 3 ones is 53.”", [BUN(53), PV(53)])),
    W("In this box we compare 47 and 74.", ["Look at the tens first.", "47 has 4 tens. 74 has 7 tens.", "Circle 74."], "Compare the tens first.",
      "Frame: “74 is greater than 47.”", "Build both with rods and cubes.", "Circling 47 (it has a 7). Response: “Which has more tens?”", [CMP(47, 74), BUN(47), BUN(74)],
      S(["Build 47 and 74 with rods and cubes.", "Line up the rods. 74 has 3 more rods."], ["Find 47 and 74 on a hundred square.", "74 comes later: it is greater."],
        "“More tens means greater.”", [BUN(74), HUND([47, 74])])),
    W("In this box we take 9 from 16.", ["Show 16: a full ten frame and 6.", "Take away 6 to get to 10.", "Take away 3 more: 7."], "16 − 9: take 6 to get to 10, then 3 more.",
      "Frame: “16 − 9 = ___.”", "Use two ten frames.", "Writing 25 (added). Response: “Take away means fewer.”", [TF(10, 6), NL(0, 20, [16, 10, "−6"], [10, 7, "−3"])],
      S(["Put 16 counters on two ten frames.", "Take 6 off the small frame, then 3 off the full one.", "Count: 7."], ["Draw a number line 0 to 20.", "Jump back 6 to 10, then 3 to 7."],
        "“9 is 6 and 3. Back to 10, then 3 more.”", [TF(10, 6), NL(0, 20, [16, 10, "−6"], [10, 7, "−3"])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
        [{"k": "bundles", "tens": 5, "ones": 3}, {"k": "pvchart", "digits": 53, "cols": ["T", "O"]}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "compare", "a": 47, "b": 74}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "hundred", "shade": [47, 74]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[16, 10, "−6"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 16, "parts": [9, "?"], "answer": 7}],
    ],
    "prereq": [
        [{"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}, {"k": "pvchart", "digits": 42, "cols": ["T", "O"]}],
        [{"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 30}],
        [{"k": "base10", "a": 42, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 72}, {"k": "bundles", "tens": 4, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 42}],
    ],
    "ido": [
        [{"k": "base10", "a": 34, "b": 25, "op": "+", "cols": ["T", "O"], "answer": 59}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "column", "op": "+", "a": 34, "b": 25}],
        [{"k": "base10", "a": 21, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 1}, {"k": "column", "op": "+", "a": 21, "b": 46}],
    ],
    "wedo": [
        [{"k": "base10", "a": 41, "b": 35, "op": "+", "cols": ["T", "O"], "answer": 76}, {"k": "bundles", "tens": 4, "ones": 1}, {"k": "column", "op": "+", "a": 41, "b": 35}],
        [{"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "column", "op": "+", "a": 46, "b": 23}],
        [{"k": "base10", "a": 11, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 1}, {"k": "column", "op": "+", "a": 11, "b": 36}],
        [{"k": "base10", "a": 12, "b": 13, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 2}, {"k": "column", "op": "+", "a": 12, "b": 13}],
    ],
    "youdo": [
        [{"k": "base10", "a": 32, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 47}, {"k": "bundles", "tens": 3, "ones": 2}, {"k": "column", "op": "+", "a": 32, "b": 15}],
        [{"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 9}, {"k": "column", "op": "+", "a": 21, "b": 13}],
        [{"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 1}, {"k": "column", "op": "+", "a": 31, "b": 14}],
        [{"k": "base10", "a": 11, "b": 14, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 1}, {"k": "column", "op": "+", "a": 11, "b": 14}],
        [{"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}],
        [{"k": "base10", "a": 65, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 5}, {"k": "column", "op": "+", "a": 22, "b": 43}],
    ],
    "exit": [
        [{"k": "base10", "a": 43, "b": 25, "op": "+", "cols": ["T", "O"], "answer": 68}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "column", "op": "+", "a": 43, "b": 25}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}),
        ({"k": "base10", "a": 47, "b": 74, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [47, 74]}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[16, 10, "−6"], [10, 7, "−3"]]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "base10", "a": 42, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 72}, {"k": "hundred", "shade": [42, 52, 62, 72]}),
    ],
    "ido": [
        ({"k": "base10", "a": 34, "b": 25, "op": "+", "cols": ["T", "O"], "answer": 59}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "base10", "a": 21, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 1}),
    ],
    "wedo": [
        ({"k": "base10", "a": 41, "b": 35, "op": "+", "cols": ["T", "O"], "answer": 76}, {"k": "bundles", "tens": 4, "ones": 1}),
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 6}),
        ({"k": "base10", "a": 11, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 1}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Khalid", "value": 25}, {"label": "Mariam", "value": 12}], "diff": 13}, {"k": "column", "op": "+", "a": 12, "b": 13}),
    ],
    "youdo": [
        ({"k": "base10", "a": 32, "b": 15, "op": "+", "cols": ["T", "O"], "answer": 47}, {"k": "bundles", "tens": 3, "ones": 2}),
        ({"k": "base10", "a": 49, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 9}),
        ({"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 1}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Noor", "value": 25}, {"label": "Hamad", "value": 11}], "diff": 14}, {"k": "column", "op": "+", "a": 11, "b": 14}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "bundles", "tens": 6, "ones": 5}, {"k": "column", "op": "+", "a": 22, "b": 43}),
    ],
    "exit": [
        ({"k": "base10", "a": 43, "b": 25, "op": "+", "cols": ["T", "O"], "answer": 68}, {"k": "bundles", "tens": 4, "ones": 3}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'bundles', 'tens': 5, 'ones': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[47, 74], answer=74, correct_when='Points to or taps 74: 74', tool={'k': 'compare', 'a': 47, 'b': 74}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 − 9 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens ___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 4 and 2 (or holds up the cards): 4 tens 2 ones', tool={'k': 'base10', 'a': 42, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 tens', tool={'k': 'base10', 'a': 30, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 42 + 30 with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 72', tool={'k': 'base10', 'a': 42, 'b': 30, 'op': '+', 'cols': ['T', 'O'], 'answer': 72}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Ones: ___ + ... = ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'Ones: 4 + ___ = ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Ones: 4 + 5 = ___ ones.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Tens: ___ + ... = ... tens.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'Tens: 3 + ___ = ... tens.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'Tens: 3 + 2 = ___ tens.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '34 + 25 = ___.', 'choices': [58, 59, 60], 'answer': 59, 'card': 'number'}], correct_when='Says 4 + 5 = 9 ones · 3 + 2 = 5 tens · 34 + 25 = 59 (or holds up the cards): 4 + 5 = 9 ones · 3 + 2 = 5 tens ...', tool={'k': 'base10', 'a': 34, 'b': 25, 'op': '+', 'cols': ['T', 'O'], 'answer': 59}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 21 + 46 = 67', tool={'k': 'base10', 'a': 21, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='41 + 35 = ___', correct_when='Says 6, 7, 41, 35 and 76 (or holds up the cards): 6 ones · 7 tens · 41 + 35 = 76', tool={'k': 'base10', 'a': 41, 'b': 35, 'op': '+', 'cols': ['T', 'O'], 'answer': 76}),
        dict(mode='hold_up', card='number', prompt='Show how many pencils with your number cards.', choices=[68, 69, 70], answer=69, correct_when='Shows 69 after the steps: 46 + 23 = 69 pencils', tool={'k': 'base10', 'a': 46, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '11 + 36 = ___.', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}, {'prompt': '36 + 11 = ___.', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}], correct_when='Says 47 and 47 (or holds up the cards): 47 · 47. The order does not matter.', tool={'k': 'base10', 'a': 11, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Khalid: 12 + 13 = ___.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Altogether: 12 + ___ = ...', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Altogether: 12 + 25 = ___.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}], correct_when='Says 25, 12, 25 and 37 (or holds up the cards): Khalid has 25 · altogether 12 + 25 = 37', tool={'k': 'base10', 'a': 12, 'b': 13, 'op': '+', 'cols': ['T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 + 15 with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 after the steps: 32 + 15 = 47', tool={'k': 'base10', 'a': 32, 'b': 15, 'op': '+', 'cols': ['T', 'O'], 'answer': 47}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '21 + 13 = ___.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': '17 + 32 = ___.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}], correct_when='Says 34 and 49 (or holds up the cards): 34 · 49', tool={'k': 'base10', 'a': 49, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 31 + 14 = 45', tool={'k': 'base10', 'a': 31, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Noor: 11 + 14 = ___, Altogether: 11 + ___ = ___', correct_when='Says 25 and 36 (or holds up the cards): Noor has 25 · altogether 36', tool={'k': 'base10', 'a': 11, 'b': 14, 'op': '+', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 (the number cards): 42 (4 tens and 2 ones)', tool={'k': 'base10', 'a': 34, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ 2 + ___ 3 = 65', correct_when='Says Any tens that make 6: 12 + 53, 22 + 43, 32 + 33, 42 + 23, 52 + 13 (or holds up the cards): Any tens that ...', tool={'k': 'base10', 'a': 65, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='43 + 25 = ___', correct_when='Says 8, 6, 43, 25 and 68 (or holds up the cards): 8 ones · 6 tens · 43 + 25 = 68', tool={'k': 'base10', 'a': 43, 'b': 25, 'op': '+', 'cols': ['T', 'O'], 'answer': 68}),
    ],
})
