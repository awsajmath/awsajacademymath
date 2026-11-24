"""G1 · Compare objects.
Sources: WRM Y2 Autumn Block 1 Step 12 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: two groups side by side with a name or letter underneath,
shown as base 10, ten frames or bags of 10 with loose ones, and empty boxes where students draw."""
import svg
from lessons import SBOX, lines, yes_no, choices
from defs._w07_g1 import eq, eqs, b10, tfn, bag, row_lab, shape_row, _w
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, calc, nl100
_row_lab, _tfn0 = row_lab, tfn
row_lab = lambda *a, **k: nc(_row_lab(*a, **k))     # pictures to look at, not write-in cells (yb18)
tfn = lambda *a, **k: nc(_tfn0(*a, **k))

SYM = "Write &lt;, &gt; or =."
STEM = "{S} is greater than {S}."


def draw2(a, b, sym, w=230, h=150, gap=40):
    """two empty boxes to draw base 10 in, the number under each, and a big symbol between them."""
    body = ""
    for i, (v, t) in enumerate([(a, 0), (b, 1)]):
        x = 6 + i * (w + gap + 40)
        body += (f'<rect x="{x}" y="6" width="{w}" height="{h}" rx="12" fill="white" stroke="#555" stroke-width="2" stroke-dasharray="8 6"/>'
                 f'<text x="{x + w/2}" y="{h + 40}" font-family="Andika, sans-serif" font-size="30" font-weight="700" text-anchor="middle">{v}</text>')
    body += (f'<text x="{6 + w + (gap + 40)/2}" y="{6 + h/2 + 16}" font-family="Andika, sans-serif" font-size="46" '
             f'font-weight="700" text-anchor="middle">{sym}</text>')
    return _w(svg._svg(2 * w + gap + 52, h + 52, body))


