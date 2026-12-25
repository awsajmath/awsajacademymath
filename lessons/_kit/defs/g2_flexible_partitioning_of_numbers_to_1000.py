"""G2 · Break apart numbers to 1,000 in different ways.
Sources: WRM Y3 Autumn Block 1 Step 7 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: base-10 blocks in hundreds,
tens and ones order (an exchanged hundred drawn as 10 more rods), and part-whole models with the whole on top."""
import svg
from lessons import BOX, SBOX, _gd, coins_svg, yes_no
from defs._yb07 import (w4, fr, big, choices, vis, PV, warm_guide, guide_url, pw, TF)
from defs._cc_b1 import outline, HEX

W4, WARM = w4([
    dict(q=big("9 + 5 = {B}"), a="14", slide="9 + 5 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'How many sides?{vis(outline(HEX, 110, "green"))}<p class="big">{SBOX} sides</p>', a="6 sides",
         slide="How many sides does this shape have?", strand="Shapes", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([10, 10, 5, 1, 1], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="27 dirhams",
         slide="10 dh, 10 dh, 5 dh, 1 dh and 1 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=big("75 − 40 = {B}"), a="35", slide="75 − 40 = ___", strand="Subtract tens", when="last term", calc=True),
])


def ex(n, given, k=3):
    """n = a + b + c with some parts given (dict index: value), the rest boxes."""
    return fr(f'{n} = ' + ' + '.join(str(given[i]) if i in given else BOX for i in range(k)))


L = dict(
    id="G2_Flexible_partitioning_of_numbers_to_1000", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "rod", "cube", "partwhole"],
    grade="Grade 2",
    title="Break apart numbers to 1,000 in different ways",
    ican="I can break apart a 3-digit number in more than one way.",
    ccss="2.NBT.A.3",
    wrm="WRM Year 3 · Autumn Block 1 · Step 7",
    warm_domains=["Add facts", "Shapes", "Money", "Subtract tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("1 hundred = {B} tens"), a="10", slide="1 hundred = ___ tens"),
        dict(q=f'Circle the value of the 3 in 234.{choices([3, 30, 300])}', a="30", slide="What is the 3 in 234 worth? 3, 30 or 300?"),
        dict(q=f'Circle the same as 1 ten.{choices(["1 one", "10 ones", "100 ones"])}', a="10 ones", slide="Circle the same as 1 ten: 1 one, 10 ones or 100 ones?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("exchange", "swap for the same value: 1 hundred for 10 tens"), ("whole", "all of it, the number")],
        svg=svg.side_by_side(pw(234, [200, 30, 4], r=30), pw(234, [100, 130, 4], r=30), gap=50),
        rule="Exchange 1 hundred for 10 tens. The whole stays the same: 234 = 100 + 130 + 4.",
        stem="___ can be broken apart into ___, ___ and ___.",
    ),
    ido=[
        dict(wide=True, prompt="Exchange 1 hundred for 10 tens. Complete.", svg=svg.base10_hto(1, 13, 4, s=7),
             work=fr("234 = 200 + 30 + 4") + ex(234, {2: 4}), a="234 = 100 + 130 + 4",
             notes="DO: Build 234: 2 flats, 3 rods, 4 cubes. Swap 1 flat for 10 rods. SAY: “1 hundred is 10 tens. Now there are 13 tens: 130.” Write 234 = 100 + 130 + 4. ASK: “Is it still 234? Add the parts.”"),
        dict(wide=True, prompt="Exchange 1 ten for 10 ones. Complete.", svg=svg.base10_hto(2, 1, 16, s=7),
             work=ex(226, {0: 200, 1: 10}), a="16 · 226 = 200 + 10 + 16",
             notes="THINK ALOUD: “226 is 2 hundreds, 2 tens, 6 ones. I swap 1 ten for 10 ones. Now 1 ten is left and there are 16 ones.” Write 226 = 200 + 10 + 16."),
        dict(prompt="Circle the value of 18 tens.", work=big("18 tens") + choices([18, 180, "1,800"]), a="180",
             notes="ASK: “18 tens. Is it 18 or 180?” SAY: “10 tens is 100. 8 more tens is 80. 18 tens is 180. 18 ones is only 18.”"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=pw(352, [200, None, 2]), work="", a="150",
             notes="ASK: “The whole is 352. 200 and 2 are parts. What is left?” (150.) Check: 200 + 150 + 2 = 352."),
        dict(wide=True, prompt="Complete.", work=ex(461, {0: 300, 2: 1}), a="160",
             notes="ASK: “We took 100 from the hundreds. Where does it go?” (into the tens: 60 + 100 = 160)."),
        dict(prompt="What is the number?", svg=svg.base10_hto(1, 12, 3, s=6), work=big("{B}"), a="223",
             notes="Count the flat: 100. Count the rods: 12 tens is 120. Count the cubes: 3. SAY: “100 + 120 + 3 = 223.”"),
        dict(prompt="Circle the 2 that make 315.", work=choices(["300 + 10 + 5", "200 + 110 + 5", "200 + 10 + 5"]), a="300 + 10 + 5 and 200 + 110 + 5",
             notes="Partners add each one. ASK: “Which ones make 315?” “Why is 200 + 10 + 5 wrong?” (It makes 215.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=pw(243, [100, None, 3]), work="", a="140"),
        dict(stars=1, wide=True, prompt="Complete.", work=ex(274, {0: 100, 2: 4}), a="170"),
        dict(stars=1, prompt="What is the number?", svg=svg.base10_hto(1, 15, 7, s=6), work=big("{B}"), a="257"),
        dict(stars=2, wide=True, prompt="Complete.", work=ex(538, {0: 400, 2: 8}), a="130"),
        dict(stars=2, wide=True, prompt="Complete.", work=ex(427, {0: 400, 1: 10}), a="17"),
        dict(stars=2, prompt="Circle the value of 25 tens.", work=big("25 tens") + choices([25, 250, "2,500"]), a="250"),
        dict(stars=3, wide=True, prompt="Bilal says: “180 is 18 ones.” Is Bilal right? Circle Yes or No.", work=yes_no() + fr(f'180 = {BOX} tens'), a="No · 180 = 18 tens"),
        dict(stars=3, wide=True, prompt="Break apart 352 in 2 new ways.", work=fr(f'352 = {BOX} + {BOX} + {BOX}') + fr(f'352 = {BOX} + {BOX} + {BOX}'),
             a="For example 200 + 150 + 2 · 300 + 40 + 12"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=ex(345, {0: 100, 2: 5}), a="240"),
        dict(wide=True, prompt="Circle True or False. 400 + 50 + 4 = 300 + 150 + 4", work=TF, a="True. Both make 454."),
    ],
)
L["student_intro"] = "In this lesson we will break apart a number in more than one way."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 7 · Break apart numbers to 1,000 in different ways"
L["guide_url"] = guide_url("G2", 1, 7)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The same number can be broken apart in many ways by exchanging (234 = 200 + 30 + 4 = 100 + 130 + 4 = 210 + 20 + 4): “___ can be broken apart into ___, ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> 1 hundred = 10 tens and 1 ten = 10 ones. Every new way to break apart still adds up to the whole. 18 tens is 180; 18 ones is 18.</div>
<h4>Key model</h4><p>Base-10 blocks on a hundreds / tens / ones chart; part-whole models.</p>
<h4>Avoid</h4><p>Column addition or exchange to calculate. Accepting only the standard way to break apart.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, shapes, money, subtract tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 hundred = 10 tens.</li><li>Standard way to break apart: 234 = 200 + 30 + 4.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if the standard way to break apart is not secure, stay there. Instructional assistant pre-teach: make 28 with straws, unbundle 1 ten: 1 ten and 18 ones.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split a number into parts</li><li><b>exchange</b> = swap for the same value: 1 hundred for 10 tens</li><li><b>whole</b> = all of it, the number</li></ul>
<h4>Teacher words</h4><ul><li>“Can you break apart this number in more than one way?”</li><li>“Exchange 1 hundred for 10 tens. Is it still the same number?”</li><li>“Add the parts. Do you get the whole?”</li></ul>
<h4>Routine</h4><p>Build it, exchange it, say the parts, write the sentence, check the total.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Standard way to break apart of 234, then exchange 1 hundred: 100 + 130 + 4.</li><li>Exchange 1 ten for 10 ones: 226 = 200 + 10 + 16.</li><li>18 tens is 180, not 18.</li></ol>
<h4>Watch for</h4><ul><li><b>Parts do not make the whole:</b> “Add your parts. Do you get 234?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A writes one way to break apart. B writes a different one. Both check: do the parts make the whole?</p>
<h4>Watch for</h4><ul><li><b>Only the standard way to break apart:</b> “Exchange 1 hundred for 10 tens. Find another way.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base-10 blocks on the tables for exchanging.</p>
<h4>Skip if overloaded</h4><p>Protect: one exchange, a second way to break apart, check the total. Leave the ★★★ problems until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>345 = 100 + 240 + 5. Shows: exchanges hundreds into tens.</li><li>True: both make 454. Shows: different ways to break apart, same whole.</li></ul>
<h4>Show call</h4><p>Show 234 = 200 + 30 + 4. “Show me another way to break apart 234. Prove the parts still make 234.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ can be broken apart into ___, ___ and ___.” “1 hundred is equal to 10 tens.” “The parts add up to the whole.”</p><h4>Support</h4><p>Base-10 blocks or straws in bundles of 10.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: make 10 (9 + 1 + 4); touch each side as you count; count the coins from the biggest; take away tens: 75, 65, 55, 45, 35.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find how many tens make 1 hundred.", steps=["Count in tens to 100.", "Count the tens: 10."], tools=[{"k": "hundred", "end": 100, "multiples": 10}],
        point="1 hundred = 10 tens.", say="“Lay 10 rods on a flat.”", ell="Choral count in tens.", tier2="Put 10 rods on top of a flat.",
        watch="Writing 100. Response: “How many rods?”", stuck="Gate: if this is shaky, run the instructional assistant pre-teach with bundles of straws."),
    _gd(intro="In this problem we find what the 3 in 234 is worth.", steps=["The 3 is in the tens.", "Circle 30."], tools=[PV(234)],
        point="Value of a digit: the standard way to break apart.", say="“What is the 3 worth?”", ell="Frame: “The 3 is worth 30.”", tier2="Build 234 with blocks.", watch="Writing 3. Response: “Count the rods in 10s.”"),
    _gd(intro="In this problem we find the same as 1 ten.", steps=["A rod is 1 ten.", "Count its cubes: 10.", "Circle 10 ones."], tools=[{"k": "bundles", "tens": 1, "ones": 0}],
        point="1 ten = 10 ones.", say="“How many ones make a ten?”", ell="Gesture: one rod, then 10 fingers.", tier2="Line up 10 cubes beside a rod.", watch="Circling 1 one. Response: “Count the cubes in a rod.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: break apart, exchange and whole.",
                       point="We can exchange 1 hundred for 10 tens. The parts change but the whole stays the same, because 10 tens is worth the same as 1 hundred.",
                       ell="Gesture the exchange: one flat out, 10 rods in. Chorus: “1 hundred = 10 tens.”",
                       student="“___ can be broken apart into ___, ___ and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use bundles of straws: unbundle 1 hundred into 10 tens before writing anything.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we exchange 1 hundred for 10 tens.", steps=["Build 234: 200 + 30 + 4.", "Swap 1 flat for 10 rods.", "Count: 100, then 13 tens is 130, then 4.", "Write 234 = 100 + 130 + 4."],
        tools=[PV(234)], point="Exchange changes the parts, not the whole.", say="“Is it still 234? Add the parts.”", student="“234 can be broken apart into 100, 130 and 4.”",
        ell="Gesture: flat out, rods in.", tier2="Do the swap with real blocks.", watch="Writing 100 + 30 + 4. Response: “Where did the 10 tens go? Count the rods.”"),
    _gd(intro="In this problem we exchange 1 ten for 10 ones.", steps=["226 is 200 + 20 + 6.", "Swap 1 rod for 10 cubes.", "1 ten is left. 16 ones.", "Write 16."], tools=[PV(226)],
        point="Exchange a ten for ones.", say="“1 ten is 10 ones.”", student="“226 can be broken apart into 200, 10 and 16.”", ell="Frame: “1 ten is equal to 10 ones.”",
        tier2="Count the cubes: 6, then 10 more: 16.", watch="Writing 6. Response: “We added 10 ones. 6 and 10 more is 16.”"),
    _gd(intro="In this problem we find the value of 18 tens.", steps=["10 tens is 100.", "8 tens is 80.", "Circle 180."], tools=[{"k": "bundles", "tens": 18, "ones": 0}],
        point="Tens and ones are different: 18 tens is 180.", say="“18 tens or 18 ones?”", student="“18 tens is 180, but 18 ones is only 18.”", ell="Forced choice: “18 or 180?”",
        tier2="Count 18 rods in 10s.", watch="Circling 18. Response: “Each ten is worth 10. Count in 10s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem the whole is 352.", steps=["200 and 2 are parts.", "352 take away 200 and 2 is 150.", "Write 150.", "Check: 200 + 150 + 2 = 352."], tools=[{"k": "partwhole", "whole": 352, "parts": [200, "?", 2]}],
        point="Find a part that is not standard.", say="“What is left?”", student="“352 can be broken apart into 200, 150 and 2.”", ell="Partners say the stem.", tier2="Build 352. Exchange 1 hundred for 10 tens.",
        watch="Writing 50. Response: “Add: 200 + 50 + 2 is 252. Is it 352?”"),
    _gd(intro="In this problem the hundreds part is 300, not 400.", steps=["461 = 400 + 60 + 1.", "Move 100 into the tens: 160.", "Write 160."], tools=[PV(461)],
        point="Exchange 1 hundred for 10 tens.", say="“We took 100 from the hundreds. Where does it go?”", student="“461 = 300 + 160 + 1.”", ell="Read the sentence aloud.",
        tier2="Build it with blocks and swap.", watch="Writing 60. Response: “Add: 300 + 60 + 1 is 361.”"),
    _gd(intro="In this problem there are 12 rods.", steps=["The flat: 100.", "12 rods: 120.", "3 cubes: 3.", "Write 223."], tools=[PV(223)],
        point="More than 9 tens: exchange in your head.", say="“10 rods make a hundred.”", student="“100 + 120 + 3 = 223.”", ell="Count the rods together.",
        tier2="Swap 10 rods for a flat: 2 flats, 2 rods, 3 cubes.", watch="Writing 1123. Response: “12 tens is 120. Add 100.”"),
    _gd(intro="In this problem we find 2 ways to make 315.", steps=["Add each one.", "300 + 10 + 5 = 315.", "200 + 110 + 5 = 315.", "Circle those 2."], tools=[PV(315)],
        point="Different ways to break apart, same whole.", say="“Which ones make 315?”", student="“200 + 110 + 5 is 315.”", ell="Read each choice aloud.",
        tier2="Build each one with blocks.", watch="Circling 200 + 10 + 5. Response: “Add it. It makes 215.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem the whole is 243.", steps=["100 and 3 are parts.", "The other part is 140.", "Check: 100 + 140 + 3 = 243."], tools=[{"k": "partwhole", "whole": 243, "parts": [100, "?", 3]}],
        point="★ Missing part after an exchange.", tell="“Check: add the parts.”", ell="Frame: “243 can be broken apart into 100, ___ and 3.”", tier2="Build 243. Swap 1 flat for 10 rods.",
        watch="Writing 40. Response: “Add: 100 + 40 + 3 is 143.”"),
    _gd(intro="In this problem the hundreds part is 100.", steps=["274 = 200 + 70 + 4.", "Move 100 into the tens: 170.", "Write 170."], tools=[PV(274)],
        point="★ Exchange 1 hundred.", tell="“The 100 goes into the tens.”", ell="Read it aloud.", tier2="Use blocks.", watch="Writing 70. Response: “Add the parts. Is it 274?”"),
    _gd(intro="In this problem there are 15 rods.", steps=["The flat: 100.", "15 rods: 150.", "7 cubes: 7.", "Write 257."], tools=[PV(257)],
        point="★ Count more than 9 tens.", tell="“10 rods make a hundred.”", ell="Frame: “15 tens is 150.”", tier2="Swap 10 rods for a flat first.",
        watch="Writing 1157. Response: “15 tens is 150.”"),
    _gd(intro="In this problem the hundreds part is 400.", steps=["538 = 500 + 30 + 8.", "Move 100 into the tens.", "30 + 100 = 130. Write 130."], tools=[PV(538)],
        point="★★ Exchange 1 hundred.", tell="“Check: 400 + ___ + 8 = 538.”", ell="Read it aloud.", tier2="Use blocks.", watch="Writing 30. Response: “Add the parts.”"),
    _gd(intro="In this problem the tens part is 10, not 20.", steps=["427 = 400 + 20 + 7.", "Move 10 into the ones.", "7 + 10 = 17. Write 17."], tools=[PV(427)],
        point="★★ Exchange 1 ten for 10 ones.", tell="“The 10 goes into the ones.”", ell="Frame: “1 ten is 10 ones.”", tier2="Swap a rod for 10 cubes.",
        watch="Writing 7. Response: “Add: 400 + 10 + 7 is 417.”"),
    _gd(intro="In this problem we find the value of 25 tens.", steps=["20 tens is 200.", "5 tens is 50.", "Circle 250."], tools=[{"k": "bundles", "tens": 25, "ones": 0}],
        point="★★ Tens are worth 10 each.", tell="“Count in 10s, not 1s.”", ell="Forced choice: “25 or 250?”", tier2="Count bundles in 10s.", watch="Circling 25. Response: “Each ten is 10.”"),
    _gd(intro="In this problem Bilal says 180 is 18 ones.", steps=["180 is 18 tens.", "18 ones is only 18.", "Circle No. Write 18."], tools=[{"k": "bundles", "tens": 18, "ones": 0}],
        point="★★★ Tens and ones are different.", tell="“Is it 18 tens or 18 ones?”", ell="Frame: “Bilal is wrong. 180 is 18 tens.”", tier2="Show 18 cubes and 18 rods side by side.",
        watch="Circling Yes. Response: “18 ones is 18. Is 18 the same as 180?”", reveals="Keeps tens and ones apart. Skip if overloaded."),
    _gd(intro="In this problem we find 2 new ways to break apart 352.", steps=["Start: 300 + 50 + 2.", "Exchange 1 hundred: 200 + 150 + 2.", "Exchange 1 ten: 300 + 40 + 12.", "Check each adds to 352."], tools=[PV(352)],
        point="★★★ Many ways to break apart, one whole.", tell="“Exchange one thing at a time. Check the total.”", ell="Frame: “352 can be broken apart into ___, ___ and ___.”", tier2="Give blocks; record each swap.",
        watch="Parts that make 342 or 362. Response: “Add your parts. Do you get 352?”", reveals="Breaks apart flexibly. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem the hundreds part is 100.", steps=["345 = 300 + 40 + 5.", "Move 200 into the tens.", "Write 240."], tools=[PV(345)],
        point="Exchanges hundreds into tens.", reveals="240.", ell="Read the prompt aloud.", tier2="Allow blocks.", watch="Writing 40. Note it for tomorrow."),
    _gd(intro="In this problem we check if two ways to break apart are equal.", steps=["400 + 50 + 4 = 454.", "300 + 150 + 4 = 454.", "Circle True."], tools=[PV(454)],
        point="Different ways to break apart, same whole.", reveals="True: both make 454.", ell="Read the prompt aloud.", tier2="Allow blocks.", watch="Circling False (different parts). Note it for tomorrow."),
]): p["guide"] = g


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, PWT, TF, SHAPE, NLJ  # noqa: E402

