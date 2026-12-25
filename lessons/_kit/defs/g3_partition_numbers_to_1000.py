"""G3 · Break apart numbers to 1,000.
Sources: WRM Y4 Autumn Block 1 Step 2 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). MW4K core sheets for this step: Place Value 37 (expanded form),
28 (value of the underlined digit). Pictures are redrawn: base-10 and counters in place value order for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb04 import eqs
from defs._yb04 import gd as _gd, upgrade, W, vis, fr, big  # noqa: E402  (24 Nov design: intro, steps and tools added below)

def ns(n, k=3, given=None):
    """number sentence: n = ___ + ___ + ___ (given = {index: value} fills some parts)."""
    given = given or {}
    parts = [str(given[i]) if i in given else BOX for i in range(k)]
    return eqs(f"{n} = " + " + ".join("[]" if p == BOX else p for p in parts))

HTO = eqs("[] hundreds [] tens [] ones", fs=30, bw=60, bh=46)

L = dict(
    id="G3_Partition_numbers_to_1000", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat", "rod", "cube"],
    grade="Grade 3",
    title="Break apart numbers to 1,000",
    ican="I can break apart a 3-digit number into hundreds, tens and ones.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 4 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=eqs("47 = [] + 40", ar=1.6), a="7", slide="47 = ___ + 40"),
        dict(q=f'Complete. <div class="vis">{svg.part_whole(93, [90, None], r=26)}</div>', a="3", slide="93 = 90 + ___"),
        dict(q=f'Circle what the <b>3</b> is worth in 38.{choices([3, 30])}', a="30", slide="What is the 3 worth in 38?  3 or 30?"),
    ],
    intro=dict(
        vocab=[("partition", "split into parts"), ("hundreds, tens, ones", "the 3 places"), ("place holder", "a 0 that keeps a place")],
        svg=svg.base10_hto(2, 5, 9, s=9),
        rule="Count the hundreds, then the tens, then the ones. Write the value of each part.",
        stem="___ hundreds, ___ tens, ___ ones. ___ = ___ + ___ + ___",
    ),
    ido=[
        dict(prompt="Break apart 259.", svg=svg.base10_hto(2, 5, 9), work=HTO + ns(259), a="2 hundreds, 5 tens, 9 ones. 259 = 200 + 50 + 9",
             notes="DO: Point to each group. SAY: '2 hundreds, 5 tens, 9 ones.' Then write the VALUES: 'The 2 is worth 200.' Write 259 = 200 + 50 + 9. ASK: 'What is the 5 worth?' (50, not 5)."),
        dict(prompt="Break apart 182. Complete the part-whole model.", svg=svg.part_whole(182, [None, None, None]), work=ns(182),
             a="100, 80, 2. 182 = 100 + 80 + 2",
             notes="DO: Write 182 in the whole. SAY: 'The whole is 182. The parts are the hundreds, tens and ones.' Fill 100, 80, 2, then the number sentence."),
        dict(prompt="Break apart 609.", svg=svg.pv_chart(6, 0, 9, "digits"), work=ns(609, 2), a="609 = 600 + 9",
             notes="THINK ALOUD: '6 hundreds is 600. 0 tens: there are no tens. 9 ones is 9.' SAY: 'The zero is a place holder. It keeps the tens place.' Write 609 = 600 + 9, not 600 + 0 + 9."),
    ],
    wedo=[
        dict(prompt="Put the counters in order. Break apart 425.", svg=svg.pv_counters(4, 2, 5, jumble=True), work=ns(425), a="425 = 400 + 20 + 5",
             notes="ASK: 'Which counters are hundreds?' Sort them first: 100s, then 10s, then 1s. Count each group, then write the values."),
        dict(prompt="Complete the part-whole model.", svg=svg.part_whole(735, [700, None, None]), work=ns(735, 3, {0: 700}), a="30 and 5. 735 = 700 + 30 + 5",
             notes="ASK: 'What is the 3 worth? What is the 5 worth?' Partners say the stem together."),
        dict(prompt="Write the number shown. Break it apart.", svg=svg.pv_chart(6, 3, 1), work=eqs("[] hundreds [] tens [] ones", "[] = [] + [] + []", fs=30, bw=60, bh=46),
             a="6 hundreds, 3 tens, 1 one. 631 = 600 + 30 + 1",
             notes="Count each column. SAY: 'There are 6 hundreds, 3 tens and 1 one. The number is 631.' Then the values."),
        dict(prompt="Break apart 283.", svg=svg.base10_hto(2, 8, 3), work=ns(283, 3, {0: 200}), a="283 = 200 + 80 + 3",
             notes="Cold call: 'How many tens? What are 8 tens worth?' (80). Students write, then show."),
    ],
    youdo=[
        dict(stars=1, prompt="Break apart 364.", svg=svg.base10_hto(3, 6, 4), work=ns(364, 3, {0: 300}), a="364 = 300 + 60 + 4"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=svg.part_whole(491, [400, None, None]), work=ns(491), a="491 = 400 + 90 + 1"),
        dict(stars=1, prompt="Write the number shown. Break it apart.", svg=svg.pv_counters(2, 1, 6), work=eqs("[] = [] + [] + []"),
             a="216 = 200 + 10 + 6"),
        dict(stars=2, prompt="Complete.", work=eqs("328 = [] + 20 + 8", "249 = 200 + [] + 9", "804 = [] + 4"),
             a="300 · 40 · 800"),
        dict(stars=2, prompt="Write the number shown. Break it apart.", svg=svg.pv_chart(5, 0, 7), work=eqs("[] = [] + []"),
             a="507 = 500 + 7"),
        dict(stars=2, prompt="Nasser says 435 = 4 + 3 + 5. Is Nasser correct?", svg=svg.speech("Nasser", "435 = 4 + 3 + 5", 200),
             work=yes_no() + ns(435), a="No. 435 = 400 + 30 + 5"),
        dict(stars=3, prompt="Use all 3 cards. Make a number greater than 500. Break it apart.", svg=svg.digit_cards([3, 8, 6]),
             work=eqs("[] = [] + [] + []"), a="e.g. 638 = 600 + 30 + 8 (or 683, 836, 863)"),
        dict(stars=3, prompt="Find the missing numbers.", work=eqs("[] = 900 + 40", "[] = 700 + 5", "[] = 60 + 3 + 200"),
             a="940 · 705 · 263"),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 486.", work=ns(486), a="486 = 400 + 80 + 6"),
        dict(wide=True, prompt="Complete.", work=eqs("250 = 200 + []", "405 = 400 + []"), a="50 · 5"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 2 · Break apart numbers to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1F_OXmKwJirkpXt92Ix2D-oQbNIiLBUz5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 3-digit number splits by place value into hundreds, tens and ones: “___ hundreds, ___ tens, ___ ones → ___ = ___ + ___ + ___.”</p>
<div class="dnm"><b>Do not miss:</b> each digit's value depends on its place (300, not 3). A zero holds an empty place: 304 = 300 + 4.</div>
<h4>Key model</h4><p>Base-10 blocks, then the part-whole model, then the number sentence.</p>
<h4>Avoid</h4><p>Comparing and ordering numbers. They are later steps. Do not skip the concrete base-10 stage.</p>""",
    "Warm-up": "",  # set by upgrade() below
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart a 2-digit number: 47 = ___ + 40.</li><li>Part-whole with 2 parts: 93 = 90 + 3.</li><li>Value of a digit: the 3 in 38 is worth 30.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot do 47 = ___ + 40 or the 93 part-whole, 2-digit breaking apart is not secure and 3-digit breaking apart will not land. Run the instructional assistant pre-teach first: build 542 and 301 in base-10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split into parts</li><li><b>hundreds, tens, ones</b> = the three places</li><li><b>place holder</b> = a 0 that keeps a place</li></ul>
<h4>Teacher words</h4><ul><li>“How many hundreds? How many tens? How many ones?”</li><li>“What is the 3 worth here?” (300, not 3)</li><li>“Now write the value of each part.”</li></ul>
<h4>Routine</h4><p>Build it, say it (H, T, O), write the values, check. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build the number in base-10.</li><li>Say: “___ hundreds, ___ tens, ___ ones.”</li><li>Write the values: 200 + 50 + 9.</li><li>Draw the part-whole model.</li><li>Then the tricky case: the place-holder zero (609).</li></ol>
<h4>Watch for</h4><ul><li><b>423 = 4 + 2 + 3:</b> build it. “Is that 4, or 4 hundreds?”</li><li><b>304 = 300 + 0 + 4:</b> “0 tens adds nothing. Write 300 + 4.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A builds or points, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Parts matched by position, not value:</b> color-match block, part and value.</li><li><b>“423 has 20 tens”:</b> point to the tens column. “2 tens = 20.”</li></ul>
<h4>If stuck</h4><p>Drop to a simpler number (231) or only hundreds and ones (208), then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base-10 and the place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build, say H/T/O, write the number sentence. Leave the ★★★ digit cards until the standard form is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>486 = 400 + 80 + 6. Shows: standard way to break apart and number sentence.</li><li>250 = 200 + 50 and 405 = 400 + 5. Shows: two-part way to break apart and the place-holder 0.</li></ul>
<h4>Show call</h4><p>Show 304 = 300 + 0 + 4: “Is this the best way? How can Nasser improve it?” (300 + 4)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ hundreds, ___ tens, ___ ones. ___ = ___ + ___ + ___”</p><h4>Support</h4><p>Keep base-10, place value counters and a place value chart on the tables.</p>""",
}
L["learn_guide"] = _gd(point="Break apart means split into parts: hundreds, tens and ones.", ell="Pre-teach 3 words only: break apart, hundreds / tens / ones, place holder. Say each word, students repeat, point to the blocks.",
                       student="“___ hundreds, ___ tens, ___ ones. ___ = ___ + ___ + ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the number in base-10 before writing anything. Keep the blocks on the desk.")
for p, g in zip(L["prereq"], [
    _gd(point="Break apart a 2-digit number into tens and ones.", say="“47 is 4 tens and 7 ones. 40 and what?”",
        ell="Frame: “47 is 40 and ___.” Point to the tens digit, then the ones digit.",
        tier2="Build 47 with 4 rods and 7 cubes.",
        watch="Writing 4 (the tens digit). Response: “40 is already there. How many ones are left?”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (build 542 and 301 in base-10) before the main lesson."),
    _gd(point="A part-whole model splits the whole into its parts.", say="“The whole is 93. One part is 90. What is the other part?”",
        ell="Point: “whole” (top), “part” (bottom). Students point and repeat.",
        tier2="Build 93 with rods and cubes; move 9 rods to one circle, the cubes to the other.",
        watch="Writing 93 in a part circle. Response: “93 is the whole. The parts are smaller.”"),
    _gd(point="A digit's value depends on its place.", say="“Is the 3 worth 3 or 30?”",
        ell="Forced choice first, then the reason: “The 3 is in the tens place.”",
        tier2="Show 38 with 3 rods and 8 cubes; point to the rods for the 3.",
        watch="Choosing 3 (reading the digit, not its value). Response: “The 3 is in the tens place. 3 tens is…?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count hundreds, then tens, then ones. Then write the values.", say="“2 hundreds, 5 tens, 9 ones. The 2 is worth 200.”", student="“259 = 200 + 50 + 9.”",
        ell="Point to each group before you say its value; students echo.",
        tier2="Students build 259 with real flats, rods and cubes beside the picture.",
        watch="Writing 2 + 5 + 9: “Is that 2, or 2 hundreds?”"),
    _gd(point="Show it as a part-whole model: whole on top, three parts below.", say="“The whole is 182. The parts are 100, 80 and 2.”",
        ell="Frame: “The whole is ___. The parts are ___, ___ and ___.” Choral, then partner.",
        tier2="Color-match: hundreds part green, tens yellow, ones red.",
        watch="Matching parts by position, not value. Response: “Which part is the hundreds? Put the biggest first.”"),
    _gd(point="Place-holder zero: 0 tens, so the tens part is missing.", say="“There are no tens. What holds the tens place?” (the zero)", student="“The zero is a place holder. There are no tens.”",
        ell="Pre-teach “place holder” with a hand holding an empty seat. Students repeat “no tens”.",
        tier2="Show an empty tens column on the place value chart; put a 0 card in it.",
        watch="Writing 600 + 0 + 9 as the final answer. Response: “0 tens adds nothing. Write 600 + 9.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Parts are not always in value order. Sort the counters first.", say="“Which counters are hundreds? Move them together.”",
        ell="Teach “sort” with a two-hand moving gesture. Frame: “These are the ___ counters.”",
        tier2="Students move real counters into a place value chart.",
        watch="Counting every counter as 1 (11 counters is not 11). Response: “Read the number on the counter. What is it worth?”"),
    _gd(point="Find the missing parts from the digits.", say="“What is the 3 worth? What is the 5 worth?”",
        ell="Partners say the stem together, then one alone.",
        tier2="Build 735 in base-10 and point to the 3 rods before writing 30.",
        watch="Writing 3 and 5 instead of 30 and 5. Response: “The 3 is in the tens place. 3 tens is 30.”"),
    _gd(point="Read a place value chart: count each column.", say="“How many hundreds? Tens? Ones? The number is…”", student="“There are 6 hundreds, 3 tens and 1 one. The number is 631.”",
        ell="Point to each column heading and say it; students echo “hundreds, tens, ones”.",
        tier2="Cover all but the current column.",
        watch="“631 has 30 tens”: point to the tens column. “3 tens = 30.”"),
    _gd(point="Read base-10: flats, rods, cubes.", say="“What are 8 tens worth?” (80)",
        ell="Cold call the stem: “There are ___ tens. They are worth ___.”",
        tier2="Count the rods in tens with a finger: 10, 20 … 80.",
        watch="Writing 8 for the tens part. Response: “8 rods. Count them in tens.”",
        stuck="Drop to a simpler number (231), then come back."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Base-10 to number sentence.",
        steps="1. Count the flats: 3 hundreds = 300. 2. Count the rods in tens: 60. 3. Count the cubes: 4. 4. Write 364 = 300 + 60 + 4.",
        tell="“Write what each part is worth, not just the digit.”",
        ell="Say the stem before writing: “3 hundreds, 6 tens, 4 ones.”",
        tier2="Build it with real blocks first.",
        watch="Writing 3 + 6 + 4. Response: “Is the 3 worth 3 or 300?”"),
    _gd(point="Part-whole: the 400 part is given.",
        steps="1. The whole is 491. 2. The hundreds part is 400. 3. The 9 is in the tens place: 90. 4. The ones part is 1.",
        tell="“Look at each digit's place before you write its part.”",
        ell="Frame: “The 9 is worth ___. The 1 is worth ___.”",
        tier2="Point to each digit in 491 and say its place name before writing.",
        watch="Writing 9 and 1 instead of 90 and 1. Response: “The 9 is in the tens place.”"),
    _gd(point="Read the counters, then break apart.",
        steps="1. Count the 100 counters: 200. 2. Count the 10 counters: 10. 3. Count the 1 counters: 6. 4. Write 216 = 200 + 10 + 6.",
        tell="“Each counter has a number on it. Count what they are worth, not how many there are.”",
        ell="Frame: “There are ___ hundreds, ___ ten and ___ ones.”",
        tier2="Move the counters onto a place value chart, one column each.",
        watch="Writing the number of counters (9) as the number. Response: “What does this counter say? 100.”"),
    _gd(point="★★ Missing parts, including 804 = 800 + 4.",
        steps="1. Read the whole. 2. Look at the parts you have. 3. Find the missing place. 4. Write that digit's value.",
        tell="“Look out for 804. There are no tens, so there are only 2 parts.”",
        ell="Frame: “The missing part is the ___. It is worth ___.”",
        tier2="Build each number in base-10 and cover the parts already written.",
        watch="804 = 8 + 4: “What is the 8 worth?”"),
    _gd(point="★★ Empty tens column: 507 = 500 + 7.",
        steps="1. Count the hundreds: 500. 2. Count the tens: none, so 0. 3. Count the ones: 7. 4. Write 507 = 500 + 7.",
        tell="“The tens column is empty. You still need a 0 to hold its place in the number.”",
        ell="Students say “no tens” and point to the empty column before writing.",
        tier2="Put a 0 card in the empty tens column, then read the number.",
        watch="Writing 57 (missing the place holder). Response: “Are there any tens? What holds the tens place?”", reveals="Whether the student understands the zero holds the tens place."),
    _gd(point="★★ Nasser writes digits, not values.", student="“Nasser is wrong. The 4 is worth 400.”",
        steps="1. Add Nasser's parts: 4 + 3 + 5 = 12. 2. Is 12 the same as 435? 3. Write each value: 400, 30, 5. 4. 435 = 400 + 30 + 5.",
        tell="“Check Nasser: add the parts. Do they make 435?”",
        ell="Frame: “Nasser is not correct because the 4 is worth ___.”",
        tier2="Build 435 with base-10 and point to the 4 flats.",
        watch="Agreeing with Nasser. Response: “Add 4 + 3 + 5. Is that 435?”",
        reveals="Value versus digit."),
    _gd(point="★★★ Make a number, then break it apart.",
        steps="1. Choose a hundreds digit 6 or 8 (greater than 5). 2. Put the other two cards after it. 3. Write the number. 4. Break it apart.",
        tell="“Greater than 500 means the first card must be bigger than 5.”",
        ell="Pre-teach “greater than” with a big-hands gesture. Frame: “I made ___. ___ = ___ + ___ + ___.”",
        tier2="Give the real digit cards to move onto a place value chart.",
        watch="Breaking apart the cards (3 + 8 + 6) instead of the number. Response: “Make your number first. Then what is each digit worth?”", reveals="Can choose an order and break apart the new number. Skip if overloaded."),
    _gd(point="★★★ Put the parts back together, even out of order.",
        steps="1. Find the hundreds part. 2. Find the tens part. 3. Find the ones part. 4. Write the digits in order: H, T, O.",
        tell="“The parts can be in any order. The hundreds always go first in the number.”",
        ell="Frame: “___ hundreds, ___ tens, ___ ones makes ___.”",
        tier2="Build each part with counters on a place value chart, then read the number.",
        watch="263 written as 632 (parts not in value order): “Which part is the hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Break apart 486 into hundreds, tens and ones.",
        ell="Read the task aloud once; point to “break apart”.",
        tier2="Place value chart on the desk; no blocks, no prompting.",
        watch="Writing 4 + 8 + 6. Note who writes digits, not values.",
        reveals="Standard way to break apart and number sentence: 400 + 80 + 6."),
    _gd(point="Two-part ways to break apart: 250 = 200 + 50, 405 = 400 + 5.",
        ell="Read both sentences aloud once.",
        tier2="No adult prompting.",
        watch="Writing 405 = 400 + 50 or 250 = 200 + 5. Note it for tomorrow.",
        reveals="The place-holder zero. Students who write 405 = 400 + 50 need tomorrow's pre-teach."),
]): p["guide"] = g


# ---------- 24 Nov design (year batch yb04): spaced 4-box warm-up, student line, intro, steps and tools on every note ----------
from lessons import money_svg  # noqa: E402
PV = lambda n: {"k": "pvchart", "digits": n}
PWT = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
upgrade(L, warm4=[
    W(big("63 − 28 ="), "35", "63 − 28 = ___", "Add and subtract", "fluency", calc=True),
    W(f'Find half of 16.{big(f"Half of 16 = {BOX}")}', "8", "Half of 16 = ___", "Fractions", "last week"),
    W(f'Write the total.{vis(money_svg([1], [25], grade="Grade 2"))}{fr(f"QR {BOX} and {BOX} dh")}', "QR 1 and 25 dh", "A QR 1 note and a 25 dh coin. Total = QR ___ and ___ dh",
      "Money", "last month"),
    W(f'Circle the longer length.{choices(["45 cm", "1 m"])}', "1 m", "Circle the longer length: 45 cm or 1 m.", "Measurement", "last term"),
], student_intro="In this lesson we will break apart 3-digit numbers into hundreds, tens and ones.",
   warm_tier2="Read the boxes aloud. Have a 100 square, fraction strips, play QR notes and coins, and a meter stick.",
   learn=dict(intro="In this lesson we will break apart numbers to 1,000."),
   extra={
    "prereq": [
        dict(intro="In this problem we break apart 47.", steps=["47 is 4 tens and 7 ones.", "4 tens = 40.", "Write 7."], tools=[PWT(47, [40, 7]), PV(47)]),
        dict(intro="In this problem we find the missing part of 93.", steps=["The whole is 93.", "One part is 90.", "93 − 90 = 3."], tools=[PWT(93, [90, "?"])]),
        dict(intro="In this problem we find what the 3 is worth in 38.", steps=["Find the place of the 3: tens.", "3 tens = 30.", "Circle 30."], tools=[PV(38)]),
    ],
    "ido": [
        dict(intro="In this problem we break apart 259.", steps=["Count the hundreds: 2. Worth 200.", "Count the tens: 5. Worth 50.", "Count the ones: 9.", "Write 259 = 200 + 50 + 9."],
             tools=[PV(259), PWT(259, [200, 50, 9])]),
        dict(intro="In this problem we break apart 182 in a part-whole model.", steps=["Write the whole: 182.", "Hundreds part: 100.", "Tens part: 80. Ones part: 2.", "Write the number sentence."],
             tools=[PWT(182, [100, 80, 2])]),
        dict(intro="In this problem we break apart 609. There are no tens.", steps=["6 hundreds = 600.", "0 tens: nothing to write.", "9 ones = 9.", "Write 609 = 600 + 9."],
             tools=[PV(609)]),
    ],
    "wedo": [
        dict(intro="In this problem we sort the counters and break apart 425.", steps=["Sort: hundreds, tens, ones.", "Count each group: 4, 2, 5.", "Write the values: 400 + 20 + 5."], tools=[PV(425)]),
        dict(intro="In this problem we complete the part-whole model for 735.", steps=["The 7 is worth 700.", "The 3 is worth 30.", "The 5 is worth 5."], tools=[PWT(735, [700, "?", "?"])]),
        dict(intro="In this problem we read the place value chart and break apart the number.", steps=["Count each column: 6, 3, 1.", "The number is 631.", "Write 600 + 30 + 1."], tools=[PV(631)]),
        dict(intro="In this problem we break apart 283.", steps=["2 hundreds = 200.", "8 tens = 80.", "3 ones = 3."], tools=[PV(283), PWT(283, [200, 80, 3])]),
    ],
    "youdo": [
        dict(intro="In this problem we break apart 364.", tools=[PV(364)]),
        dict(intro="In this problem we complete the part-whole model for 491.", tools=[PWT(491, [400, "?", "?"])]),
        dict(intro="In this problem we write the number shown by counters and break it apart.", tools=[PV(216)]),
        dict(intro="In this problem we find the missing parts.", tools=[PV(328), PV(804)]),
        dict(intro="In this problem we read a chart with no tens and break apart the number.", tools=[PV(507)]),
        dict(intro="In this problem we check Nasser: 435 = 4 + 3 + 5.", tools=[PV(435), PWT(435, [400, 30, 5])]),
        dict(intro="In this problem we make a number greater than 500 with 3 cards.", tools=[PV(638)]),
        dict(intro="In this problem we find the numbers from their parts.", tools=[PV(940), PV(705), PV(263)]),
    ],
    "exit": [
        dict(intro="In this problem we break apart 486.", steps=["400 + 80 + 6."], tools=[PV(486)]),
        dict(intro="In this problem we break apart 250 and 405 into 2 parts.", steps=["250 = 200 + 50.", "405 = 400 + 5."], tools=[PV(250), PV(405)]),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem, warm-up guides with tools ----------
from lessons import _gd as _gd0  # noqa: E402
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def SP(n, h, t, o, extra=None):
    """support card: break apart n with base 10 (h hundreds, t tens, o ones)."""
    parts = " + ".join(str(v) for v in (h * 100, t * 10, o) if v)
    return S([f"Build {n} with base 10: {h} flats, {t} rods, {o} cubes.", "Put the flats, the rods and the cubes in 3 groups.", f"Say: {h} hundreds, {t} tens, {o} ones."] + ([extra] if extra else []),
             [f"Write {n} in a place value chart.", "Draw an arrow down from each digit. Write its value.", f"{n} = {parts}"],
             "“Each digit is worth its place: the hundreds digit is hundreds, not ones.”", "Use arrow cards: put the cards on top of each other to make the number.",
             [PV(n), PWT(n, [v for v in (h * 100, t * 10, o) if v])])


_SUP = {
    "prereq": [
        S(["Build 47 with 4 rods and 7 cubes.", "Move the 4 rods away: 40. The cubes left: 7."], ["Draw 4 tens and 7 ones.", "Ring the tens: 40. Ring the ones: 7."],
          "“47 is 40 and 7.”", "Use arrow cards 40 and 7.", [PWT(47, [40, 7])]),
        S(["Build 93 with 9 rods and 3 cubes.", "Put the 9 rods in one circle: 90. The cubes in the other: 3."], ["Draw the part-whole model. Write 90 and 3."],
          "“The whole is 93. 90 and 3 make 93.”", "Count on from 90 to 93.", [PWT(93, [90, "?"])]),
        S(["Build 38 with 3 rods and 8 cubes.", "Count the rods in tens: 10, 20, 30."], ["Write 38 in a T O chart.", "The 3 is under T: 3 tens = 30."],
          "“The 3 is in the tens place. It is worth 30.”", "Ask: “Is it 3 cubes or 3 rods?”", [PV(38)]),
    ],
    "ido": [SP(259, 2, 5, 9), SP(182, 1, 8, 2), SP(609, 6, 0, 9, "There are no rods: the tens place is 0.")],
    "wedo": [SP(425, 4, 2, 5, "Sort the counters into 3 piles first: 100s, 10s, 1s."), SP(735, 7, 3, 5), SP(631, 6, 3, 1), SP(283, 2, 8, 3)],
    "youdo": [
        SP(364, 3, 6, 4), SP(491, 4, 9, 1), SP(216, 2, 1, 6, "Read the number on each counter: 100, 10 or 1."),
        S(["Build 328, 249 and 804 with base 10.", "Cover the parts that are written. What is left?"], ["Write each number in a place value chart.", "Find the place that is missing."],
          "“The missing part is the place that is not written yet.”", "804 has no tens: only 2 parts.", [PV(328), PV(249), PV(804)]),
        SP(507, 5, 0, 7, "There are no rods: put a 0 card in the tens."),
        S(["Build 435 with base 10: 4 flats, 3 rods, 5 cubes.", "Build Nasser's 4 + 3 + 5 with cubes: only 12."], ["Write 435 in a place value chart.", "Write the value of each digit: 400, 30, 5."],
          "“Nasser wrote the digits, not their values. 4 + 3 + 5 is 12, not 435.”", "Ask: “Is the 4 worth 4 or 400?”", [PV(435), PWT(435, [400, 30, 5])]),
        S(["Put the 3 cards on a place value chart.", "Put 6 or 8 in the hundreds: then the number is greater than 500.", "Build it with base 10 and break it apart."],
          ["Write the number in the chart.", "Write each digit's value."], "“Greater than 500: the hundreds digit must be 6 or 8.”", "Make 638 first, then try another.", [PV(638), PWT(638, [600, 30, 8])]),
        S(["Build each part with base 10: 900 and 40.", "Put the parts on a chart: hundreds, then tens, then ones.", "Read the number."],
          ["Write each part under its place in a chart.", "Write 0 in an empty place: 705."], "“The parts can be in any order. The hundreds go first in the number.”",
          "Do 900 + 40 first.", [PV(940), PV(705), PV(263)]),
    ],
    "exit": [
        S(["Build 486 with base 10."], ["Write 486 in a place value chart."], "“Each digit is worth its place.”", "Exit ticket: support only after the student tries alone.", [PV(486)]),
        S(["Build 250 and 405 with base 10."], ["Write each number in a place value chart."], "“A 0 means no tens or no ones.”", "Exit ticket: support only after the student tries alone.", [PV(250), PV(405)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd0(support=_s)

L["warm4_guides"] = [
    _gd0(intro="In this box we subtract 28 from 63.", steps=["Ones: 3 − 8? Exchange 1 ten for 10 ones.", "13 − 8 = 5.", "5 tens − 2 tens = 3 tens.", "Write 35."],
         point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “63 − 28 = ___.”", tier2="Give base 10 blocks to make 63.",
         watch="Writing 45 (8 − 3). Response: “Top number first: 3 − 8. Exchange.”",
         tools=[{"k": "column", "op": "-", "a": 63, "b": 28}, {"k": "numberline", "from": 30, "to": 65, "step": 5, "marks": [63], "jumps": [[63, 43, "−20"], [43, 35, "−8"]]}],
         support=S(["Make 63 with 6 rods and 3 cubes.", "Exchange 1 rod for 10 cubes.", "Take away 2 rods and 8 cubes: 35."], ["Jump back 20 from 63, then 8."],
                   "“Not enough ones: exchange a ten.”", "Do 63 − 20 first.", [{"k": "bundles", "tens": 6, "ones": 3}])),
    _gd0(intro="In this box we find half of 16.", steps=["Half means 2 equal groups.", "Share 16 into 2 groups.", "Write 8."], point="Half of 16 is one of 2 equal parts: 8 + 8 = 16.",
         ell="Frame: “Half of 16 is ___.”", tier2="Give 16 counters.", watch="Writing 32 (double). Response: “Half is smaller.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}],
         support=S(["Share 16 counters into 2 groups, 1 at a time.", "Count 1 group: 8."], ["Draw a bar of 16 split into 2 equal parts."], "“Half means 2 equal parts.”",
                   "Double 8 to check.", [{"k": "counters", "n": 16, "rows": 8}])),
    _gd0(intro="In this box we find a money total.", steps=["The note is QR 1.", "The coin is 25 dh.", "Write QR 1 and 25 dh."],
         point="Count riyals and dirhams apart: 100 dh make QR 1.", ell="Frame: “It is QR ___ and ___ dh.”", tier2="Give a play QR 1 note and a 25 dh coin.",
         watch="Writing QR 26. Response: “The note is riyals; the coin is dirhams.”", tools=[{"k": "coins", "bills": [1], "coins": [25], "grade": "Grade 2"}],
         support=S(["Hold the QR 1 note and the 25 dh coin.", "Say: 1 riyal and 25 dirhams."], ["Draw the note and the coin. Write QR 1 under the note and 25 dh under the coin."],
                   "“Riyals and dirhams are counted apart.”", "Swap the note for 100 dh coins to see QR 1 = 100 dh.", [{"k": "coins", "bills": [1], "coins": [25], "grade": "Grade 2"}])),
    _gd0(intro="In this box we compare 45 cm and 1 m.", steps=["1 m is 100 cm.", "Compare 45 cm and 100 cm.", "Circle 1 m."], point="To compare lengths, use the same unit: 1 m = 100 cm.",
         ell="Frame: “1 m is longer than 45 cm.”", tier2="Give a meter stick.", watch="Circling 45 cm (45 is more than 1). Response: “1 m is 100 cm.”",
         tools=[{"k": "ruler", "unit": "cm", "length": 30}, {"k": "compare", "a": 45, "b": 100}],
         support=S(["Hold a meter stick next to a 45 cm strip.", "Which is longer? The meter stick."], ["Draw a bar of 100 cm and a bar of 45 cm."], "“1 m is 100 cm. 100 is greater than 45.”",
                   "Measure your arm in cm first.", [{"k": "compare", "a": 45, "b": 100}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 63, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 63, "b": 28}, {"k": "numberline", "from": 30, "to": 65, "step": 5, "marks": [63], "jumps": [[63, 43, "−20"], [43, 35, "−8"]]}],
        [{"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}, {"k": "array", "rows": 2, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share", "answer": 8}],
        [{"k": "coins", "bills": [1], "coins": [25], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 130, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 25 dh", "?"]], "answers": [125]}],
        [{"k": "ruler", "unit": "cm", "length": 30}, {"k": "compare", "a": 45, "b": 100}, {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "ends", "marks": [45, 100]}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 47, "parts": [40, 7]}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 47, "split": True}],
        [{"k": "partwhole", "whole": 93, "parts": [90, "?"]}, {"k": "arrowcards", "n": 93, "split": True}, {"k": "barmodel", "mode": "partwhole", "whole": 93, "parts": [90, "?"]}],
        [{"k": "pvchart", "digits": 38}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 38, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 259}, {"k": "base10", "a": 259, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 259, "split": True}],
        [{"k": "partwhole", "whole": 182, "parts": [100, 80, 2]}, {"k": "base10", "a": 182, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 182, "split": True}],
        [{"k": "pvchart", "digits": 609}, {"k": "base10", "a": 609, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 609, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 425}, {"k": "base10", "a": 425, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 425, "split": True}],
        [{"k": "partwhole", "whole": 735, "parts": [700, "?", "?"]}, {"k": "base10", "a": 735, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 735, "split": True}],
        [{"k": "pvchart", "digits": 631}, {"k": "base10", "a": 631, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 631, "split": True}],
        [{"k": "pvchart", "digits": 283}, {"k": "base10", "a": 283, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 283, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 364}, {"k": "base10", "a": 364, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 364, "split": True}],
        [{"k": "partwhole", "whole": 491, "parts": [400, "?", "?"]}, {"k": "base10", "a": 491, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 491, "split": True}],
        [{"k": "pvchart", "digits": 216}, {"k": "base10", "a": 216, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 216, "split": True}],
        [{"k": "pvchart", "digits": 328}, {"k": "base10", "a": 328, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 328, "split": True}],
        [{"k": "pvchart", "digits": 507}, {"k": "base10", "a": 507, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 507, "split": True}],
        [{"k": "pvchart", "digits": 435}, {"k": "base10", "a": 435, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 435, "split": True}],
        [{"k": "pvchart", "digits": 638}, {"k": "base10", "a": 638, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 638, "split": True}],
        [{"k": "pvchart", "digits": 940}, {"k": "base10", "a": 940, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 940, "split": True}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 486}, {"k": "base10", "a": 486, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 486, "split": True}],
        [{"k": "pvchart", "digits": 250}, {"k": "base10", "a": 250, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 250, "split": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 63, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 63, "b": 28}),
        ({"k": "sharemat", "total": 16, "groups": 2, "mode": "share", "answer": 8}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}),
        ({"k": "coins", "bills": [1], "coins": [25], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 130, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"]], "label": "dh"}),
        ({"k": "compare", "a": 45, "b": 100}, {"k": "ruler", "unit": "cm", "length": 30}),
    ],
    "prereq": [
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 47, "parts": [40, 7]}),
        ({"k": "partwhole", "whole": 93, "parts": [90, "?"]}, {"k": "partwhole", "whole": 93, "parts": [90, "?"]}),
        ({"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 38}),
    ],
    "ido": [
        ({"k": "base10", "a": 259, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 259}),
        ({"k": "base10", "a": 182, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 182}),
        ({"k": "base10", "a": 609, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 609}),
    ],
    "wedo": [
        ({"k": "base10", "a": 425, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 425}),
        ({"k": "base10", "a": 735, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 735}),
        ({"k": "base10", "a": 631, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 631}),
        ({"k": "base10", "a": 283, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 283}),
    ],
    "youdo": [
        ({"k": "base10", "a": 364, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 364}),
        ({"k": "base10", "a": 491, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 491}),
        ({"k": "base10", "a": 216, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 216}),
        ({"k": "pvchart", "digits": 328}, {"k": "pvchart", "digits": 328}),
        ({"k": "base10", "a": 507, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 507}),
        ({"k": "base10", "a": 435, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 435}),
        ({"k": "pvchart", "digits": 638}, {"k": "pvchart", "digits": 638}),
        ({"k": "pvchart", "digits": 940}, {"k": "pvchart", "digits": 940}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 486}, {"k": "pvchart", "digits": 486}),
        ({"k": "pvchart", "digits": 250}, {"k": "pvchart", "digits": 250}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_B = lambda n: [{"k": "pvchart", "digits": n}, {"k": "base10", "a": n, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": n, "split": True}]
_T = lambda n: ({"k": "base10", "a": n, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": n})
# decision 7: a partly worked We Do 1 (the I Do 1 type): the hundreds, tens and ones are counted; students write the values
add_problem(L, "wedo", dict(prompt="Break apart 538.", svg=svg.base10_hto(5, 3, 8), work=fr("5 hundreds, 3 tens, 8 ones") + eqs("538 = [] + [] + []", split=False),
                            a="538 = 500 + 30 + 8", notes="Partly worked: the hundreds, tens and ones are counted. Students write the value of each part."),
            dict(intro="In this problem we finish the last step.", point="5 hundreds is 500, 3 tens is 30, 8 ones is 8: 538 = 500 + 30 + 8.",
                 steps=["Read the first line together: 5 hundreds, 3 tens, 8 ones.", "Ask: what is each part worth?", "Students write 500 + 30 + 8."],
                 say="“The counting is done. 5 hundreds is worth…? 3 tens is worth…?”", student="“538 = 500 + 30 + 8.”",
                 ell="Frame: “5 hundreds is ___. 3 tens is ___.”", tier2="Build 538 with real flats, rods and cubes beside the picture.",
                 watch="Writing 5 + 3 + 8. Response: “Is that 5, or 5 hundreds?”",
                 stuck="Reteach the prerequisite: the value of a digit. Count 3 rods in tens: 10, 20, 30. 3 tens is 30.", tools=[PV(538), PWT(538, [500, 30, 8])]),
            SP(538, 5, 3, 8), best=_B(538), tools=_T(538), at=0)
# decision 7: 3 ★ problems of one type in a row (break apart base 10, the I Do 1 type): 364 and new 452 and 173
for _n, _h, _t, _o, _at in ((452, 4, 5, 2, 1), (173, 1, 7, 3, 2)):
    add_problem(L, "youdo", dict(stars=1, prompt=f"Break apart {_n}.", svg=svg.base10_hto(_h, _t, _o), work=ns(_n, 3, {0: _h * 100}), a=f"{_n} = {_h * 100} + {_t * 10} + {_o}"),
                dict(intro=f"In this problem we break apart {_n}.", point="★ Base 10 to number sentence.",
                     steps=[f"Count the flats: {_h} hundred{'s' if _h > 1 else ''} = {_h * 100}.", f"Count the rods in tens: {_t * 10}.", f"Count the cubes: {_o}.", f"Write {_n} = {_h * 100} + {_t * 10} + {_o}."],
                     tell="“Write what each part is worth, not just the digit.”", ell=f"Say the stem before writing: “{_h} hundred{'s' if _h > 1 else ''}, {_t} tens, {_o} ones.”",
                     tier2="Build it with real blocks first.", watch=f"Writing {_t} for the tens part. Response: “Count the rods in tens.”",
                     stuck=f"Reteach the prerequisite: count rods in tens. Touch each rod: 10, 20 … {_t * 10}.", tools=[PV(_n)]),
                SP(_n, _h, _t, _o), best=_B(_n), tools=_T(_n), at=_at)
_V = "Reteach the prerequisite: the value of a digit. Build the number with base 10 and point to each group: flats are hundreds, rods are tens."
_Z = "Reteach the prerequisite: 0 holds a place. Build 507 with base 10: no rods, so a 0 card in the tens."
_P = "Reteach the prerequisite: break apart a 2-digit number. Build 47 with rods and cubes: 40 and 7."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: whole and parts. Build 93 and move the rods to one side: 90 and 3."),
               (None, "Reteach the prerequisite: tens and ones. Build 38: 3 rods are 30, 8 cubes are 8.")],
    "ido": [(None, _P), (None, _V), (None, _Z)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: read the value on a counter. Sort real counters into 100s, 10s and 1s."), (None, _V), (None, _V), (None, None)],
    "youdo": [(None, _V), (None, None), (None, None), (None, _V), (None, "Reteach the prerequisite: read the value on a counter. Sort real counters into 100s, 10s and 1s."),
              (None, _Z), (None, _Z), (None, _V), (None, "Reteach the prerequisite: the hundreds digit comes first. Put the cards on a place value chart."), (None, _V)],
    "exit": [("“Read it yourself. Write the value of each part.”", _V), ("“Read it yourself. Look for the 0.”", _Z)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Partition" base 10 problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
