"""G2 · Multiplication - equal groups.
Sources: WRM Y3 Autumn Block 3 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counters on plates,
dice, bags of apples, empty circles to draw in, plain dirham coins and small arrays.
Upgraded in place by year batch yb30 to the new design (warm4, student_intro, intro= and tools on every note,
Qatari money, landscape boxes, big pictures on top of the sentences, test formats: circle all that apply, multiple
choice, explain why)."""
import svg
from lessons import BOX, choices, coins_svg, _gd, lines
from defs._g2_mult import groups, label, frame, BLUE, RED, GRN, YEL, ORG
from defs._w10_g2g3 import plates, bags, rings, match, arr
from defs._w07_g3 import clock
from defs._cc_b2 import finish, sheet_guide, warm_guide
from defs._yb30 import calc, mc, all_of, big, NC, WR


def eq_pick(t=""):
    return f'<p class="frame">{t} <span class="pick">equal</span> <span class="pick">not equal</span></p>'


def ab(a, b, gap=50):
    return NC(svg.side_by_side(label(a, "A", 26), label(b, "B", 26), gap=gap))


def coin_row(n, v=5, r=34, gap=22):
    """n plain gray dirham coins in a row, big enough to read ("5 dh"); same look as lessons.coins_svg."""
    from lessons import COIN_FILL
    b = ""
    for i in range(n):
        cx = 4 + r + i * (2 * r + gap)
        b += (f'<circle cx="{cx}" cy="{4 + r}" r="{r}" fill="{COIN_FILL}" stroke="#333" stroke-width="2.4"/>'
              f'<text x="{cx}" y="{4 + r + 8}" font-size="22" font-family="Andika" font-weight="700" text-anchor="middle">{v} dh</text>')
    return svg._svg(8 + n * 2 * r + (n - 1) * gap, 8 + 2 * r, b)


STEM_G = lambda g=None, e=None: frame(f'There are {BOX if g is None else g} equal groups of {BOX if e is None else e}.')
STEM_T = frame(f'There are {BOX} altogether.')
EG = lambda g, e, item=None: {"k": "equalgroups", "groups": g, "each": e, "total": g * e, **({"item": item} if item else {})}
CT = lambda n, rows=None: {"k": "counters", "n": n, **({"rows": rows} if rows else {})}