PVC = "Build the number with base 10 on a place value chart."


def _swap(n, what, res, say):
    return S([PVC, what, "Count the parts again: the number is still " + str(n) + "."], ["Draw the chart. Cross out the piece you swap. Draw the new pieces.", "Write the parts under each column."], say, [PV(n)])


close_gaps(L, {
    "prereq": [
        S(["Lay 10 rods on top of a flat. They cover it."], ["Draw a 10 by 10 square. Shade 1 row at a time."], "“10 tens make 1 hundred.”", [BUN(100), {"k": "hundred", "multiples": 10}]),
        S(["Build 234. Point to the 3 rods: 30."], ["Draw the chart. Write 234. Ring the tens."], "“3 tens is worth 30.”", [PV(234)]),
        S(["Snap 10 cubes into a rod. They match."], ["Draw a rod next to 10 dots."], "“1 ten is 10 ones.”", [BUN(10)]),
    ],
    "ido": [
        _swap(234, "Swap 1 flat for 10 rods: now 1 flat, 13 rods, 4 cubes.", "100 + 130 + 4", "“1 hundred is 10 tens. The number stays the same.”"),
        _swap(226, "Swap 1 rod for 10 cubes: now 2 flats, 1 rod, 16 cubes.", "200 + 10 + 16", "“1 ten is 10 ones.”"),
        S(["Put out 18 rods. Swap 10 rods for 1 flat.", "1 flat and 8 rods: 180."], ["Draw 18 sticks. Ring 10: 1 hundred."], "“18 tens is 180.”", [BUN(180), PV(180)]),
    ],
    "wedo": [
        S(["Build 352. Swap 1 flat for 10 rods.", "Now 2 flats, 15 rods, 2 cubes: 200 + 150 + 2."], ["Draw the part-whole: 352 at the top, 200, ? and 2."], "“The parts still make 352.”", [PWT(352, [200, "?", 2]), PV(352)]),
        _swap(461, "Swap 1 flat for 10 rods: 3 flats, 16 rods, 1 cube.", "300 + 160 + 1", "“1 hundred is 10 tens.”"),
        S(["Build the pieces shown. Swap 10 rods or 10 cubes if you can.", "Read the number: 223."], ["Write each column's value. Add them."], "“Count each place, then add.”", [PV(223)]),
        S(["Build 315. Swap 1 flat for 10 rods: 200 + 110 + 5.", "Build 200 + 10 + 5: only 215."], ["Add the parts of each one."], "“Do the parts make 315?”", [PV(315)]),
    ],
    "youdo": [
        S(["Build 243. Swap 1 flat for 10 rods: 1 flat, 14 rods, 3 cubes."], ["Draw the part-whole: 243, 100, ? and 3."], "“14 tens is 140.”", [PWT(243, [100, "?", 3]), PV(243)]),
        _swap(274, "Swap 1 flat for 10 rods: 1 flat, 17 rods, 4 cubes.", "100 + 170 + 4", "“17 tens is 170.”"),
        S(["Build the pieces shown. Swap 10 rods or 10 cubes if you can.", "Read the number: 257."], ["Write each column's value. Add them."], "“Count each place, then add.”", [PV(257)]),
        _swap(538, "Swap 1 flat for 10 rods: 4 flats, 13 rods, 8 cubes.", "400 + 130 + 8", "“13 tens is 130.”"),
        _swap(427, "Swap 1 rod for 10 cubes: 4 flats, 1 rod, 17 cubes.", "400 + 10 + 17", "“1 ten is 10 ones.”"),
        S(["Put out 25 rods. Swap 10 rods for a flat, twice.", "2 flats, 5 rods: 250."], ["Draw 25 sticks. Ring 2 groups of 10."], "“25 tens is 250.”", [BUN(250), PV(250)]),
        S(["Put out 18 rods: 180.", "18 cubes is only 18."], ["Draw 18 sticks and 18 dots."], "“180 is 18 tens, not 18 ones.”", [BUN(180)]),
        S(["Build 352. Swap a flat for 10 rods. Write it.", "Start again. Swap a rod for 10 cubes. Write it."], ["Draw the chart. Write the new parts each time."], "“Many ways, the same number.”", [PV(352)]),
    ],
    "exit": [
        _swap(345, "Swap 2 flats for 20 rods: 1 flat, 24 rods, 5 cubes.", "100 + 240 + 5", "“24 tens is 240.”"),
        S(["Build 454. Swap 1 flat for 10 rods: 3 flats, 15 rods, 4 cubes."], ["Add the parts of each side."], "“Both make 454.”", [PV(454)]),
    ],
}, [
    dict(intro="In this box we add 9 + 5.", steps=["Take 1 from 5 to make 10 with 9.", "10 + 4 = 14."], point="Make 10 first.",
         ell="Frame: “9 + 5 = ___.”", tier2="Use 2 ten frames.", watch="Writing 13. Response: “Count on from 9.”", tools=[TF(9, 5)],
         support=S(["Put 9 and 5 counters in 2 ten frames. Move 1 over: 10 and 4."], ["Draw 2 ten frames. Move 1 dot."], "“9 and 1 make 10.”", [TF(9, 5)])),
    dict(intro="In this box we count the sides.", steps=["Put a dot on one side.", "Count each side once: 6."], point="Count each straight side once.",
         ell="Frame: “It has ___ sides.”", tier2="Touch each side.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("hexagon")],
         support=S(["Make it with 6 straws."], ["Number each side."], "“6 sides.”", [SHAPE("hexagon")])),
    dict(intro="In this box we count the money.", steps=["10, 20.", "25.", "26, 27."], point="Count the biggest coins first, then count on.",
         ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin as you count.", watch="Writing 5 (counts coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [10, 10, 5, 1, 1]}],
         support=S(["Use play coins. Count on: 10, 20, 25, 26, 27."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [10, 10, 5, 1, 1]}])),
    dict(intro="In this box we find 75 − 40.", steps=["7 tens take away 4 tens: 3 tens.", "The ones stay 5.", "Write 35."], point="Take away tens: only the tens change.",
         ell="Frame: “75 − 40 = ___.”", tier2="Build 75. Take 4 rods.", watch="Writing 71. Response: “40 is 4 tens.”", tools=[BUN(75), NLJ(30, 80, 10, [[75, 35, "−40"]], labels=[30, 35, 75, 80])],
         support=S(["Build 75. Take away 4 rods: 35."], ["Draw 7 sticks and 5 dots. Cross out 4 sticks."], "“Only the tens change.”", [BUN(75)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The part-whole model first, then base-ten blocks (break a flat into 10 rods), then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [10, 10, 5, 1, 1]}, {"k": "numberline", "from": 10, "to": 27, "step": 1, "labels": [10, 20, 25, 26, 27], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"]]}],
        [{"k": "bundles", "tens": 7, "ones": 5}, {"k": "numberline", "from": 30, "to": 80, "step": 10, "labels": [30, 35, 75, 80], "jumps": [[75, 35, "−40"]]}, {"k": "base10", "a": 75, "b": 40, "op": "-"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "base10", "a": 234, "op": "show"}, {"k": "pvchart", "digits": 234, "show": "hidden"}, {"k": "arrowcards", "n": 234, "split": True}],
        [{"k": "base10", "a": 10, "op": "show"}, {"k": "pvchart", "digits": 10}, {"k": "arrowcards", "n": 10, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 234, "op": "show"}, {"k": "pvchart", "digits": 234, "show": "hidden"}, {"k": "arrowcards", "n": 234, "split": True}],
        [{"k": "base10", "a": 226, "op": "show"}, {"k": "pvchart", "digits": 226, "show": "hidden"}, {"k": "arrowcards", "n": 226, "split": True}],
        [{"k": "base10", "a": 180, "op": "show"}, {"k": "pvchart", "digits": 180}, {"k": "arrowcards", "n": 180, "split": True}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 352, "parts": [200, "?", 2]}, {"k": "base10", "a": 352, "op": "show"}, {"k": "pvchart", "digits": 352}],
        [{"k": "base10", "a": 461, "op": "show"}, {"k": "pvchart", "digits": 461, "show": "hidden"}, {"k": "arrowcards", "n": 461, "split": True}],
        [{"k": "base10", "a": 223, "op": "show"}, {"k": "pvchart", "digits": 223, "show": "hidden"}, {"k": "arrowcards", "n": 223, "split": True}],
        [{"k": "base10", "a": 315, "op": "show"}, {"k": "pvchart", "digits": 315, "show": "hidden"}, {"k": "arrowcards", "n": 315, "split": True}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 243, "parts": [100, "?", 3]}, {"k": "base10", "a": 243, "op": "show"}, {"k": "pvchart", "digits": 243}],
        [{"k": "base10", "a": 274, "op": "show"}, {"k": "pvchart", "digits": 274, "show": "hidden"}, {"k": "arrowcards", "n": 274, "split": True}],
        [{"k": "base10", "a": 257, "op": "show"}, {"k": "pvchart", "digits": 257, "show": "hidden"}, {"k": "arrowcards", "n": 257, "split": True}],
        [{"k": "base10", "a": 538, "op": "show"}, {"k": "pvchart", "digits": 538, "show": "hidden"}, {"k": "arrowcards", "n": 538, "split": True}],
        [{"k": "base10", "a": 427, "op": "show"}, {"k": "pvchart", "digits": 427, "show": "hidden"}, {"k": "arrowcards", "n": 427, "split": True}],
        [{"k": "base10", "a": 250, "op": "show"}, {"k": "pvchart", "digits": 250}, {"k": "arrowcards", "n": 250, "split": True}],
        [{"k": "base10", "a": 180, "op": "show"}, {"k": "pvchart", "digits": 180}, {"k": "arrowcards", "n": 180, "split": True}],
        [{"k": "base10", "a": 352, "op": "show"}, {"k": "pvchart", "digits": 352, "show": "hidden"}, {"k": "arrowcards", "n": 352, "split": True}],
    ],
    "exit": [
        [{"k": "base10", "a": 345, "op": "show"}, {"k": "pvchart", "digits": 345, "show": "hidden"}, {"k": "arrowcards", "n": 345, "split": True}],
        [{"k": "base10", "a": 454, "op": "show"}, {"k": "pvchart", "digits": 454, "show": "hidden"}, {"k": "arrowcards", "n": 454, "split": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "dots"}),
        ({"k": "coins", "coins": [10, 10, 5, 1, 1]}, {"k": "numberline", "from": 10, "to": 27, "step": 1, "labels": [10, 20, 25, 26, 27], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"]]}),
        ([{"k": "base10", "a": 75, "b": 40, "op": "-"}, {"k": "pvchart", "digits": 75}], {"k": "bundles", "tens": 7, "ones": 5}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
        ([{"k": "base10", "a": 234, "op": "show"}, {"k": "pvchart", "digits": 234}], {"k": "pvchart", "digits": 234, "show": "hidden"}),
        ([{"k": "base10", "a": 10, "op": "show"}, {"k": "pvchart", "digits": 10}], {"k": "bundles", "tens": 1, "ones": 0}),
    ],
    "ido": [
        ([{"k": "base10", "a": 234, "op": "show"}, {"k": "pvchart", "digits": 234}], {"k": "pvchart", "digits": 234, "show": "hidden"}),
        ([{"k": "base10", "a": 226, "op": "show"}, {"k": "pvchart", "digits": 226}], {"k": "pvchart", "digits": 226, "show": "hidden"}),
        ([{"k": "base10", "a": 180, "op": "show"}, {"k": "pvchart", "digits": 180}], {"k": "bundles", "tens": 18, "ones": 0}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 352, "op": "show"}, {"k": "pvchart", "digits": 352}], {"k": "partwhole", "whole": 352, "parts": [200, "?", 2]}),
        ([{"k": "base10", "a": 461, "op": "show"}, {"k": "pvchart", "digits": 461}], {"k": "pvchart", "digits": 461, "show": "hidden"}),
        ([{"k": "base10", "a": 223, "op": "show"}, {"k": "pvchart", "digits": 223}], {"k": "pvchart", "digits": 223}),
        ([{"k": "base10", "a": 315, "op": "show"}, {"k": "pvchart", "digits": 315}], {"k": "pvchart", "digits": 315}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 243, "op": "show"}, {"k": "pvchart", "digits": 243}], {"k": "partwhole", "whole": 243, "parts": [100, "?", 3]}),
        ([{"k": "base10", "a": 274, "op": "show"}, {"k": "pvchart", "digits": 274}], {"k": "pvchart", "digits": 274, "show": "hidden"}),
        ([{"k": "base10", "a": 257, "op": "show"}, {"k": "pvchart", "digits": 257}], {"k": "pvchart", "digits": 257}),
        ([{"k": "base10", "a": 538, "op": "show"}, {"k": "pvchart", "digits": 538}], {"k": "pvchart", "digits": 538, "show": "hidden"}),
        ([{"k": "base10", "a": 427, "op": "show"}, {"k": "pvchart", "digits": 427}], {"k": "pvchart", "digits": 427, "show": "hidden"}),
        ([{"k": "base10", "a": 250, "op": "show"}, {"k": "pvchart", "digits": 250}], {"k": "bundles", "tens": 25, "ones": 0}),
        ([{"k": "base10", "a": 180, "op": "show"}, {"k": "pvchart", "digits": 180}], {"k": "bundles", "tens": 18, "ones": 0}),
        ([{"k": "base10", "a": 352, "op": "show"}, {"k": "pvchart", "digits": 352}], {"k": "pvchart", "digits": 352, "show": "hidden"}),
    ],
    "exit": [
        ([{"k": "base10", "a": 345, "op": "show"}, {"k": "pvchart", "digits": 345}], {"k": "pvchart", "digits": 345, "show": "hidden"}),
        ([{"k": "base10", "a": 454, "op": "show"}, {"k": "pvchart", "digits": 454}], {"k": "pvchart", "digits": 454}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 5 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 9, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 sides (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['17 dirhams', '27 dirhams', '37 dirhams'], answer='27 dirhams', correct_when='Points to or taps 27 dirhams: 27 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 75 − 40 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 7, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'base10', 'a': 100, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 30, 300], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'base10', 'a': 234, 'op': 'show'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 one, 10 ones or 100 ones?', choices=['1 one', '10 ones', '100 ones'], answer='10 ones', correct_when='Shows 10 ones: 10 ones', tool={'k': 'base10', 'a': 10, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 + 30 + 4 with your number cards.', choices=[233, 234, 235], answer=234, correct_when='Shows 234 (number cards, arrow cards or base ten): 234 = 100 + 130 + 4', tool={'k': 'base10', 'a': 234, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16 · 226 = 200 + 10 + 16', tool={'k': 'base10', 'a': 226, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[170, 180, 190], answer=180, correct_when='Shows 180 (number cards, arrow cards or base ten): 180', tool={'k': 'base10', 'a': 180, 'op': 'show'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[140, 150, 160], answer=150, correct_when='Shows 150 (number cards, arrow cards or base ten): 150', tool={'k': 'partwhole', 'whole': 352, 'parts': [200, '?', 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[150, 160, 170], answer=160, correct_when='Shows 160 (number cards, arrow cards or base ten): 160', tool={'k': 'base10', 'a': 461, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[222, 223, 224], answer=223, correct_when='Shows 223 (number cards, arrow cards or base ten): 223', tool={'k': 'base10', 'a': 223, 'op': 'show'}),
        dict(mode='point', prompt='Point to the 2 that make 315.', correct_when='Points to 300 + 10 + 5 and 200 + 110 + 5', tool={'k': 'base10', 'a': 315, 'op': 'show'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[130, 140, 150], answer=140, correct_when='Shows 140 (number cards, arrow cards or base ten): 140', tool={'k': 'partwhole', 'whole': 243, 'parts': [100, '?', 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[160, 170, 180], answer=170, correct_when='Shows 170 (number cards, arrow cards or base ten): 170', tool={'k': 'base10', 'a': 274, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[256, 257, 258], answer=257, correct_when='Shows 257 (number cards, arrow cards or base ten): 257', tool={'k': 'base10', 'a': 257, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[120, 130, 140], answer=130, correct_when='Shows 130 (number cards, arrow cards or base ten): 130', tool={'k': 'base10', 'a': 538, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'base10', 'a': 427, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[240, 250, 260], answer=250, correct_when='Shows 250 (number cards, arrow cards or base ten): 250', tool={'k': 'base10', 'a': 250, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · 180 = 18 tens', tool={'k': 'base10', 'a': 180, 'op': 'show'}),
        dict(mode='build', prompt='Use base ten blocks to break apart 352 in 2 new ways.', correct_when='Builds it: For example 200 + 150 + 2 · 300 + 40 + 12', tool={'k': 'base10', 'a': 352, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[230, 240, 250], answer=240, correct_when='Shows 240 (number cards, arrow cards or base ten): 240', tool={'k': 'base10', 'a': 345, 'op': 'show'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both make 454.', tool={'k': 'base10', 'a': 454, 'op': 'show'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars as _stars  # noqa: E402
# decision 7: the partly worked exchange (461 = 300 + ___ + 1, the I Do 1 type) is now We Do 1
move(L, "wedo", 1, 0)



# decision 7: 3 ★ problems of one type in a row (exchange 1 hundred: ___ = 100 + ___ + ___): 274, 538 and a new 365
move(L, "youdo", 1, 0)          # 274
move(L, "youdo", 3, 1)          # 538 (was ★★)
_stars(L["youdo"][1], 1); _stars(L["youdo"][2], 2); _stars(L["youdo"][3], 2)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Complete.", work=ex(365, {0: 200, 2: 5}), a="160"),
            dict(intro="In this problem the hundreds part is 200.", steps=["365 = 300 + 60 + 5.", "Move 100 into the tens.", "60 + 100 = 160. Write 160."],
                 point="★ Exchange 1 hundred.", tell="“The 100 goes into the tens.”", ell="Frame: “1 hundred is 10 tens.”", tier2="Use blocks: swap 1 flat for 10 rods.",
                 watch="Writing 60. Response: “Add the parts. Is it 365?”",
                 stuck="Reteach the prerequisite: 1 hundred is 10 tens. Lay 10 rods on a flat, then swap.", tools=[PV(365)]),
            dict(concrete=["Build 365: 3 flats, 6 rods, 5 cubes.", "Swap 1 flat for 10 rods: 2 flats, 16 rods, 5 cubes."], visual=["Write 200 + 160 + 5."],
                 say="“16 tens is 160.”", tools=[{"k": "base10", "a": 365, "op": "show"}]),
            best=[{"k": "base10", "a": 365, "op": "show"}, {"k": "pvchart", "digits": 365, "show": "hidden"}, {"k": "arrowcards", "n": 365, "split": True}],
            tools=([{"k": "base10", "a": 365, "op": "show"}, {"k": "pvchart", "digits": 365}], {"k": "pvchart", "digits": 365, "show": "hidden"}),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 160, 260], answer=160, correct_when='Shows 160 (number cards, arrow cards or base ten): 160', tool={'k': 'base10', 'a': 365, 'op': 'show'}),
            at=2)
_H = "Reteach the prerequisite: 1 hundred is 10 tens. Lay 10 rods on a flat, then swap."
_T = "Reteach the prerequisite: 1 ten is 10 ones. Swap a rod for 10 cubes."
_P = "Reteach the prerequisite: add the parts back. Build each part with base 10 and count the whole."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count in 100s with flats."), (None, "Reteach the prerequisite: the order of the places. Put digit cards on an H T O chart.")],
    "ido": [(None, _H), (None, _T), (None, "Reteach the prerequisite: count rods in 10s past 100: 10 rods are 100, then 110, 120 ...")],
    "wedo": [(None, _H), (None, _P), (None, "Reteach the prerequisite: count rods in 10s past 100."), (None, _P)],
    "youdo": [(None, _H), (None, _H), (None, None), (None, _P), (None, "Reteach the prerequisite: 10 rods make a hundred. Swap 10 rods for a flat first."), (None, _T),
              (None, "Reteach the prerequisite: count rods in 10s past 100."), (None, "Reteach the prerequisite: tens and ones are different. Show 18 rods and 18 cubes."), (None, _H)],
    "exit": [("“Read it yourself. Move 100 into the tens.”", _H), ("“Read it yourself. Add each side.”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ exchange problems
