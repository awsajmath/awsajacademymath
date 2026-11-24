"""G2 · Multiplication - equal groups.
Sources: WRM Y3 Autumn Block 3 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counters on plates,
dice, bags of apples, empty circles to draw in, US pennies and small arrays."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g2_mult import groups, coins, label, roomy, vis, frame, add_frame, BLUE, RED, GRN, YEL, ORG
from defs._w10_g2g3 import plates, bags, rings, match, arr


def stem3(g=None, e=None):
    """There are ___ equal groups of ___. There are ___ altogether."""
    a = BOX if g is None else g
    b = BOX if e is None else e
    return frame(f'There are {a} equal groups of {b}.') + frame(f'There are {BOX} altogether.')


def eq_pick(t=""):
    return f'<p class="frame">{t} <span class="pick">equal</span> <span class="pick">not equal</span></p>'


def ab(a, b, gap=40):
    return svg.side_by_side(label(a, "A", 22), label(b, "B", 22), gap=gap)


L = dict(
    id="G2_Multiplication_equal_groups", warm_h=30, check_h=48,
    tools=["counters", "cube", "dots", "timer"],
    grade="Grade 2",
    title="Multiplication - equal groups",
    ican="I can make and describe equal groups.",
    ccss="2.OA.C.4, 3.OA.A.1",
    wrm="WRM Year 3 · Autumn Block 3 · Step 1",
    warm_domains=["Number", "Add", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">4 tens and 6 ones = {SBOX}</p>', a="46", slide="4 tens and 6 ones = ___"),
             high=dict(q=f'<p class="big">300 + 50 + 2 = {SBOX}</p>', a="352", slide="300 + 50 + 2 = ___")),
        dict(low=dict(q=f'<p class="big">43 + 25 = {SBOX}</p>', a="68", slide="43 + 25 = ___"),
             high=dict(q=f'<p class="big">57 + 36 = {SBOX}</p>', a="93", slide="57 + 36 = ___")),
        dict(low=dict(q=f'<p class="big">1 hour = {SBOX} minutes</p>', a="60", slide="1 hour = ___ minutes"),
             high=dict(q=f'Quarter past 10 is 10:{SBOX}', a="15", slide="Quarter past 10 is 10:___")),
        dict(low=dict(q=f'How much?<div class="vis">{coins([5, 1, 1])}</div><p class="big">{SBOX}¢</p>', a="7¢", slide="A nickel and 2 pennies. How much?"),
             high=dict(q=f'How much?<div class="vis">{coins([10, 10, 5, 1])}</div><p class="big">{SBOX}¢</p>', a="26¢", slide="2 dimes, a nickel and a penny. How much?")),
    ],
    prereq=[
        dict(q=f'How many in this group?<div class="vis">{plates([6], r=11)}</div><p class="big">{SBOX}</p>', a="6", slide="How many counters in the group?"),
        dict(q=f'Are the groups equal?<div class="vis">{plates([3, 3, 2], r=9)}</div>{eq_pick()}', a="not equal (3, 3 and 2)", slide="Are the groups equal or not equal?"),
        dict(q=f'Equal means …{choices(["the same", "different"])}', a="the same", slide="Equal means the same or different?"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("not equal", "the groups are not the same"), ("altogether", "the total")],
        svg=label(plates([5, 5, 5], r=11, colors=[RED]), "3 equal groups of 5", 24),
        rule="Equal groups have the same number in each group. Count each group to check.",
        stem="There are ___ equal groups of ___. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Describe the groups.", svg=plates([5, 5, 5], r=11, colors=[RED]),
             work=frame(f'There are {BOX} on each plate.') + stem3(),
             a="3 plates. 5 on each plate. 3 equal groups of 5. 15 altogether",
             notes="DO: Touch each plate. ASK: 'How many plates?' (3). 'How many on each plate?' Count one plate: 5. Check the other plates: 5, 5. SAY: 'Every plate has 5. They are equal groups. There are 3 equal groups of 5.' Count in 5s for the total: 5, 10, 15."),
        dict(prompt="Describe the dice. Then write it two ways.", svg=groups(5, 4, r=8, color=RED, shape="box"),
             work=stem3() + add_frame(5) + frame(f'{BOX} × {BOX} = {BOX}'),
             a="5 equal groups of 4. 20 altogether. 4 + 4 + 4 + 4 + 4 = 20. 5 × 4 = 20",
             notes="ASK: 'How many dice? How many spots on each?' SAY: 'There are 5 equal groups of 4.' Count on in 4s with fingers: 4, 8, 12, 16, 20. SAY: 'I can write it as adding: 4 + 4 + 4 + 4 + 4. Or 5 groups of 4: 5 × 4 = 20.' Point: '5 is the groups. 4 is in each. 20 is altogether.'"),
    ],
    wedo=[
        dict(prompt="Equal or not equal? Circle.", svg=ab(plates([2, 2], r=11, colors=[BLUE, YEL]), plates([3, 3, 2], r=11, colors=[GRN]), gap=24),
             work=eq_pick("A:") + eq_pick("B:"), a="A equal (2 and 2, colour does not matter). B not equal (3, 3, 2)",
             notes="ASK: 'Do the A groups look different?' (Yes, colours.) 'Count each one.' (2, 2.) SAY: 'Same number, so they are equal. Colour does not matter.' Then B: 3, 3, 2, not equal. ASK: 'How can we make B equal?' (Add 1 to the last plate.)"),
        dict(prompt="Match the words to the pictures.",
             svg=match(["4 equal|groups of 5", "4 equal|groups of 4", "5 equal|groups of 4"],
                       [groups(5, 4, r=8, shape="box", color=GRN, per_row=3), groups(4, 5, r=8, shape="box", color=GRN, per_row=3), groups(4, 4, r=8, shape="box", color=GRN, per_row=3)]),
             work="", a="4 groups of 5 → middle. 4 groups of 4 → bottom. 5 groups of 4 → top",
             notes="SAY: 'The first number is how many groups. The second number is how many in each.' For each picture ASK: 'How many groups? How many in each?' Partners say the words, then join with a line."),
        dict(prompt="Share 12 counters into 3 equal groups. Draw them.", svg=rings(3, S=110),
             work=frame(f'There are 3 equal groups of {BOX}.'), a="4 in each group",
             notes="DO: Deal 12 counters one at a time: one for you, one for you, one for you. ASK: 'Are they equal? How many in each?' (4.) Students draw 4 dots in each circle. ASK: 'Could we make 6 equal groups of 2 with 12?' (Yes.)"),
        dict(prompt="4 bags with 3 apples in each. Write it two ways.", svg=bags([3, 3, 3, 3]),
             work=stem3(4, 3) + add_frame(4) + frame(f'{BOX} × {BOX} = {BOX}'),
             a="12 altogether. 3 + 3 + 3 + 3 = 12. 4 × 3 = 12",
             notes="Point to each bag: '3, 6, 9, 12.' SAY: 'Write one 3 for each bag: 3 + 3 + 3 + 3 = 12.' Then: '4 groups of 3 is 4 × 3 = 12.' ASK: 'Which number is the groups? Which is in each?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=plates([3, 3, 3, 3], r=11, colors=[ORG]),
             work=frame(f'There are {BOX} plates.') + frame(f'Each plate has {BOX} cakes.') + frame(f'There are {BOX} equal groups of {BOX}.'),
             a="4 plates. 3 cakes each. 4 equal groups of 3"),
        dict(stars=1, prompt="Complete the sentences.", svg=bags([5, 5, 5, 5]),
             work=frame(f'There are {BOX} bags.') + frame(f'Each bag has {BOX} apples.') + frame(f'There are {BOX} equal groups of {BOX}.'),
             a="4 bags. 5 apples each. 4 equal groups of 5"),
        dict(stars=1, prompt="Equal or not equal? Circle.", svg=ab(plates([4, 4, 4], r=9), plates([2, 4, 3], r=9, colors=[RED]), gap=24),
             work=eq_pick("A:") + eq_pick("B:"), a="A equal. B not equal"),
        dict(stars=2, prompt="Match the words to the pictures.",
             svg=match(["3 equal|groups of 4", "3 equal|groups of 3", "4 equal|groups of 3"],
                       [groups(4, 3, r=8, color=RED, per_row=3), groups(3, 4, r=8, color=RED, per_row=3), groups(3, 3, r=8, color=RED, per_row=3)]),
             work="", a="3 groups of 4 → middle. 3 groups of 3 → bottom. 4 groups of 3 → top"),
        dict(stars=2, prompt="Put the 6 pennies into 3 equal groups. Draw them.", svg=svg.stack(coins([1] * 6), rings(3, S=96), gap=16),
             work=frame(f'There are {BOX} pennies in each group.'), a="2 pennies in each group"),
        dict(stars=2, prompt="Circle 4 groups of 2 in the array.", svg=roomy(arr(2, 4, r=15, gap=44)),
             work=frame(f'{BOX} + {BOX} + {BOX} + {BOX} = {BOX}'), a="Circle each column of 2. 2 + 2 + 2 + 2 = 8"),
        dict(stars=3, prompt="Draw 5 equal groups of 0.", svg=rings(5, S=70),
             work=frame(f'There are {BOX} altogether.'), a="5 empty circles. 0 altogether"),
        dict(stars=3, prompt="Filip has 5 equal groups of 3. Draw more counters to make 5 equal groups of 4.", svg=roomy(arr(5, 3, r=11, gap=32)),
             work=frame(f'I drew {BOX} more counters.'), a="1 more in each row: 5 more counters (15 → 20)"),
    ],
    exit=[
        dict(wide=True, prompt="Make 4 equal groups of 3. Draw them. Complete the sentence.",
             work=vis(rings(4, S=90)) + frame(f'There are {BOX} equal groups. There are {BOX} in each group. There are {BOX} altogether.'),
             a="4 equal groups · 3 in each · 12 altogether"),
        dict(wide=True, prompt="Equal or not equal? Circle. How do you know?",
             work=vis(svg.side_by_side(label(plates([5, 5, 5], r=9), "A", 22), label(plates([4, 5, 4], r=9, colors=[RED]), "B", 22), gap=40))
             + eq_pick("A:") + eq_pick("B:") + frame(f'I know because {BOX}'),
             a="A equal (5, 5, 5). B not equal (4, 5, 4). Each group needs the same number"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 1 · Multiplication - equal groups"
L["guide_url"] = "https://drive.google.com/file/d/15Z2bb9wZVqOppCuNmFlG3Xxm9tcXlx91/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal groups have the same number in each group, and we describe them with: “There are ___ equal groups. There are ___ in each group. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> count EACH group to decide equal or not equal. Groups can look different (colour, spacing) and still be equal.</div>
<h4>Key model</h4><p>Counters on plates, dice, bags, then an array.</p>
<h4>Avoid</h4><p>Leading with the × symbol or the word “times” before the stem is secure. Only counting the total.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a group reliably, one by one.</li><li>Equal or not equal? How do you know?</li><li>Equal means the same.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count a group one by one, stay here: every number in the stem rests on it. Run the TA pre-teach first (8 counters into 2 equal groups, then 4 unequal).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each group</li><li><b>not equal</b> = not the same</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Are the groups equal or not equal? How do you know?”</li><li>“How can you make the groups equal?”</li><li>“How many equal groups? How many in each?”</li><li>“Show me with the counters.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Decide: equal or not equal?</li><li>Count how many groups.</li><li>Count how many in each group.</li><li>Say the stem together.</li><li>Last, on the same picture: write “___ + ___ + ___ = ___”, then “___ × ___ = ___”.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts groups, not objects (says 3):</b> “Point to each one. Count them all.”</li><li><b>Wrong words for the picture:</b> “3 equal groups with 5 in each: 5 + 5 + 5.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each group and says how many; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“Looks different, so not equal”:</b> “Count each group. Same number? Then equal.”</li><li><b>Makes unequal groups when sharing:</b> “Deal them one by one.”</li></ul>
<h4>If stuck</h4><p>Use 2 groups of 2 first, then return to the question.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and paper plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: recognise, make and describe equal groups. Leave the ★★★ zero and Filip problems until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Make 4 equal groups of 3: 4 · 3 · 12. Shows: makes and describes with the stem.</li><li>Equal or not equal, and why. Shows: recognises and justifies.</li></ul>
<h4>Show call</h4><p>Show one equal and one unequal set. “Which is equal? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ equal groups of ___.” “There are ___ altogether.” “They are equal because each group has the same number.”</p><h4>Support</h4><p>Counters, cubes, paper plates and pennies on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, a clock and real coins on the table.")
L["learn_guide"] = _gd(point="Equal groups have the same number in each group.",
                       ell="Pre-teach 3 words only: equal groups, not equal, altogether. Hold up 3 cups of 4 cubes and chorus the stem.",
                       student="“There are ___ equal groups of ___. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put counters in groups before describing or writing. Keep the model visible.")
for p, g in zip(L["prereq"], [
    _gd(point="Count one group reliably.", say="“Touch each one and count.”",
        ell="Count aloud together, pointing. Frame: “There are ___ in the group.”",
        tier2="Give 6 real counters on a plate. Move each one as it is counted.",
        watch="Counting a counter twice or skipping one. Response: “Touch and move each one. Count again.”",
        stuck="Gate: if counting one by one is not secure, run the TA pre-teach before the lesson."),
    _gd(point="Equal means the same number in every group.", say="“Count each plate. Are they all the same?”",
        ell="Teach “equal” with two hands level, “not equal” with one hand up. Frame: “They are not equal because ___.”",
        tier2="Forced choice: “Equal or not equal?” Then count each plate.",
        watch="Saying equal because there are 3 plates. Response: “Count what is ON each plate: 3, 3, 2.”"),
    _gd(point="The word equal means the same.", say="“Equal means the same.”",
        ell="Choral: “Equal means the same.” Point to two equal towers of cubes.",
        tier2="Show 2 towers of 4 cubes, then 4 and 2. “Which pair is equal?”",
        watch="Choosing “different”. Response: show two equal towers: “Same height, same number. Equal.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count the groups, count in each, then say the stem.", say="“How many plates? How many on each plate?”",
        student="“There are 3 equal groups of 5. There are 15 altogether.”",
        ell="Point to each plate: “one group, two groups, three groups.” Gesture “altogether” with a big circle of both arms.",
        tier2="Cover two plates; count one plate, then uncover and check the others.",
        steps="1. Count the plates. 2. Count one plate. 3. Check every plate has the same. 4. Count all for “altogether”.",
        watch="Saying 3 for the total (counting plates, not strawberries). Response: “3 plates. How many strawberries altogether?”"),
    _gd(point="The same picture as words, as an addition and as ___ × ___.", say="“5 equal groups of 4. 4 + 4 + 4 + 4 + 4. 5 × 4.”",
        student="“There are 5 equal groups of 4. 5 × 4 = 20.”",
        ell="Name the parts: “groups” (sweep over the dice), “in each” (point inside one die).",
        tier2="Give 5 cubes and 4 counters for each; build it, then write one 4 per die.",
        watch="Writing 4 × 5 = 9 or 5 + 4 = 9. Response: “5 groups, 4 in each. Write one 4 for each die.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Groups can look different and still be equal.", say="“Count each group. Same number?”",
        student="“A is equal because each group has 2. B is not equal.”",
        ell="Frame: “They are equal because ___.” Partners say it, then one alone.",
        tier2="Forced choice first: “Equal or not equal?” Then count each plate aloud.",
        watch="“Different colours, so not equal.” Response: “Colour does not matter. Count: 2 and 2. Equal.”"),
    _gd(point="The first number is how many groups; the second is how many in each.", say="“How many groups? How many in each?”",
        student="“This is 4 equal groups of 5.”",
        ell="Read each card chorally. Point to “groups” then “of 5” while touching the picture.",
        tier2="Cover all but one picture. Count groups, then count one group.",
        watch="Mixing up 4 groups of 5 and 5 groups of 4. Response: “Count the boxes first. That is the groups.”"),
    _gd(point="Share by dealing one at a time to make equal groups.", say="“One for you, one for you, one for you.”",
        student="“There are 3 equal groups of 4.”",
        ell="Act out dealing; say “one for you” together. Frame: “Each group has ___.”",
        tier2="Give 12 real counters and 3 paper plates. Deal, then draw.",
        watch="Unequal groups (5, 4, 3). Response: “Count each one. Deal them one by one until they are all gone.”"),
    _gd(point="Same picture: repeated addition, then ___ × ___.", say="“Write one 3 for each bag.”",
        student="“4 equal groups of 3. 3 + 3 + 3 + 3 = 12. 4 × 3 = 12.”",
        ell="Point to “+” and “×” and name them. Frame: “4 groups of 3 is ___.”",
        tier2="Tick each bag as a 3 is written.",
        watch="Writing 3 × 4 = 7 (adding the numbers). Response: “4 groups with 3 in each. Count in 3s: 3, 6, 9, 12.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Describe equal groups: plates, in each, groups of.",
        steps="1. Count the plates. 2. Count the cakes on one plate. 3. Check every plate. 4. Write “___ equal groups of ___”.",
        tell="“Count the plates first. Then count what is on ONE plate.”",
        ell="Read the three sentences aloud with a partner before writing.",
        tier2="Put a counter on each plate as you count them.",
        watch="Writing 12 for “cakes on each plate”. Response: “Just one plate. How many cakes on it?”"),
    _gd(point="Describe equal groups in bags.",
        steps="1. Count the bags. 2. Count the apples in one bag. 3. Write “___ equal groups of ___”.",
        tell="“The first box is the number of bags. The last box is how many in each bag.”",
        ell="Frame: “There are ___ bags. Each bag has ___ apples.”",
        tier2="Cover 3 bags; count one bag, then uncover.",
        watch="Writing “5 equal groups of 4” (swapped). Response: “How many bags? Write that first.”"),
    _gd(point="Count each group to decide equal or not equal.",
        steps="1. Count each plate in A. 2. Same? Circle equal. 3. Do the same for B.",
        tell="“Count every plate. Do not just look.”",
        ell="Frame: “A is ___ because ___.” Two hands level for equal.",
        tier2="Write the number under each plate before circling.",
        watch="Circling equal for B because it has 3 plates like A. Response: “Count on each plate: 2, 4, 3.”"),
    _gd(point="★★ Match words to pictures: groups first, then in each.",
        steps="1. Read the card. 2. Find a picture with that many groups. 3. Check how many in each. 4. Join with a line.",
        tell="“3 groups of 4 and 4 groups of 3 are different pictures. Count the groups first.”",
        ell="Read each card aloud: “three equal groups of four.”",
        tier2="Give the cards and pictures cut out; match by laying them side by side.",
        watch="Matching “3 groups of 4” to 4 groups of 3. Response: “How many groups in this picture? Is it 3?”"),
    _gd(point="★★ Share pennies into equal groups.",
        steps="1. Draw one penny in each circle. 2. Keep going round. 3. Stop when all 6 are used. 4. Count one circle.",
        tell="“Use all 6 pennies. Every circle must have the same.”",
        ell="Pre-teach “penny” = 1 cent. Frame: “Each group has ___ pennies.”",
        tier2="Give 6 real pennies and 3 cups. Deal, then draw.",
        watch="Putting 3 in the first circle and 3 in the second. Response: “All 3 circles need pennies. Deal one at a time.”"),
    _gd(point="★★ Equal groups inside an array.",
        steps="1. Find a group of 2 (one column). 2. Circle it. 3. Circle 3 more. 4. Write 2 + 2 + 2 + 2.",
        tell="“Each loop has 2 counters. Do not use a counter twice.”",
        ell="Teach “column” with a hand sweeping down. Frame: “I circled 4 groups of 2.”",
        tier2="Give the array made of counters; move each pair apart, then circle.",
        watch="Circling rows of 4 (2 groups of 4). Response: “How many in each loop? We need 2.”",
        reveals="Whether the student sees equal groups in an array."),
    _gd(point="★★★ Groups of 0: empty groups, 0 altogether.", student="“There are 5 groups with 0 in each. There are 0 altogether.”",
        steps="1. Look at the 5 circles. 2. Put 0 in each. 3. Count all.",
        tell="“Groups of 0 means nothing in each group.”",
        ell="Show 5 empty cups: “nothing in each cup.” Frame: “There are ___ altogether.”",
        tier2="Give 5 real cups. Ask: “How many in this cup? And this?”",
        watch="Writing 5 (the number of groups). Response: “Five cups, nothing in each. How many counters altogether?”",
        reveals="Whether 0 makes sense as a group size."),
    _gd(point="★★★ Change groups of 3 into groups of 4: 1 more in each group.", say="“What changes? Each group gets one more.”",
        steps="1. Each row is a group of 3. 2. Add 1 to each row. 3. Count the new counters.",
        tell="“The number of groups stays 5. Only the number in each group changes.”",
        ell="Frame: “I added 1 to each group, so I drew ___ more.”",
        tier2="Build 5 rows of 3 with counters, then add one counter to each row.",
        watch="Writing 1 more (one counter in total). Response: “Every group needs 4. How many groups got 1 more?”",
        reveals="Whether the student keeps the groups and changes the size."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Make and describe equal groups with the stem.",
        ell="Read the prompt aloud. Point to “groups”, “each” and “altogether”.",
        tier2="Allow 12 counters and 4 paper plates.",
        watch="Writing 4, 3, 4 (no total). Response: “Altogether means count them all.”",
        reveals="Makes and describes with the stem: 4 · 3 · 12."),
    _gd(point="Recognise equal groups and give a reason.",
        ell="Frame: “A is equal because each group has ___.”",
        tier2="Allow students to write the count under each plate.",
        watch="Calling B equal because it has 3 plates. Response: “Count on each plate.”",
        reveals="Recognises and justifies equal or not equal."),
]): p["guide"] = g