L = dict(
    id="G2_Multiplication_equal_groups", warm_h=30, check_h=48,
    tools=["equalgroups", "counters", "array", "coins"],
    grade="Grade 2",
    title="Multiplication - equal groups",
    ican="I can make and describe equal groups.",
    ccss="2.OA.C.4, 3.OA.A.1",
    wrm="WRM Year 3 · Autumn Block 3 · Step 1",
    student_intro="In this lesson we will make equal groups. We will say how many groups and how many in each group.",
    warm4=[
        dict(q=f'Write the number.{big(f"4 tens and 6 ones = {BOX}")}', a="46", slide="4 tens and 6 ones = ___",
             strand="Place value", when="last month", calc=False),
        dict(q=calc("57 + 36 ="), a="93", slide="57 + 36 = ___", strand="Add", when="last week", calc=True),
        dict(q=f'Write the time.<div class="vis">{clock(10, 30, r=84)}</div>{big(f"{BOX} : {BOX}")}', a="10:30",
             slide="What time does the clock show?", strand="Time", when="last term", calc=False),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 25, 10, 5], grade="Grade 2")}</div>{big(f"{BOX} dirhams")}',
             a="65 dirhams", slide="Count the money: 25 dh, 25 dh, 10 dh, 5 dh.", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count the counters in this group.<div class="vis">{plates([6], r=13)}</div>{big(BOX)}', a="6", slide="How many counters in the group?"),
        dict(q=f'Circle equal or not equal.<div class="vis">{plates([4, 4, 3], r=9)}</div>{choices(["equal", "not equal"])}',
             a="not equal (4, 4 and 3)", slide="Are the groups equal or not equal?"),
        dict(q=f'Circle what equal means.{choices(["the same", "different"])}', a="the same", slide="Equal means the same or different?"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("not equal", "the groups are not the same"), ("altogether", "the total")],
        svg=label(plates([5, 5, 5], r=13, colors=[RED]), "3 equal groups of 5", 26),
        rule="Equal groups have the same number in each group. Count each group to check.",
        stem="There are ___ equal groups of ___. There are ___ altogether.",
    ),
    ido=[
        dict(wide=True, prompt="Describe the groups.", svg=NC(plates([5, 5, 5], r=17, colors=[RED], gap=30)),
             work=STEM_G() + STEM_T,
             a="3 equal groups of 5. 15 altogether",
             notes="DO: Touch each plate. ASK: “How many plates?” (3). “How many on each plate?” Count one plate: 5. Check the other plates: 5, 5. SAY: “Every plate has 5. They are equal groups. There are 3 equal groups of 5.” Count in 5s for the total: 5, 10, 15."),
        dict(wide=True, prompt="Describe the dice. Then write it as an addition.", svg=NC(groups(5, 4, r=11, color=RED, shape="box")),
             work=STEM_G() + frame(f'4 + 4 + 4 + 4 + 4 = {BOX}'),
             a="5 equal groups of 4. 20 altogether. 4 + 4 + 4 + 4 + 4 = 20",
             notes="ASK: “How many dice? How many spots on each?” SAY: “There are 5 equal groups of 4.” Count on in 4s with fingers: 4, 8, 12, 16, 20. SAY: “I write one 4 for each die: 4 + 4 + 4 + 4 + 4 = 20.” Point: “5 is the groups. 4 is in each. 20 is altogether.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the pictures with equal groups.",
             svg=NC(svg.stack(svg.side_by_side(label(plates([2, 2], r=14, colors=[BLUE, YEL]), "A", 30), label(plates([3, 3, 2], r=14, colors=[GRN]), "B", 30), gap=70),
                                svg.side_by_side(label(plates([4, 4, 4], r=14, colors=[ORG]), "C", 30), label(plates([1, 3], r=14), "D", 30), gap=70), gap=14)),
             work=all_of(["A", "B", "C", "D"]), a="A and C (A: 2 and 2, color does not matter. C: 4, 4, 4)",
             notes="ASK: “Do the A groups look different?” (Yes, colors.) “Count each one.” (2, 2.) SAY: “Same number, so they are equal. Color does not matter.” Then B: 3, 3, 2, not equal. C: 4, 4, 4, equal. D: 1 and 3, not equal. More than one can be right."),
        dict(prompt="Match the words to the pictures.",
             svg=match(["4 equal|groups of 5", "4 equal|groups of 4", "5 equal|groups of 4"],
                       [groups(5, 4, r=8, shape="box", color=GRN, per_row=3), groups(4, 5, r=8, shape="box", color=GRN, per_row=3), groups(4, 4, r=8, shape="box", color=GRN, per_row=3)]),
             work="", a="4 groups of 5: middle. 4 groups of 4: bottom. 5 groups of 4: top",
             notes="SAY: “The first number is how many groups. The second number is how many in each.” For each picture ASK: “How many groups? How many in each?” Partners say the words, then join with a line."),
        dict(prompt="Share 12 counters into 3 equal groups. Draw them.", svg=rings(3, S=110),
             work=STEM_G(3), a="4 in each group",
             notes="DO: Deal 12 counters one at a time: one for you, one for you, one for you. ASK: “Are they equal? How many in each?” (4.) Students draw 4 dots in each circle."),
        dict(wide=True, prompt="Describe the bags. Then write it as an addition.", svg=NC(bags([3, 3, 3, 3])),
             work=STEM_G() + frame(f'3 + 3 + 3 + 3 = {BOX}'),
             a="4 equal groups of 3. 3 + 3 + 3 + 3 = 12",
             notes="Point to each bag: “3, 6, 9, 12.” SAY: “Write one 3 for each bag: 3 + 3 + 3 + 3 = 12.” ASK: “Which number is the groups? Which is in each?”"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=NC(plates([3, 3, 3, 3], r=12, colors=[ORG])),
             work=STEM_G(), a="4 equal groups of 3"),
        dict(stars=1, prompt="Complete the sentence.", svg=NC(bags([5, 5, 5, 5])),
             work=STEM_G(), a="4 equal groups of 5"),
        dict(stars=1, prompt="Circle equal or not equal.", svg=NC(svg.stack(label(plates([4, 4, 4], r=12), "A", 28), label(plates([2, 4, 3], r=12, colors=[RED]), "B", 28), gap=12)),
             work=eq_pick("A:") + eq_pick("B:"), a="A equal. B not equal"),
        dict(stars=2, prompt="Match the words to the pictures.",
             svg=match(["3 equal|groups of 4", "3 equal|groups of 3", "4 equal|groups of 3"],
                       [groups(4, 3, r=8, color=RED, per_row=3), groups(3, 4, r=8, color=RED, per_row=3), groups(3, 3, r=8, color=RED, per_row=3)]),
             work="", a="3 groups of 4: middle. 3 groups of 3: bottom. 4 groups of 3: top"),
        dict(stars=2, prompt="Put the 6 coins into 3 equal groups. Draw them.",
             svg=WR(svg.stack(coin_row(6, r=30, gap=10), rings(3, S=84), gap=14)),
             work=frame(f'There are {BOX} coins in each group.'), a="2 coins in each group"),
        dict(stars=2, prompt="Circle 4 groups of 2 in the array.", svg=WR(arr(2, 4, r=16, gap=48)),
             work=frame(f'2 + 2 + 2 + 2 = {BOX}'), a="Circle each column of 2. 2 + 2 + 2 + 2 = 8"),
        dict(stars=3, prompt="5 plates. 0 on each plate. Circle how many altogether.", svg=NC(plates([0] * 5, r=10)),
             work=mc(["0", "1", "5", "50"]), a="a) 0 (5 groups of 0 is 0)"),
        dict(stars=3, prompt="Filip has 5 equal groups of 3. Draw more counters to make 5 equal groups of 4.", svg=WR(arr(5, 3, r=11, gap=32)),
             work=frame(f'I drew {BOX} more counters.'), a="1 more in each row: 5 more counters (15 to 20)"),
    ],
    exit=[
        dict(wide=True, prompt="Make 4 equal groups of 3. Draw them.", svg=rings(4, S=86),
             work=frame(f'There are {BOX} altogether.'), a="3 in each circle · 12 altogether"),
        dict(wide=True, prompt="Circle equal or not equal. Explain why.",
             svg=ab(plates([5, 5, 5], r=9), plates([4, 5, 4], r=9, colors=[RED]), gap=40),
             work=eq_pick("A:") + eq_pick("B:") + frame('B is not equal because') + lines(1),
             a="A equal (5, 5, 5). B not equal (4, 5, 4): each group needs the same number"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 1 · Multiplication - equal groups"
L["guide_url"] = "https://drive.google.com/file/d/15Z2bb9wZVqOppCuNmFlG3Xxm9tcXlx91/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal groups have the same number in each group, and we describe them with: “There are ___ equal groups of ___. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> count EACH group to decide equal or not equal. Groups can look different (color, spacing) and still be equal.</div>
<h4>Key model</h4><p>Counters on plates, dice, bags, then an array.</p>
<h4>Avoid</h4><p>Leading with the × symbol or the word “times” before the stem is secure. Only counting the total.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: place value (last month), add 2-digit numbers (last week), time (last term), money in dirhams (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a group reliably, one by one.</li><li>Equal or not equal? How do you know?</li><li>Equal means the same.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count a group one by one, stay here: every number in the stem rests on it. Run the instructional assistant pre-teach first (8 counters into 2 equal groups, then 4 unequal).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each group</li><li><b>not equal</b> = not the same</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Are the groups equal or not equal? How do you know?”</li><li>“How can you make the groups equal?”</li><li>“How many equal groups? How many in each?”</li><li>“Show me with the counters.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Decide: equal or not equal?</li><li>Count how many groups.</li><li>Count how many in each group.</li><li>Say the stem together.</li><li>Last, on the same picture: write it as an addition, one number for each group.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts groups, not objects (says 3):</b> “Point to each one. Count them all.”</li><li><b>Wrong words for the picture:</b> “3 equal groups with 5 in each: 5 + 5 + 5.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each group and says how many; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“Looks different, so not equal”:</b> “Count each group. Same number? Then equal.”</li><li><b>Makes unequal groups when sharing:</b> “Deal them one by one.”</li></ul>
<h4>If stuck</h4><p>Use 2 groups of 2 first, then return to the question.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and paper plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: recognize, make and describe equal groups. Leave the ★★★ zero and Filip problems until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Make 4 equal groups of 3: 12 altogether. Shows: makes equal groups and finds the total.</li><li>Equal or not equal, and why. Shows: recognizes and justifies.</li></ul>
<h4>Show call</h4><p>Show one equal and one unequal set. “Which is equal? How do you know?”</p>""",
    "Sheet": sheet_guide("“There are ___ equal groups of ___.” “There are ___ altogether.” “They are equal because each group has the same number.”",
                         "Counters, cubes, paper plates and plain dirham coins on the tables."),
}
L["warm_guide"] = warm_guide(["place value (last month)", "add 2-digit numbers (last week)", "time (last term)", "money in dirhams (last term)"],
                             "Read the boxes aloud. Have base 10, grid paper, a real clock and plain dirham coins on the table.")
L["learn_guide"] = _gd(
    intro="In this lesson we will make equal groups. We will say how many groups and how many in each group.",
    point="Equal groups have the same number in each group. We count EACH group to check, because groups can look different and still be equal.",
    ell="Pre-teach 3 words only: equal groups, not equal, altogether. Hold up 3 cups of 4 cubes and chorus the stem.",
    student="“There are ___ equal groups of ___. There are ___ altogether.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: put counters in groups before describing or writing. Keep the model visible.")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count one group.", point="We count one group reliably, because every number in the stem comes from counting.",
             say="“Touch each one and count.”", ell="Count aloud together, pointing. Frame: “There are ___ in the group.”",
             tier2="Give 6 real counters on a plate. Move each one as it is counted.",
             watch="Counting a counter twice or skipping one. Response: “Touch and move each one. Count again.”",
             stuck="Gate: if counting one by one is not secure, run the instructional assistant pre-teach before the lesson.", tools=[CT(6)]),
        dict(intro="In this problem we check if the groups are equal.", point="Equal means the same number in every group, so we count what is on each plate.",
             say="“Count each plate. Are they all the same?”",
             ell="Teach “equal” with two hands level, “not equal” with one hand up. Frame: “They are not equal because ___.”",
             tier2="Forced choice: “Equal or not equal?” Then count each plate.",
             watch="Saying equal because there are 3 plates. Response: “Count what is ON each plate: 4, 4, 3.”", tools=[CT(11)]),
        dict(intro="In this problem we say what equal means.", point="The word equal means the same.", say="“Equal means the same.”",
             ell="Choral: “Equal means the same.” Point to two equal towers of cubes.",
             tier2="Show 2 towers of 4 cubes, then 4 and 2. “Which pair is equal?”",
             watch="Choosing “different”. Response: show two equal towers: “Same height, same number. Equal.”"),
    ],
    "ido": [
        dict(intro="In this problem we describe 3 plates of 5.",
             point="Count the groups, count in each, then say the stem. They are equal groups because every plate has 5.",
             steps=["Count the plates: 3.", "Count one plate: 5.", "Check every plate has 5.", "Count in 5s for altogether: 15."],
             say="“How many plates? How many on each plate?”", student="“There are 3 equal groups of 5. There are 15 altogether.”",
             ell="Point to each plate: “one group, two groups, three groups.” Gesture “altogether” with a big circle of both arms.",
             tier2="Cover two plates; count one plate, then uncover and check the others.",
             watch="Saying 3 for the total (counting plates, not counters). Response: “3 plates. How many counters altogether?”",
             tools=[EG(3, 5, "counters")]),
        dict(intro="In this problem we describe 5 dice with 4 spots.",
             point="The same picture as words and as an addition: one 4 for each die, because each die is a group of 4.",
             steps=["Count the dice: 5 groups.", "Count the spots on one die: 4.", "Say the stem.", "Write one 4 for each die. Add: 20."],
             say="“5 equal groups of 4. 4 + 4 + 4 + 4 + 4.”", student="“There are 5 equal groups of 4. There are 20 altogether.”",
             ell="Name the parts: “groups” (sweep over the dice), “in each” (point inside one die).",
             tier2="Give 5 cups and 4 counters for each; build it, then write one 4 per cup.",
             watch="Writing 5 + 4 = 9. Response: “5 groups, 4 in each. Write one 4 for each die.”", tools=[EG(5, 4, "spots")]),
    ],
    "wedo": [
        dict(intro="In this problem we circle all the pictures with equal groups.",
             point="Groups can look different and still be equal: we count, we do not just look. More than one answer can be right.",
             steps=["Count each plate in A.", "Same number? Circle A.", "Do the same for B, C and D."],
             say="“Count each group. Same number?”", student="“A is equal because each group has 2.”",
             ell="Frame: “___ is equal because each group has ___.” Partners say it, then one alone.",
             tier2="Write the number under each plate before circling.",
             watch="“Different colors, so not equal.” Response: “Color does not matter. Count: 2 and 2. Equal.”", tools=[EG(3, 4, "counters")]),
        dict(intro="In this problem we match words to pictures.",
             point="The first number is how many groups; the second is how many in each. 4 groups of 5 and 5 groups of 4 are different pictures.",
             say="“How many groups? How many in each?”", student="“This is 4 equal groups of 5.”",
             ell="Read each card chorally. Point to “groups” then “of 5” while touching the picture.",
             tier2="Cover all but one picture. Count groups, then count one group.",
             watch="Mixing up 4 groups of 5 and 5 groups of 4. Response: “Count the boxes first. That is the groups.”", tools=[EG(4, 5)]),
        dict(intro="In this problem we share 12 counters into 3 groups.",
             point="Share by dealing one at a time, so every group gets the same.", say="“One for you, one for you, one for you.”",
             student="“There are 3 equal groups of 4.”", ell="Act out dealing; say “one for you” together. Frame: “Each group has ___.”",
             tier2="Give 12 real counters and 3 paper plates. Deal, then draw.",
             watch="Unequal groups (5, 4, 3). Response: “Count each one. Deal them one by one until they are all gone.”", tools=[EG(3, 4, "counters"), CT(12)]),
        dict(intro="In this problem we describe 4 bags of 3 apples.",
             point="Same picture as an addition: one 3 for each bag, because each bag is a group of 3.", say="“Write one 3 for each bag.”",
             student="“4 equal groups of 3. 3 + 3 + 3 + 3 = 12.”", ell="Frame: “There are ___ bags. Each bag has ___ apples.”",
             tier2="Tick each bag as a 3 is written.",
             watch="Writing 3 + 4 = 7 (adding the two numbers). Response: “4 groups with 3 in each. Count in 3s: 3, 6, 9, 12.”", tools=[EG(4, 3, "apples")]),
    ],
    "youdo": [
        dict(intro="In this problem we describe 4 plates of 3.", point="Describe equal groups: how many groups, then how many in each. The plates are the groups.",
             steps=["1. Count the plates: 4.", "2. Count one plate: 3.", "3. Check every plate has 3.", "4. Write 4 and 3."],
             tell="“Count the plates first. Then count what is on ONE plate.”",
             ell="Read the sentence aloud with a partner before writing.", tier2="Put a counter on each plate as you count them.",
             watch="Writing 12 for “equal groups of ___”. Response: “Just one plate. How many on it?”", tools=[EG(4, 3)]),
        dict(intro="In this problem we describe 4 bags of 5.", point="Describe equal groups in bags: each bag is one group, so 4 bags of 5 is 4 equal groups of 5.",
             steps=["1. Count the bags: 4.", "2. Count the apples in one bag: 5.", "3. Check every bag has 5.", "4. Write 4 and 5."],
             tell="“The first box is the number of bags. The second box is how many in each bag.”",
             ell="Frame: “There are ___ bags. Each bag has ___ apples.”", tier2="Cover 3 bags; count one bag, then uncover.",
             watch="Writing “5 equal groups of 4” (swapped). Response: “How many bags? Write that first.”", tools=[EG(4, 5, "apples")]),
        dict(intro="In this problem we decide equal or not equal.", point="Count each group to decide; looking is not enough.",
             steps=["1. Count each plate in A.", "2. Same? Circle equal.", "3. Do the same for B."],
             tell="“Count every plate. Do not just look.”", ell="Frame: “A is ___ because ___.” Two hands level for equal.",
             tier2="Write the number under each plate before circling.",
             watch="Circling equal for B because it has 3 plates like A. Response: “Count on each plate: 2, 4, 3.”", tools=[CT(12)]),
        dict(intro="In this problem we match words to pictures.", point="Match words to pictures: groups first, then in each.",
             steps=["1. Read the card.", "2. Find a picture with that many groups.", "3. Check how many in each.", "4. Join with a line."],
             tell="“3 groups of 4 and 4 groups of 3 are different pictures. Count the groups first.”",
             ell="Read each card aloud: “three equal groups of four.”", tier2="Give the cards and pictures cut out; match them side by side.",
             watch="Matching “3 groups of 4” to 4 groups of 3. Response: “How many groups in this picture? Is it 3?”", tools=[EG(3, 4)]),
        dict(intro="In this problem we share 6 coins into 3 groups.", point="Share coins into equal groups by dealing one at a time: 6 shared into 3 is 2 each.",
             steps=["1. Draw one coin in each circle.", "2. Keep going round.", "3. Stop when all 6 are used.", "4. Count one circle."],
             tell="“Use all 6 coins. Every circle must have the same.”",
             ell="Pre-teach “coin” and “dirham” with a real coin. Frame: “Each group has ___ coins.”", tier2="Give 6 play coins and 3 cups. Deal, then draw.",
             watch="Putting 3 in the first circle and 3 in the second. Response: “All 3 circles need coins. Deal one at a time.”",
             tools=[{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, EG(3, 2, "coins")]),
        dict(intro="In this problem we find equal groups in an array.", point="An array is made of equal groups: each column is a group of 2.",
             steps=["1. Find a group of 2 (one column).", "2. Circle it.", "3. Circle 3 more.", "4. Add: 2 + 2 + 2 + 2 = 8."],
             tell="“Each loop has 2 counters. Do not use a counter twice.”",
             ell="Teach “column” with a hand sweeping down. Frame: “I circled 4 groups of 2.”",
             tier2="Give the array made of counters; move each pair apart, then circle.",
             watch="Circling rows of 4 (2 groups of 4). Response: “How many in each loop? We need 2.”",
             reveals="Whether the student sees equal groups in an array.", tools=[{"k": "array", "rows": 2, "cols": 4}]),
        dict(intro="In this problem we find 5 groups of 0.", point="Groups of 0: empty groups, so 0 altogether. The number of groups is not the total.",
             student="“There are 5 groups with 0 in each. There are 0 altogether.”",
             steps=["1. Count the plates: 5.", "2. How many on each plate? 0.", "3. Count all: 0.", "4. Circle a) 0."],
             tell="“Groups of 0 means nothing in each group.”",
             ell="Show 5 empty cups: “nothing in each cup.” Frame: “There are ___ altogether.”",
             tier2="Give 5 real cups. Ask: “How many in this cup? And this?”",
             watch="Circling 5 (the number of groups). Response: “Five plates, nothing on each. How many counters altogether?”",
             reveals="Whether 0 makes sense as a group size.", tools=[EG(5, 0)]),
        dict(intro="In this problem we change groups of 3 into groups of 4.",
             point="The groups stay 5; only the number in each group changes, so each group gets 1 more: 5 more counters.",
             say="“What changes? Each group gets one more.”",
             steps=["1. Each row is a group of 3.", "2. Add 1 to each row.", "3. Count the new counters: 5."],
             tell="“The number of groups stays 5. Only the number in each group changes.”",
             ell="Frame: “I added 1 to each group, so I drew ___ more.”",
             tier2="Build 5 rows of 3 with counters, then add one counter to each row.",
             watch="Writing 1 (one counter in total). Response: “Every group needs 4. How many groups got 1 more?”",
             reveals="Whether the student keeps the groups and changes the size.", tools=[{"k": "array", "rows": 5, "cols": 4}, EG(5, 4)]),
    ],
    "exit": [
        dict(intro="In this problem we make 4 equal groups of 3.", point="Make equal groups and find the total: 4 groups of 3 is 12.",
             ell="Read the prompt aloud. Point to “groups” and “altogether”.", tier2="Allow 12 counters and 4 paper plates.",
             watch="Writing 4 (the groups, not the total). Response: “Altogether means count them all.”",
             reveals="Makes equal groups and finds the total: 12.", tools=[EG(4, 3)]),
        dict(intro="In this problem we decide equal or not equal and explain why.", point="Recognize equal groups and give a reason: each group needs the same number.",
             ell="Frame: “B is not equal because ___.”", tier2="Allow students to write the count under each plate.",
             watch="Calling B equal because it has 3 plates. Response: “Count on each plate.”",
             reveals="Recognizes and justifies equal or not equal."),
    ],
})
# the dirham coin sharing problem first among the ★★ (it stays on the sheet; matching moves to Extra Practice first)
L["youdo"][3], L["youdo"][4] = L["youdo"][4], L["youdo"][3]


# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gd(support=s)
CUPS = lambda g, e: [f"Put out {g} paper plates.", f"Put {e} counters on each plate.", f"Count in {e}s for altogether: {g * e}."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Put 6 counters on a plate.", "Move each one off as you count: 1 to 6."], ["Draw 6 dots.", "Tick each dot as you count."], "“Touch, move, count: 6.”", [CT(6)]),
    (["Put 4, 4 and 3 counters on 3 plates.", "Line each plate up as a tower of cubes.", "One tower is shorter: not equal."], ["Write the number under each plate: 4, 4, 3."], "“Equal means every group has the same number.”", [CT(11), EG(3, 4)]),
    (["Build 2 towers of 4 cubes: the same.", "Build towers of 4 and 2: different."], ["Draw 2 bars the same length.", "Write = between them."], "“Equal means the same.”", [{"k": "compare", "a": 4, "b": 4}]),
    (CUPS(3, 5), ["Draw 3 circles with 5 dots in each.", "Write 5 under each: 5, 10, 15."], "“3 equal groups of 5 is 15 altogether.”", [EG(3, 5, "counters"), {"k": "array", "rows": 3, "cols": 5}]),
    (CUPS(5, 4), ["Draw 5 boxes with 4 dots each.", "Write 4 + 4 + 4 + 4 + 4 under them."], "“One 4 for each die.”", [EG(5, 4, "spots"), {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}]),
    (["Build A, B, C and D with counters on plates.", "Stack each plate as a tower.", "Same heights: equal (A and C)."], ["Write the number on each plate.", "All the same? Circle the letter."], "“Color does not matter. Count.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, EG(3, 4, "counters")]),
    (["Build 4 cups of 5, 4 cups of 4 and 5 cups of 4.", "Hold up each card and find its cups."], ["Draw the groups: circle for each group, dots inside.", "Count the circles first, then one circle."], "“Groups first, then how many in each.”", [EG(4, 5), EG(4, 4), EG(5, 4)]),
    (["Give 12 counters and 3 plates.", "Deal one at a time: one for you, one for you, one for you.", "Count one plate: 4."], ["Draw 3 circles.", "Draw 1 dot in each circle until 12 dots."], "“Dealing one at a time keeps the groups equal.”", [EG(3, 4, "counters"), CT(12)]),
    (CUPS(4, 3), ["Draw 4 bags with 3 dots each.", "Write 3 + 3 + 3 + 3 = 12."], "“One 3 for each bag.”", [EG(4, 3, "apples"), {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}]),
    (CUPS(4, 3), ["Draw 4 circles with 3 dots in each.", "Write 4 under the circles and 3 in one circle."], "“4 groups, 3 in each.”", [EG(4, 3)]),
    (CUPS(4, 5), ["Draw 4 bags with 5 dots in each."], "“4 bags, 5 in each bag.”", [EG(4, 5, "apples")]),
    (["Build A (4, 4, 4) and B (2, 4, 3) on plates.", "Make each plate a tower.", "A towers match. B towers do not."], ["Write the number under each plate.", "All the same: equal."], "“Count every plate.”", [EG(3, 4), CT(9)]),
    (["Give 6 play 5 dh coins and 3 cups.", "Deal one coin in each cup, again and again.", "Count one cup: 2."], ["Draw 3 circles.", "Draw coins one at a time in each circle: 2 each."], "“6 coins shared into 3 is 2 in each.”", [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5], "grade": "Grade 2"}, EG(3, 2, "coins")]),
    (["Build 3 cups of 4, 3 cups of 3 and 4 cups of 3.", "Match each card to its cups."], ["Draw circles for the groups and dots inside.", "Count the circles first."], "“3 groups of 4 is not 4 groups of 3.”", [EG(3, 4), EG(3, 3), EG(4, 3)]),
    (["Build the array: 2 rows of 4 counters.", "Push each column of 2 apart.", "4 groups of 2: 8."], ["Draw a loop around each column.", "Write 2 under each loop: 2, 4, 6, 8."], "“Each column is a group of 2.”", [{"k": "array", "rows": 2, "cols": 4}, EG(4, 2)]),
    (["Put out 5 empty plates.", "Put 0 counters on each.", "Count all the counters: 0."], ["Draw 5 empty circles.", "0 + 0 + 0 + 0 + 0 = 0."], "“5 groups of nothing is nothing.”", [EG(5, 0)]),
    (["Build 5 rows of 3 counters.", "Add 1 counter to each row.", "Count the new counters: 5."], ["Draw 5 rows of 3 dots.", "Draw 1 more dot in each row in a new color.", "Count the new color: 5."], "“5 groups each get 1 more: 5 more.”", [{"k": "array", "rows": 5, "cols": 3}, {"k": "array", "rows": 5, "cols": 4}]),
    (["Give 12 counters and 4 plates.", "Put 3 on each plate.", "Count all: 12."], ["Draw 3 dots in each circle.", "Count in 3s: 3, 6, 9, 12."], "“4 equal groups of 3 is 12.”", [EG(4, 3), CT(12)]),
    (["Build A (5, 5, 5) and B (4, 5, 4) on plates.", "Stack each plate as a tower: B towers are not the same."], ["Write the number under each plate.", "B has 4, 5, 4: not the same."], "“Equal groups need the same number in each.”", [EG(3, 5), CT(13)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gd(intro="In this box we write the number for 4 tens and 6 ones.", steps=["4 tens is 40.", "6 ones is 6.", "Write 46."],
        point="The tens digit tells the tens and the ones digit tells the ones: 4 tens and 6 ones is 46.", ell="Frame: “4 tens and 6 ones is ___.”",
        tier2="Build it with 4 rods and 6 cubes.", watch="Writing 64. Response: “Tens first.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}],
        support=dict(concrete=["Take 4 bundles of 10 straws and 6 single straws.", "Count: 10, 20, 30, 40, 41 ... 46."], visual=["Draw 4 sticks and 6 dots.", "Write 4 under Tens, 6 under Ones."],
                     say="“4 tens and 6 ones is 46.”", tools=[{"k": "bundles", "tens": 4, "ones": 6}])),
    _gd(intro="In this box we find 57 + 36.", steps=["Add the tens: 50 + 30 = 80.", "Add the ones: 7 + 6 = 13.", "80 + 13 = 93."],
        point="13 ones is 1 ten and 3 ones, so the tens grow to 9: 93.", ell="Frame: “57 + 36 = ___.”",
        tier2="Build both with base 10; swap 10 cubes for a rod.", watch="Writing 813. Response: “13 ones is 1 ten and 3 ones.”",
        tools=[{"k": "column", "op": "+", "a": 57, "b": 36}, {"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[57, 87, "+30"], [87, 93, "+6"]]}],
        support=dict(concrete=["Build 57 and 36 with rods and cubes.", "Swap 10 cubes for a rod.", "Count 9 rods and 3 cubes: 93."], visual=["Open number line from 57.", "Jump +30 to 87, then +6 to 93."],
                     say="“10 ones make a new ten.”", tools=[{"k": "bundles", "tens": 9, "ones": 3}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is between 10 and 11.", "The long hand is on 6: 30 minutes.", "Write 10:30."],
        point="The long hand on 6 is half way around: 30 minutes past 10.", ell="Frame: “It is ___ : ___.”",
        tier2="Count in 5s from 12 to 6.", watch="Writing 6:10 (swaps the hands). Response: “The short hand tells the hour.”",
        tools=[{"k": "clock", "time": "10:30"}],
        support=dict(concrete=["Set a clock to 10:30.", "Move the long hand from 12 to 6 counting in 5s: 30."], visual=["Draw a clock.", "Shade the half from 12 to 6."],
                     say="“Half past 10 is 10:30.”", tools=[{"k": "clock", "time": "10:30"}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coins: 25, 50.", "Count on 10: 60.", "Count on 5: 65 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 4 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out play coins: 25, 25, 10, 5 dh.", "Count on: 25, 50, 60, 65."], visual=["Number line 0 to 70.", "Jump 25, 25, 10, 5."],
                     say="“65 dirhams.”", tools=[{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}])),
]

# every problem gets a Tools row: problems without one take the pre-loaded tools of their support card
import re as _re
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _g = str(_p.get("guide", ""))
        if "data-tools" not in _g.split("<details")[0]:
            _m = _re.search(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"', _g)
            if _m: _p["guide"] = f'<div class="gtools" data-tools="{_m.group(1)}"></div>' + _g

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Equal groups first, then the array (rows), then the counting stick.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}, {"k": "base10", "a": 46, "op": "show"}],
        [{"k": "column", "op": "+", "a": 57, "b": 36}, {"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[57, 87, "+30"], [87, 93, "+6"]]}, {"k": "bundles", "tens": 9, "ones": 3}],
        [{"k": "clock", "time": "10:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 65, "step": 5, "labels": [25, 50, 60, 65], "jumps": [[25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}],
    ],
    "prereq": [
        [{"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 10, "labels": "ends", "marks": [4, 4]}, {"k": "compare", "a": 4, "b": 4}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "counters"}, {"k": "array", "rows": 3, "cols": 5}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20, "item": "spots"}, {"k": "array", "rows": 5, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [5]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "counters"}, {"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}, {"k": "countingstick", "step": 5, "ask": [4]}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "counters"}, {"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "apples"}, {"k": "array", "rows": 4, "cols": 3}, {"k": "countingstick", "step": 3, "ask": [4]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3}, {"k": "countingstick", "step": 3, "ask": [4]}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "apples"}, {"k": "array", "rows": 4, "cols": 5}, {"k": "countingstick", "step": 5, "ask": [4]}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}],
        [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "coins"}, {"k": "array", "rows": 3, "cols": 2}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [3]}],
        [{"k": "array", "rows": 2, "cols": 4}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}, {"k": "countingstick", "step": 4, "ask": [2]}],
        [{"k": "equalgroups", "groups": 5, "each": 0, "total": 0}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 5, "each": 0, "answer": 0}],
        [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 5, "cols": 4}, {"k": "countingstick", "step": 4, "ask": [5]}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3}, {"k": "countingstick", "step": 3, "ask": [4]}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}, {"k": "countingstick", "step": 5, "ask": [3]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}),
        ([{"k": "base10", "a": 57, "b": 36, "op": "+"}, {"k": "bundles", "tens": 5, "ones": 7}], {"k": "numberline", "from": 50, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[57, 87, "+30"], [87, 93, "+6"]]}),
        ({"k": "clock", "time": "10:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 65, "step": 5, "labels": [25, 50, 60, 65], "jumps": [[25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}),
    ],
    "prereq": [
        ([{"k": "sharemat", "total": 6, "groups": 2, "mode": "share", "pairs": True}, {"k": "cube", "towers": [3, 3]}], {"k": "counters", "n": 6}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "counters", "n": 11}),
        ({"k": "compare", "a": 4, "b": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 10, "labels": "ends", "marks": [4, 4]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "counters"}, {"k": "array", "rows": 3, "cols": 5}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20, "item": "spots"}, {"k": "array", "rows": 5, "cols": 4}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "counters"}, {"k": "dotcards", "n": 4, "layout": "dice"}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "counters"}, {"k": "array", "rows": 3, "cols": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "apples"}, {"k": "array", "rows": 4, "cols": 3}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "apples"}, {"k": "array", "rows": 4, "cols": 5}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "counters", "n": 9}),
        ({"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "coins"}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4}),
        ({"k": "array", "rows": 2, "cols": 4}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8}),
        ({"k": "equalgroups", "groups": 5, "each": 0, "total": 0}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 5, "each": 0, "answer": 0}),
        ({"k": "array", "rows": 5, "cols": 4}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "counters", "n": 13}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 57 + 36 with your number cards.', choices=[92, 93, 94], answer=93, correct_when='Shows 93 (the number cards): 93', tool={'k': 'numberline', 'from': 50, 'to': 100, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[57, 87, '+30'], [87, 93, '+6']]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['9:30', '10:30', '11:30'], answer='10:30', correct_when='Points to or taps 10:30: 10:30', tool={'k': 'clock', 'time': '10:30'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['55 dirhams', '65 dirhams', '75 dirhams'], answer='65 dirhams', correct_when='Points to or taps 65 dirhams: 65 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 5], 'grade': 'Grade 2'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6}),
        dict(mode='hold_up', card='word', prompt='Show the card: groups equal or not equal?', choices=['groups equal', 'not equal'], answer='not equal', correct_when='Shows not equal: not equal (4, 4 and 3)', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='say', prompt='Tell me your answer.', frame='the ___.', correct_when='Says it (or points while the adult says it): the same', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 10, 'labels': 'ends', 'marks': [4, 4]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 altogether after the steps: 3 equal groups of 5. 15 altogether', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 + 4 + 4 + 4 + 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 5 equal groups of 4. 20 altogether. 4 + 4 + 4 + 4 + 4 = 20', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': 20, 'item': 'spots'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the pictures with equal groups.', correct_when='Points to A and C (A: 2 and 2, color does not matter. C: 4, 4, 4)', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12, 'item': 'counters'}),
        dict(mode='point', prompt='Point to each match.', at='middle', correct_when='Points to 4 groups of 5: middle. 4 groups of 4: bottom. 5 groups of 4: top', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='build', prompt='Use the tool to make share 12 counters into 3 equal groups.', correct_when='Builds it: 4 in each group', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 3 + 3 + 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 4 equal groups of 3. 3 + 3 + 3 + 3 = 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'apples'}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me your answer.', frame='4 equal groups of ___.', correct_when='Says it (or points while the adult says it): 4 equal groups of 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 equal groups of ___.', correct_when='Says it (or points while the adult says it): 4 equal groups of 5', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'apples'}),
        dict(mode='point', prompt='Point to equal or not equal.', correct_when='Points to A equal. B not equal', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='build', prompt='Use the tool to make put the 6 coins into 3 equal groups.', correct_when='Builds it: 2 coins in each group', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
        dict(mode='point', prompt='Point to each match.', at='middle', correct_when='Points to 3 groups of 4: middle. 3 groups of 3: bottom. 4 groups of 3: top', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: Circle each column of 2. 2 + 2 + 2 + 2 = 8', tool={'k': 'array', 'rows': 2, 'cols': 4}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[0, 1, 5, 50], answer=0, correct_when='Points to or taps 0: a) 0 (5 groups of 0 is 0)', tool={'k': 'equalgroups', 'groups': 5, 'each': 0, 'total': 0}),
        dict(mode='build', prompt='Use the tool to make more counters to make 5 equal groups of 4.', correct_when='Builds it: 1 more in each row: 5 more counters (15 to 20)', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': 20}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the tool to make 4 equal groups of 3.', correct_when='Builds it: 3 in each circle · 12 altogether', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): A equal (5, 5, 5). B not equal (4, 5, 4): each group needs the same number', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
    ],
})