L = dict(
    id="G1_Compare_objects", warm_h=30, check_h=46,
    tools=["rod", "cube", "tenframe", "counters"],
    grade="Grade 1",
    title="Compare objects",
    ican="I can compare two groups of objects using greater than, less than and equal to.",
    ccss="1.NBT.B.3",
    wrm="WRM Year 2 · Autumn Block 1 · Step 12",
    warm_domains=["Add", "Shapes", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">{SBOX} + 5 = 8</p>', a="3", slide="___ + 5 = 8"),
             high=dict(q=f'<p class="big">9 + {SBOX} = 16</p>', a="7", slide="9 + ___ = 16")),
        dict(low=dict(q=f'Which shape is <b>first</b>, on the left? <div class="vis">{shape_row(["triangle", "square", "circle", "hexagon"], s=46, gap=22)}</div>{choices(["triangle", "hexagon"])}', a="triangle",
                      slide="Which shape is first, on the left: triangle or hexagon?"),
             high=dict(q=f'Which shape is <b>between</b> the square and the hexagon? <div class="vis">{shape_row(["triangle", "square", "circle", "hexagon"], s=46, gap=22)}</div>{choices(["triangle", "circle"])}', a="circle",
                       slide="Which shape is between the square and the hexagon: triangle or circle?")),
        dict(low=dict(q=f'Which day comes <b>before</b> Friday?{choices(["Thursday", "Saturday"])}', a="Thursday", slide="Which day comes before Friday: Thursday or Saturday?"),
             high=dict(q=f'What day is it <b>2 days after</b> Sunday?{choices(["Monday", "Tuesday"])}', a="Tuesday", slide="What day is 2 days after Sunday: Monday or Tuesday?")),
        dict(low=dict(q=f'Which coin is worth the <b>most</b>?{choices(["penny", "nickel", "dime"])}', a="dime", slide="Which coin is worth the most: penny, nickel or dime?"),
             high=dict(q=f'2 dimes<p class="big">{SBOX} cents</p>', a="20", slide="2 dimes = ___ cents")),
    ],
    prereq=[
        dict(q=f'How many?<div class="vis">{b10(34, s=11)}</div> {SBOX}', a="34", slide="3 tens and 4 ones. How many?"),
        dict(q=f'How many counters?<div class="vis">{tfn(28, cell=15, per=3)}</div> {SBOX}', a="28", slide="Ten frames. How many counters?"),
        dict(q=f'How many tens are in 50?<p class="big">{SBOX} tens</p>', a="5", slide="How many tens are in 50?"),
    ],
    intro=dict(
        vocab=[("greater than", "more"), ("less than", "fewer"), ("equal to", "the same")],
        svg=row_lab([(b10(24), "24"), (b10(21), "21")], gap=70),
        rule="Compare the tens first. If the tens are the same, compare the ones.",
        stem="___ is greater than ___. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Mo and Tiny have bags of 10 marbles. Who has more?", svg=row_lab([(bag(2, 3), "Mo"), (bag(1, 9), "Tiny")], gap=70),
             work=eq("Mo has {S}. Tiny has {S}.") + choices(["Mo", "Tiny"]), a="Mo has 23. Tiny has 19. Mo has more.",
             notes="THINK ALOUD: 'Count the bags of 10 first. Mo has 2 tens, Tiny has 1 ten.' SAY: '2 tens is more than 1 ten, so Mo has more, even though Tiny has 9 loose ones.' Write 23 > 19."),
        dict(prompt=SYM, svg=row_lab([(b10(17), "A"), (b10(21), "B")], gap=70), work=eq("17 {S} 21"), a="17 &lt; 21",
             notes="SAY: 'A has 1 ten, B has 2 tens. A has fewer.' Model: '17 is less than 21.' Write &lt;. SAY: 'The open side faces the greater number.'"),
        dict(prompt=SYM, svg=row_lab([(b10(32), "A"), (tfn(32, cell=18, per=2), "B")], gap=60), work=eq("32 {S} 32"), a="32 = 32",
             notes="ASK: 'Do they look the same?' (No.) Count each: both are 32. SAY: 'Different pictures, same number. 32 is equal to 32.' Write =."),
    ],
    wedo=[
        dict(prompt="Rosie and Mo collect shells. Who has fewer?", svg=row_lab([(b10(40), "Rosie"), (b10(38), "Mo")], gap=70),
             work=eq("{S} has fewer.") + choices(["Rosie", "Mo"]), a="Mo. Rosie has 40, Mo has 38. 38 is less than 40.",
             notes="ASK: 'How many tens does each have?' (4 and 3). 'Who has fewer tens?' Partners decide, then say: '38 is less than 40.'"),
        dict(prompt=SYM, svg=row_lab([(b10(45), "A"), (b10(54), "B")], gap=70), work=eq("45 {S} 54"), a="45 &lt; 54",
             notes="SAY: 'Same digits, different places.' ASK: 'Tens in A? Tens in B?' (4 and 5). Choral: '45 is less than 54.'"),
        dict(prompt="Ron says: “I have more beads, because 9 is more than 2.” True or false?", svg=row_lab([(bag(4, 2), "Dora"), (bag(3, 9), "Ron")], gap=70),
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + eq("{S} has more."), a="False. Dora has 42, Ron has 39. Dora has more.",
             notes="ASK: 'What did Ron compare first?' (the ones). 'What should we compare first?' (the tens). Cold call: 'Dora has 4 tens, so Dora has more.'"),
        dict(prompt="Draw base 10 to show 16 &gt; 12.", svg=draw2(16, 12, '&gt;'), a="16: 1 ten and 6 ones. 12: 1 ten and 2 ones.",
             notes="Partner A draws 16, partner B draws 12. ASK: 'Same tens. Who has more ones?' Choral: '16 is greater than 12.'"),
    ],
    youdo=[
        dict(stars=1, prompt=SYM, svg=row_lab([(b10(10), "A"), (b10(7), "B")], gap=70), work=eq("10 {S} 7"), a="10 &gt; 7"),
        dict(stars=1, prompt=SYM, svg=row_lab([(b10(26), "A"), (b10(31), "B")], gap=70), work=eq("26 {S} 31"), a="26 &lt; 31"),
        dict(stars=1, prompt=SYM, svg=row_lab([(tfn(15, cell=20, per=2), "A"), (b10(15), "B")], gap=70), work=eq("15 {S} 15"), a="15 = 15"),
        dict(stars=2, prompt="Write how many. Then write &lt;, &gt; or =.", svg=row_lab([(bag(4, 1), "A"), (bag(3, 7), "B")], gap=60),
             work=eq("{S} {S} {S}"), a="41 &gt; 37"),
        dict(stars=2, prompt="Ron and Jo have bags of 10 cookies. Who has fewer?", svg=row_lab([(bag(2, 4), "Ron"), (bag(1, 8), "Jo")], gap=70),
             work=eq("{S} is less than {S}.") + choices(["Ron", "Jo"]), a="18 is less than 24. Jo has fewer."),
        dict(stars=2, prompt="Draw base 10 to show 11 &lt; 21.", svg=draw2(11, 21, '&lt;'), a="11: 1 ten and 1 one. 21: 2 tens and 1 one."),
        dict(stars=3, prompt="Mo has 29 marbles. Kim has 30. Mo says: “I have more, because 9 is more than 0.” Do you agree?",
             work=yes_no() + lines(1), a="No. Kim has 3 tens, Mo has 2 tens. 30 &gt; 29, so Kim has more."),
        dict(stars=3, prompt=SYM, work=eqs("2 tens 5 ones {S} 5 tens 2 ones", "4 tens {S} 40 ones"), a="25 &lt; 52 · 40 = 40, so ="),
    ],
    exit=[
        dict(wide=True, prompt=SYM, svg=row_lab([(b10(53), "A"), (b10(47), "B")], gap=70), work=eq("5 tens 3 ones {S} 4 tens 7 ones"), a="53 &gt; 47"),
        dict(wide=True, prompt="Ali has 3 tens and 6 ones. Sara has 4 tens. Who has more stickers?", svg=row_lab([(bag(3, 6), "Ali"), (bag(4, 0), "Sara")], gap=70),
             work=choices(["Ali", "Sara"]) + eq(STEM), a="Sara. 40 is greater than 36."),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 12 · Compare objects"
L["guide_url"] = "https://drive.google.com/file/d/19qIlNz3a1rgPd1aGeYyJUjyyzgvOoz69/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To compare two groups, count the tens first; more tens means more objects. If the tens are the same, compare the ones: “___ is greater than ___.” “___ is less than ___.”</p>
<div class="dnm"><b>Do not miss:</b> a group with more loose ones can still have fewer objects (2 tens 3 ones is more than 1 ten 9 ones).</div>
<h4>Key model</h4><p>Two groups side by side as base 10, ten frames or bags of 10, with a name underneath each.</p>
<h4>Avoid</h4><p>Comparing the ones first. Judging by how big the picture looks.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: add, shapes, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read base 10: 3 tens 4 ones is 34.</li><li>Count full ten frames in 10s, then the ones: 28.</li><li>50 is 5 tens.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read tens and ones from base 10, count the rods in 10s together before comparing.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greater than</b> = more</li><li><b>less than</b> = fewer</li><li><b>equal to</b> = the same</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens does each group have?”</li><li>“The tens are the same. Now what do we compare?”</li><li>“Say it in a sentence, then write the symbol.”</li></ul>
<h4>Routine</h4><p>Count the tens, compare the tens, then the ones if needed. Say the sentence, then write &lt;, &gt; or =. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Mo and Tiny: 2 tens beats 1 ten, even with 9 loose ones.</li><li>17 and 21: fewer tens, so less than.</li><li>32 as base 10 and as ten frames: equal to.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares the ones first:</b> “Tens first. Who has more tens?”</li><li><b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the tens, partner B says the sentence. Swap for each problem.</p>
<h4>Watch for</h4><ul><li><b>Agrees with Ron because 9 &gt; 2:</b> “What should we compare first?”</li><li><b>Draws 16 as 16 rods:</b> “How many tens in 16? How many ones?”</li></ul>
<h4>If stuck</h4><p>Cover the ones with a hand; compare the tens alone.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods, cubes and ten frames on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count tens, compare tens, then ones, say the sentence. Leave the tens and ones words (★★★) until symbols are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>53 &gt; 47. Shows: compares the tens first.</li><li>Sara has more: 40 &gt; 36. Shows: compares the value, not how many pieces.</li></ul>
<h4>Show call</h4><p>Show 58 and 6 tens. “Which is greater? How do you know?” (6 tens, because 6 tens is more than 5 tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than ___.” “___ is less than ___.” “___ is equal to ___.”</p><h4>Support</h4><p>Rods and cubes on the tables. A card with &lt; and &gt; and an open mouth drawn on each.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point before they circle.")
L["learn_guide"] = _gd(point="Compare the tens first. If the tens are the same, compare the ones.",
                       ell="Pre-teach 3 words only: greater than, less than, equal to. Show with two piles of cubes.",
                       student="“24 is greater than 21.” Rehearse: choral, partner, on your own.",
                       tier2="Cover the ones with a card; compare the tens alone first.")
for p, g in zip(L["prereq"], [
    _gd(point="Read tens and ones from base 10.", say="“Count the rods in 10s, then the ones.”", ell="Frame: “___ tens and ___ ones.”",
        tier2="Touch and count each rod: 10, 20, 30.", watch="Writing 7 (counts rods and cubes as ones). Response: “Each rod is 10.”",
        stuck="Gate: if students cannot read base 10, count the rods in 10s together first."),
    _gd(point="Count objects: 10s first, then 1s.", say="“A full frame is 10. Count 10, 20, then the ones.”", ell="Frame: “___ tens and ___ ones is ___.”",
        tier2="Touch each full frame: 10, 20. Then count on: 21, 22 ...", watch="Counting every counter from 1 and losing count. Response: “Count the full frames in 10s first.”"),
    _gd(point="A multiple of 10 as tens.", say="“Count in 10s to 50. How many 10s?”", ell="Show 5 fingers as you count 10, 20, 30, 40, 50.",
        tier2="Lay out 5 rods.", watch="Writing 50. Response: “How many tens, not how many ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="More tens means more, even with more ones.", say="“Count the bags first.”", student="“Mo has 23. Tiny has 19. Mo has more.”",
        ell="Frame: “___ has more.”", tier2="Cover the loose ones; compare the bags.",
        watch="Choosing Tiny for 9 loose. Response: “Who has more bags of 10?”"),
    _gd(point="Less than with the symbol.", say="“1 ten is less than 2 tens.”", student="“17 is less than 21.”",
        ell="Say the sentence before writing.", tier2="Draw an open mouth facing 21.",
        watch="Writing &gt;. Response: “The open side faces the greater number.”"),
    _gd(point="Equal to: different pictures, same amount.", say="“Count both. Are they the same?”", student="“32 is equal to 32.”",
        ell="Teach “equal” with two equal cube towers.", tier2="Count the ten frames in 10s.",
        watch="Saying B is more because it looks bigger. Response: “Count. How many in each?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find the fewer group.", say="“Who has fewer tens?”", student="“Mo has fewer. 38 is less than 40.”",
        ell="Teach “fewer” with two piles of cubes.", tier2="Count each set of rods in 10s.",
        watch="Choosing Rosie because 8 &gt; 0. Response: “Tens first.”"),
    _gd(point="Same digits, different places.", say="“Tens in A? Tens in B?”", student="“45 is less than 54.”",
        ell="Frame: “___ is less than ___.”", tier2="Point to the rods only.",
        watch="Saying they are equal. Response: “Count the rods. Are they the same?”"),
    _gd(point="Spot the error: comparing the ones first.", say="“What did Ron compare? What should Ron compare?”", student="“False. Dora has 4 tens. Dora has more.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Cover the loose beads.",
        watch="Saying true. Response: “Count the bags of 10 first.”"),
    _gd(point="Draw two numbers and compare.", say="“Same tens. Who has more ones?”", student="“16 is greater than 12.”",
        ell="Model a rod as a long line and a one as a dot.", tier2="Give rods and cubes to build first.",
        watch="Drawing 16 rods. Response: “How many tens in 16?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="A ten is more than ones alone.", steps="1. A is 1 ten: 10. 2. B is 7 ones. 3. 10 is greater than 7. 4. Write &gt;.",
        tell="“The open side faces the greater number.”", ell="Frame: “10 is greater than 7.”", tier2="Build with a rod and cubes.",
        watch="Writing &lt; because B has more pieces. Response: “Count. How many in each?”"),
    _gd(point="Compare the tens.", steps="1. A has 2 tens. 2. B has 3 tens. 3. 2 tens is less. 4. Write &lt;.",
        tell="“Tens first.”", ell="Frame: “26 is less than 31.”", tier2="Cover the ones.",
        watch="Writing &gt; because 6 &gt; 1. Response: “Who has more tens?”"),
    _gd(point="Equal to with different pictures.", steps="1. Count A: 15. 2. Count B: 15. 3. They are the same. 4. Write =.",
        tell="“Same amount means equal.”", ell="Frame: “15 is equal to 15.”", tier2="Count each in 10s and 1s.",
        watch="Writing &gt; for the bigger picture. Response: “Count both.”"),
    _gd(point="★★ Write the numbers, then compare.", steps="1. A: 4 bags and 1: 41. 2. B: 3 bags and 7: 37. 3. 4 tens is more. 4. Write 41 &gt; 37.",
        tell="“Each bag is 10.”", ell="Frame: “___ is greater than ___.”", tier2="Count the bags in 10s first.",
        watch="Writing 37 &gt; 41. Response: “Who has more bags of 10?”"),
    _gd(point="★★ Fewer in a story.", steps="1. Ron: 24. 2. Jo: 18. 3. 1 ten is less than 2 tens. 4. Jo has fewer.",
        tell="“Fewer means less than.”", ell="Teach “fewer” with cubes.", tier2="Write each number under the picture first.",
        watch="Choosing Ron because 4 &lt; 8. Response: “Tens first.”"),
    _gd(point="★★ Draw and compare.", steps="1. Draw 11: 1 rod, 1 one. 2. Draw 21: 2 rods, 1 one. 3. Compare the rods. 4. 11 is less than 21.",
        tell="“Draw a rod as a line, a one as a dot.”", ell="Frame: “11 is less than 21.”", tier2="Build with rods first.",
        watch="Drawing 11 as 11 rods. Response: “How many tens in 11?”"),
    _gd(point="★★★ Reason: more ones does not mean more.", steps="1. Mo: 2 tens 9 ones. 2. Kim: 3 tens. 3. 3 tens is more. 4. No, Kim has more.",
        tell="“Compare the tens before the ones.”", ell="Frame: “No, because ___ has more tens.”", tier2="Build 29 and 30 with rods.",
        watch="Agreeing with Mo. Response: “Count the tens.”", reveals="Knows the tens decide. Skip if overloaded."),
    _gd(point="★★★ Compare from tens and ones words.", steps="1. 2 tens 5 ones is 25. 2. 5 tens 2 ones is 52. 3. Write &lt;. 4. 4 tens and 40 ones are both 40: write =.",
        tell="“Write the number first.”", ell="Read each part aloud with the teacher.", tier2="Build with rods and cubes.",
        watch="Writing &gt; for 4 tens because 40 looks bigger. Response: “How many is 40 ones?”", reveals="Reads tens and ones words. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Compare two groups using the tens.", reveals="53 &gt; 47.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing &lt; because 7 &gt; 3. Note it; do not correct during the exit ticket."),
    _gd(point="More pieces does not mean more: compare the tens.", reveals="Sara: 40 is greater than 36.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Choosing Ali (more pieces). Note it for the warm-up tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up (Qatar: no US coins), student line, intro / steps / tools ----------
WARM4 = [
    calc("8 + 6 =", "14", "Addition", "fluency"),
    Wm(wq("Circle the <b>hexagon</b>.", shape_row(["triangle", "square", "hexagon", "circle"], s=46, gap=22)), "the hexagon (3rd shape)", "Circle the hexagon.", "Shape", "last term"),
    Wm(big("7 + {B} = 15"), "8", "7 + ___ = 15", "Missing number", "last month"),
    Wm(wq("What number is the arrow on?", nl100(60), "{B}"), "60", "What number is the arrow on?", "Number line", "last week"),
]
BU = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we count tens and ones.", steps=["Count the tens: 10, 20, 30.", "Count on the ones: 31, 32, 33, 34.", "Write 34."], tools=[BU(34)]),
        dict(intro="In this problem we count counters on ten frames.", steps=["Count the full frames: 10, 20.", "Count on: 21 ... 28.", "Write 28."], tools=[{"k": "tenframe", "count": 28, "frames": 3}]),
        dict(intro="In this problem we find the tens in 50.", steps=["Count in tens to 50: 10, 20, 30, 40, 50.", "That is 5 tens.", "Write 5."], tools=[BU(50)]),
    ],
    "ido": [
        dict(intro="In this problem Mo and Tiny have bags of 10 marbles.", steps=["Count Mo's tens and ones: 23.", "Count Tiny's: 19.", "Compare the tens: 2 tens is more than 1 ten.", "Circle Mo."],
             tools=[BU(23), BU(19), CMP(23, 19)], point="Tens are worth more than ones, so we compare the tens first: 2 tens is more than 1 ten and 9 ones."),
        dict(intro="In this problem we compare 17 and 21.", steps=["A has 1 ten. B has 2 tens.", "1 ten is less.", "Say: “17 is less than 21.”", "Write &lt;."], tools=[BU(17), BU(21), CMP(17, 21)]),
        dict(intro="In this problem two pictures look different.", steps=["Count A: 32.", "Count B: 32.", "Same number: write =."], tools=[BU(32), {"k": "tenframe", "count": 32, "frames": 4}]),
    ],
    "wedo": [
        dict(intro="In this problem Rosie and Mo collect shells.", steps=["Count the tens: 4 and 3.", "3 tens is fewer.", "Mo has fewer: 38 is less than 40."], tools=[BU(40), BU(38), CMP(38, 40)]),
        dict(intro="In this problem the digits are the same, in different places.", steps=["A: 4 tens 5 ones. B: 5 tens 4 ones.", "Compare the tens: 4 is less than 5.", "Write &lt;."], tools=[BU(45), BU(54), CMP(45, 54)]),
        dict(intro="In this problem we check Ron's idea.", steps=["Dora: 4 tens 2 ones, 42.", "Ron: 3 tens 9 ones, 39.", "Compare the tens first: Dora has more.", "Circle False."], tools=[BU(42), BU(39)]),
        dict(intro="In this problem we draw base 10 for 16 and 12.", steps=["Draw 16: 1 ten, 6 ones.", "Draw 12: 1 ten, 2 ones.", "Same tens. 6 ones is more."], tools=[BU(16), BU(12)]),
    ],
    "youdo": [
        dict(intro="In this problem we compare 10 and 7.", tools=[BU(10), BU(7), CMP(10, 7)]),
        dict(intro="In this problem we compare 26 and 31.", tools=[BU(26), BU(31), CMP(26, 31)]),
        dict(intro="In this problem we compare 15 and 15.", tools=[BU(15), CMP(15, 15)]),
        dict(intro="In this problem we write how many, then compare.", tools=[BU(41), BU(37), CMP(41, 37)]),
        dict(intro="In this problem Ron and Jo have bags of 10 cookies.", tools=[BU(24), BU(18)]),
        dict(intro="In this problem we draw base 10 for 11 and 21.", tools=[BU(11), BU(21)]),
        dict(intro="In this problem we check Mo's idea.", tools=[BU(29), BU(30), CMP(29, 30)]),
        dict(intro="In this problem we compare tens and ones words.", tools=[BU(25), BU(52), BU(40)]),
    ],
    "exit": [
        dict(intro="In this problem we compare 53 and 47.", steps=["Compare the tens: 5 and 4.", "5 tens is greater.", "Write &gt;."]),
        dict(intro="In this problem Ali and Sara have stickers.", steps=["Ali: 36. Sara: 40.", "Compare the tens: 4 tens is more.", "Circle Sara."]),
    ],
}, WARM4, "In this lesson we will compare two groups. We count the tens first, then the ones. We say greater than, less than or equal to.",
   "Count on from 8 with fingers; trace each shape and count the sides; count on from 7 to 15; count in 10s along the line.",
   learn=dict(intro="In this part we learn 3 words: greater than, less than, equal to.",
              point="Tens are worth more than ones, so compare the tens first. Only when the tens are the same do we compare the ones."))
