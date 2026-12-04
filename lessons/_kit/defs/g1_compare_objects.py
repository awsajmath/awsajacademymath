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
    warm=[],   # replaced by the 4-box spaced warm-up (yb18)
    prereq=[
        dict(q=f'Write the number.<div class="vis">{b10(34, s=11)}</div> {SBOX}', a="34", slide="3 tens and 4 ones. Write the number."),
        dict(q=f'Count the counters.<div class="vis">{tfn(28, cell=22, per=3)}</div> {SBOX}', a="28", slide="Ten frames. Count the counters."),
        dict(q=f'Write how many tens are in 50.<p class="big">{SBOX} tens</p>', a="5", slide="Write how many tens are in 50."),
    ],
    intro=dict(
        vocab=[("greater than", "more"), ("less than", "fewer"), ("equal to", "the same")],
        svg=row_lab([(b10(24), "24"), (b10(21), "21")], gap=70),
        rule="Compare the tens first. If the tens are the same, compare the ones.",
        stem="___ is greater than ___. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Omar and Aisha have marbles. Each bag has 10 marbles. Who has more? Circle the name.", svg=row_lab([(bag(2, 3), "Omar"), (bag(1, 9), "Aisha")], gap=70),
             work=eq("Omar has {S}. Aisha has {S}.") + choices(["Omar", "Aisha"]), a="Omar has 23. Aisha has 19. Omar has more.",
             notes="THINK ALOUD: 'Count the bags of 10 first. Omar has 2 tens, Aisha has 1 ten.' SAY: '2 tens is more than 1 ten, so Omar has more, even though Aisha has 9 loose ones.' Write 23 > 19."),
        dict(prompt=SYM, svg=row_lab([(b10(17), "A"), (b10(21), "B")], gap=70), work=eq("17 {S} 21"), a="17 < 21",
             notes="SAY: 'A has 1 ten, B has 2 tens. A has fewer.' Model: '17 is less than 21.' Write &lt;. SAY: 'The open side faces the greater number.'"),
        dict(prompt=SYM, svg=row_lab([(b10(32), "A"), (tfn(32, cell=18, per=2), "B")], gap=60), work=eq("32 {S} 32"), a="32 = 32",
             notes="ASK: 'Do they look the same?' (No.) Count each: both are 32. SAY: 'Different pictures, same number. 32 is equal to 32.' Write =."),
    ],
    wedo=[
        dict(prompt="Mona and Omar have shells. Who has fewer shells? Circle the name.", svg=row_lab([(b10(40), "Mona"), (b10(38), "Omar")], gap=70),
             work=eq("{S} has fewer.") + choices(["Mona", "Omar"]), a="Omar. Mona has 40, Omar has 38. 38 is less than 40.",
             notes="ASK: 'How many tens does each have?' (4 and 3). 'Who has fewer tens?' Partners decide, then say: '38 is less than 40.'"),
        dict(prompt=SYM, svg=row_lab([(b10(45), "A"), (b10(54), "B")], gap=70), work=eq("45 {S} 54"), a="45 < 54",
             notes="SAY: 'Same digits, different places.' ASK: 'Tens in A? Tens in B?' (4 and 5). Choral: '45 is less than 54.'"),
        dict(prompt="Rami says: “I have more beads. 9 is more than 2.” Circle True or False.", svg=row_lab([(bag(4, 2), "Noor"), (bag(3, 9), "Rami")], gap=70),
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + eq("{S} has more."), a="False. Noor has 42, Rami has 39. Noor has more.",
             notes="ASK: 'What did Rami compare first?' (the ones). 'What should we compare first?' (the tens). Cold call: 'Noor has 4 tens, so Noor has more.'"),
        dict(prompt="Draw base 10 to show 16 &gt; 12.", svg=draw2(16, 12, '&gt;'), a="16: 1 ten and 6 ones. 12: 1 ten and 2 ones.",
             notes="Partner A draws 16, partner B draws 12. ASK: 'Same tens. Who has more ones?' Choral: '16 is greater than 12.'"),
    ],
    youdo=[
        dict(stars=1, prompt=SYM, svg=row_lab([(b10(10), "A"), (b10(7), "B")], gap=70), work=eq("10 {S} 7"), a="10 > 7"),
        dict(stars=1, prompt=SYM, svg=row_lab([(b10(26), "A"), (b10(31), "B")], gap=70), work=eq("26 {S} 31"), a="26 < 31"),
        dict(stars=1, prompt=SYM, svg=row_lab([(tfn(15, cell=20, per=2), "A"), (b10(15), "B")], gap=70), work=eq("15 {S} 15"), a="15 = 15"),
        dict(stars=2, prompt="Write how many. Then write &lt;, &gt; or =.", svg=row_lab([(bag(4, 1), "A"), (bag(3, 7), "B")], gap=60),
             work=eq("{S} {S} {S}"), a="41 > 37"),
        dict(stars=2, prompt="Rami and Salma have cookies. Each bag has 10 cookies. Who has fewer? Circle the name.", svg=row_lab([(bag(2, 4), "Rami"), (bag(1, 8), "Salma")], gap=70),
             work=eq("{S} is less than {S}.") + choices(["Rami", "Salma"]), a="18 is less than 24. Salma has fewer."),
        dict(stars=2, prompt="Draw base 10 to show 11 &lt; 21.", svg=draw2(11, 21, '&lt;'), a="11: 1 ten and 1 one. 21: 2 tens and 1 one."),
        dict(stars=3, prompt="Omar has 29 marbles. Khalid has 30 marbles. Omar says: “I have more. 9 is more than 0.” Is Omar right? Circle Yes or No. Then write why.",
             work=yes_no() + lines(1), a="No. Khalid has 3 tens, Omar has 2 tens. 30 > 29, so Khalid has more."),
        dict(stars=3, prompt=SYM, work=eqs("2 tens 5 ones {S} 5 tens 2 ones", "4 tens {S} 40 ones"), a="25 < 52 · 40 = 40, so ="),
    ],
    exit=[
        dict(wide=True, prompt=SYM, svg=row_lab([(b10(53), "A"), (b10(47), "B")], gap=70), work=eq("5 tens 3 ones {S} 4 tens 7 ones"), a="53 > 47"),
        dict(wide=True, prompt="Ali has 3 tens and 6 ones. Sara has 4 tens. Who has more stickers? Circle the name.", svg=row_lab([(bag(3, 6), "Ali"), (bag(4, 0), "Sara")], gap=70),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: add, shape, missing number, number line.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read base 10: 3 tens 4 ones is 34.</li><li>Count full ten frames in 10s, then the ones: 28.</li><li>50 is 5 tens.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read tens and ones from base 10, count the rods in 10s together before comparing.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greater than</b> = more</li><li><b>less than</b> = fewer</li><li><b>equal to</b> = the same</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens does each group have?”</li><li>“The tens are the same. Now what do we compare?”</li><li>“Say it in a sentence, then write the symbol.”</li></ul>
<h4>Routine</h4><p>Count the tens, compare the tens, then the ones if needed. Say the sentence, then write &lt;, &gt; or =. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Omar and Aisha: 2 tens beats 1 ten, even with 9 loose ones.</li><li>17 and 21: fewer tens, so less than.</li><li>32 as base 10 and as ten frames: equal to.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares the ones first:</b> “Tens first. Who has more tens?”</li><li><b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the tens, partner B says the sentence. Swap for each problem.</p>
<h4>Watch for</h4><ul><li><b>Agrees with Rami because 9 &gt; 2:</b> “What should we compare first?”</li><li><b>Draws 16 as 16 rods:</b> “How many tens in 16? How many ones?”</li></ul>
<p>We Do 1 is partly worked: both numbers are written (Noor 34, Yousef 28). Students compare the tens and circle the name.</p>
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
    _gd(point="More tens means more, even with more ones.", say="“Count the bags first.”", student="“Omar has 23. Aisha has 19. Omar has more.”",
        ell="Frame: “___ has more.”", tier2="Cover the loose ones; compare the bags.",
        watch="Choosing Aisha for 9 loose. Response: “Who has more bags of 10?”"),
    _gd(point="Less than with the symbol.", say="“1 ten is less than 2 tens.”", student="“17 is less than 21.”",
        ell="Say the sentence before writing.", tier2="Draw an open mouth facing 21.",
        watch="Writing &gt;. Response: “The open side faces the greater number.”"),
    _gd(point="Equal to: different pictures, same amount.", say="“Count both. Are they the same?”", student="“32 is equal to 32.”",
        ell="Teach “equal” with two equal cube towers.", tier2="Count the ten frames in 10s.",
        watch="Saying B is more because it looks bigger. Response: “Count. How many in each?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find the fewer group.", say="“Who has fewer tens?”", student="“Omar has fewer. 38 is less than 40.”",
        ell="Teach “fewer” with two piles of cubes.", tier2="Count each set of rods in 10s.",
        watch="Choosing Mona because 8 &gt; 0. Response: “Tens first.”"),
    _gd(point="Same digits, different places.", say="“Tens in A? Tens in B?”", student="“45 is less than 54.”",
        ell="Frame: “___ is less than ___.”", tier2="Point to the rods only.",
        watch="Saying they are equal. Response: “Count the rods. Are they the same?”"),
    _gd(point="Spot the error: comparing the ones first.", say="“What did Rami compare? What should Rami compare?”", student="“False. Noor has 4 tens. Noor has more.”",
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
    _gd(point="★★ Fewer in a story.", steps="1. Rami: 24. 2. Salma: 18. 3. 1 ten is less than 2 tens. 4. Salma has fewer.",
        tell="“Fewer means less than.”", ell="Teach “fewer” with cubes.", tier2="Write each number under the picture first.",
        watch="Choosing Rami because 4 &lt; 8. Response: “Tens first.”"),
    _gd(point="★★ Draw and compare.", steps="1. Draw 11: 1 rod, 1 one. 2. Draw 21: 2 rods, 1 one. 3. Compare the rods. 4. 11 is less than 21.",
        tell="“Draw a rod as a line, a one as a dot.”", ell="Frame: “11 is less than 21.”", tier2="Build with rods first.",
        watch="Drawing 11 as 11 rods. Response: “How many tens in 11?”"),
    _gd(point="★★★ Reason: more ones does not mean more.", steps="1. Omar: 2 tens 9 ones. 2. Khalid: 3 tens. 3. 3 tens is more. 4. No, Khalid has more.",
        tell="“Compare the tens before the ones.”", ell="Frame: “No, because ___ has more tens.”", tier2="Build 29 and 30 with rods.",
        watch="Agreeing with Omar. Response: “Count the tens.”", reveals="Knows the tens decide. Skip if overloaded."),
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
    Wm(wq("Write the number the arrow is on.", nl100(60), "{B}"), "60", "Write the number the arrow is on.", "Number line", "last week"),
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
        dict(intro="In this problem Omar and Aisha have bags of 10 marbles.", steps=["Count Omar's tens and ones: 23.", "Count Aisha's: 19.", "Compare the tens: 2 tens is more than 1 ten.", "Circle Omar."],
             tools=[BU(23), BU(19), CMP(23, 19)], point="Tens are worth more than ones, so we compare the tens first: 2 tens is more than 1 ten and 9 ones."),
        dict(intro="In this problem we compare 17 and 21.", steps=["A has 1 ten. B has 2 tens.", "1 ten is less.", "Say: “17 is less than 21.”", "Write &lt;."], tools=[BU(17), BU(21), CMP(17, 21)]),
        dict(intro="In this problem two pictures look different.", steps=["Count A: 32.", "Count B: 32.", "Same number: write =."], tools=[BU(32), {"k": "tenframe", "count": 32, "frames": 4}]),
    ],
    "wedo": [
        dict(intro="In this problem Mona and Omar have shells.", steps=["Count the tens: 4 and 3.", "3 tens is fewer.", "Omar has fewer: 38 is less than 40."], tools=[BU(40), BU(38), CMP(38, 40)]),
        dict(intro="In this problem the digits are the same, in different places.", steps=["A: 4 tens 5 ones. B: 5 tens 4 ones.", "Compare the tens: 4 is less than 5.", "Write &lt;."], tools=[BU(45), BU(54), CMP(45, 54)]),
        dict(intro="In this problem we check Rami's idea.", steps=["Noor: 4 tens 2 ones, 42.", "Rami: 3 tens 9 ones, 39.", "Compare the tens first: Noor has more.", "Circle False."], tools=[BU(42), BU(39)]),
        dict(intro="In this problem we draw base 10 for 16 and 12.", steps=["Draw 16: 1 ten, 6 ones.", "Draw 12: 1 ten, 2 ones.", "Same tens. 6 ones is more."], tools=[BU(16), BU(12)]),
    ],
    "youdo": [
        dict(intro="In this problem we compare 10 and 7.", tools=[BU(10), BU(7), CMP(10, 7)]),
        dict(intro="In this problem we compare 26 and 31.", tools=[BU(26), BU(31), CMP(26, 31)]),
        dict(intro="In this problem we compare 15 and 15.", tools=[BU(15), CMP(15, 15)]),
        dict(intro="In this problem we write how many, then compare.", tools=[BU(41), BU(37), CMP(41, 37)]),
        dict(intro="In this problem Rami and Salma have bags of 10 cookies.", tools=[BU(24), BU(18)]),
        dict(intro="In this problem we draw base 10 for 11 and 21.", tools=[BU(11), BU(21)]),
        dict(intro="In this problem we check Omar's idea.", tools=[BU(29), BU(30), CMP(29, 30)]),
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


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): exit tools, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402
from lessons import _gd as _gdL  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gdL(support=d)


def _c(a, b, la="A", lb="B"):
    rel = "greater than" if a > b else ("less than" if a < b else "equal to")
    same = a // 10 == b // 10
    return dict(concrete=[f"Build {la}: {a // 10} rods and {a % 10} cubes. Build {lb}: {b // 10} rods and {b % 10} cubes.",
                          "Line up the rods side by side." + (" Same rods: line up the cubes." if same else ""),
                          f"{'More cubes' if same else 'More rods'} means more."],
                visual=[f"Write {a} and {b} in a tens and ones chart.", f"Mark {a} and {b} on a number line: further right is greater."],
                say=f"“{a} is {rel} {b}.” {'The tens are the same, so we compare the ones.' if same else 'Tens first: tens are worth more than ones.'}",
                tools=[CMP(a, b), BU(a), BU(b)])


_sup(L["prereq"][0], concrete=["Build 34: 3 rods and 4 cubes.", "Count the rods in 10s: 10, 20, 30.", "Count on the cubes: 31, 32, 33, 34."], visual=["Draw 3 sticks and 4 dots.", "Write 3 under T, 4 under O."],
     say="“3 tens and 4 ones is 34.”", tools=[BU(34), {"k": "pvchart", "cols": ["T", "O"], "digits": 34}])
_sup(L["prereq"][1], concrete=["Fill 2 ten frames with counters: 10, 20.", "Put 8 on the third frame. Count on: 21 ... 28."], visual=["Ring each full frame and write 10.", "Count on the rest."],
     say="“A full frame is 10. 10, 20, then 21 to 28.”", tools=[{"k": "tenframe", "count": 28, "frames": 3}, BU(28)])
_sup(L["prereq"][2], concrete=["Lay down rods while counting: 10, 20, 30, 40, 50.", "Count the rods: 5."], visual=["Draw a number line in 10s to 50.", "Count the jumps: 5."],
     say="“50 is 5 tens.”", tools=[BU(50), {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[10 * i, 10 * i + 10, "+10"] for i in range(5)]}])
_sup(L["ido"][0], **_c(23, 19, "Omar", "Aisha"))
_sup(L["ido"][1], **_c(17, 21))
_sup(L["ido"][2], **_c(32, 32) | dict(say="“Different pictures, same number: 32 is equal to 32.”", tools=[BU(32), {"k": "tenframe", "count": 32, "frames": 4}, CMP(32, 32)]))
_sup(L["wedo"][0], **_c(40, 38, "Mona", "Omar"))
_sup(L["wedo"][1], **_c(45, 54))
_sup(L["wedo"][2], **_c(42, 39, "Noor", "Rami") | dict(say="“Rami compared the ones. Tens first: Noor has 4 tens, so Noor has more. False.”"))
_sup(L["wedo"][3], **_c(16, 12) | dict(visual=["Draw 16: 1 line (ten) and 6 dots.", "Draw 12: 1 line and 2 dots.", "Same tens: 6 dots is more."]))
_sup(L["youdo"][0], **_c(10, 7))
_sup(L["youdo"][1], **_c(26, 31))
_sup(L["youdo"][2], **_c(15, 15))
_sup(L["youdo"][3], **_c(41, 37))
_sup(L["youdo"][4], **_c(24, 18, "Rami", "Salma"))
_sup(L["youdo"][5], **_c(11, 21) | dict(visual=["Draw 11: 1 line and 1 dot.", "Draw 21: 2 lines and 1 dot.", "Compare the lines."]))
_sup(L["youdo"][6], **_c(29, 30, "Omar", "Khalid") | dict(say="“Khalid has 3 tens, Omar has 2 tens. 30 is greater than 29, so Omar is wrong.”"))
_sup(L["youdo"][7], concrete=["Build 2 tens 5 ones and 5 tens 2 ones with rods and cubes.", "Build 4 rods. Build 40 cubes and swap each 10 for a rod: 4 rods."], visual=["Write the number for each: 25, 52, 40, 40.", "Then compare."],
     say="“Write the number first. 40 ones is the same as 4 tens.”", tools=[BU(25), BU(52), {"k": "bundles", "tens": 0, "ones": 40}, CMP(25, 52)])
_settools(L["exit"][0], [BU(53), BU(47), CMP(53, 47)])
_sup(L["exit"][0], **_c(53, 47))
_settools(L["exit"][1], [BU(36), BU(40), CMP(36, 40)])
_sup(L["exit"][1], **_c(36, 40, "Ali", "Sara"))

L["warm4_guides"] = [
    _gdL(intro="In this box we add 8 and 6.", steps=["Show 8 on a ten frame.", "Move 2 from the 6 to make 10.", "10 and 4 is 14."], point="Make 10 first: 6 is 2 and 4.",
         ell="Frame: “8 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 13 or 15. Response: “Fill the frame first.”",
         tools=[{"k": "tenframe", "count": 8, "count2": 6}],
         support=dict(concrete=["Put 8 and 6 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 4 is 14."], visual=["Draw a number line 0 to 20.", "Jump 2 to 10, then 4 more."],
                      say="“Make 10. 10 and 4 is 14.”", tools=[{"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}])),
    _gdL(intro="In this box we find the hexagon.", steps=["Count the sides of each shape.", "The hexagon has 6 sides.", "Circle it."], point="A hexagon has 6 straight sides.",
         ell="Frame: “A hexagon has ___ sides.”", tier2="Trace each side.", watch="Circling the square. Response: “Count the sides: 6?”",
         tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "hexagon", "circle"], "show": ["sides"]}],
         support=dict(concrete=["Give card shapes or pattern blocks.", "Count the sides of each.", "Hold up the one with 6."], visual=["Tally the sides of each shape.", "Circle the one with 6."],
                      say="“6 sides: a hexagon.”", tools=[{"k": "patternblocks", "pieces": ["hexagon", "triangle"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "hexagon", "circle"], "show": ["sides"]}])),
    _gdL(intro="In this box we find the missing number.", steps=["Start at 7.", "Count on to 15: 8 jumps.", "Write 8."], point="7 and what make 15? Count on: 3 to make 10, then 5 more.",
         ell="Frame: “7 + ___ = 15.”", tier2="Use two ten frames.", watch="Writing 22 (added). Response: “What goes with 7 to make 15?”",
         tools=[{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}],
         support=dict(concrete=["Put 7 counters on a ten frame.", "Add counters until there are 15: 3 to fill, then 5.", "Count what you added: 8."], visual=["Draw a jump from 7 to 10 (3), then 10 to 15 (5).", "3 + 5 = 8."],
                      say="“7 needs 8 more to make 15.”", tools=[{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}])),
    _gdL(intro="In this box we read a number line in 10s.", steps=["Count the marks in 10s.", "Stop at the arrow.", "Write 60."], point="Each interval is 10.",
         ell="Frame: “The arrow is on ___.”", tier2="Touch each mark and count in 10s.", watch="Writing 6. Response: “Each jump is 10.”",
         tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 60, "show": "?"}]}],
         support=dict(concrete=["Lay 6 rods end to end.", "Count in 10s: 60."], visual=["Write 10, 20, 30 ... under the marks.", "Read the mark under the arrow."],
                      say="“6 jumps of 10 is 60.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 60, "show": "?"}]}, BU(60)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "hexagon", "circle"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 60, "show": "?"}]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 28, "frames": 3}, {"k": "counters", "n": 28, "rows": 5}, {"k": "bundles", "tens": 2, "ones": 8}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "compare", "a": 23, "b": 19}, {"k": "numberline", "from": 10, "to": 30, "marks": [23, 19]}, {"k": "bundles", "tens": 2, "ones": 3}],
        [{"k": "compare", "a": 17, "b": 21}, {"k": "numberline", "from": 10, "to": 30, "marks": [17, 21]}, {"k": "bundles", "tens": 1, "ones": 7}],
        [{"k": "compare", "a": 32, "b": 32}, {"k": "tenframe", "count": 32, "frames": 4}, {"k": "numberline", "from": 30, "to": 40, "marks": [32, 32]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 38, "b": 40}, {"k": "numberline", "from": 30, "to": 50, "marks": [38, 40]}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "compare", "a": 45, "b": 54}, {"k": "numberline", "from": 40, "to": 60, "marks": [45, 54]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "compare", "a": 42, "b": 39}, {"k": "numberline", "from": 30, "to": 50, "marks": [42, 39]}, {"k": "bundles", "tens": 4, "ones": 2}],
        [{"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 16, "b": 12}, {"k": "cube", "towers": [16, 12]}],
    ],
    "youdo": [
        [{"k": "compare", "a": 10, "b": 7}, {"k": "cube", "towers": [10, 7]}, {"k": "matchline", "a": 10, "b": 7, "spread": "tricky"}],
        [{"k": "compare", "a": 26, "b": 31}, {"k": "numberline", "from": 20, "to": 40, "marks": [26, 31]}, {"k": "bundles", "tens": 2, "ones": 6}],
        [{"k": "compare", "a": 15, "b": 15}, {"k": "cube", "towers": [15, 15]}, {"k": "numberline", "from": 0, "to": 20, "marks": [15, 15]}],
        [{"k": "compare", "a": 41, "b": 37}, {"k": "numberline", "from": 30, "to": 50, "marks": [41, 37]}, {"k": "bundles", "tens": 4, "ones": 1}],
        [{"k": "compare", "a": 24, "b": 18}, {"k": "numberline", "from": 10, "to": 30, "marks": [24, 18]}, {"k": "bundles", "tens": 2, "ones": 4}],
        [{"k": "base10", "a": 11, "b": 21, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 11, "b": 21}, {"k": "numberline", "from": 10, "to": 30, "marks": [11, 21]}],
        [{"k": "compare", "a": 29, "b": 30}, {"k": "numberline", "from": 20, "to": 40, "marks": [29, 30]}, {"k": "bundles", "tens": 2, "ones": 9}],
        [{"k": "compare", "a": 25, "b": 52}, {"k": "numberline", "from": 20, "to": 60, "marks": [25, 52]}, {"k": "bundles", "tens": 2, "ones": 5}],
    ],
    "exit": [
        [{"k": "compare", "a": 53, "b": 47}, {"k": "numberline", "from": 40, "to": 60, "marks": [53, 47]}, {"k": "bundles", "tens": 5, "ones": 3}],
        [{"k": "compare", "a": 36, "b": 40}, {"k": "numberline", "from": 30, "to": 50, "marks": [36, 40]}, {"k": "bundles", "tens": 3, "ones": 6}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}),
        ({"k": "patternblocks", "pieces": ["hexagon", "triangle"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "hexagon", "circle"], "show": ["sides"]}),
        ({"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 60, "show": "?"}]}, {"k": "bundles", "tens": 6, "ones": 0}),
    ],
    "prereq": [
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "tenframe", "count": 28, "frames": 3}, {"k": "bundles", "tens": 2, "ones": 8}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
    ],
    "ido": [
        ({"k": "base10", "a": 23, "b": 19, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 30, "marks": [23, 19]}),
        ({"k": "base10", "a": 17, "b": 21, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 30, "marks": [17, 21]}),
        ({"k": "base10", "a": 32, "b": 32, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "marks": [32, 32]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 38, "b": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "marks": [38, 40]}),
        ({"k": "base10", "a": 45, "b": 54, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 60, "marks": [45, 54]}),
        ({"k": "base10", "a": 42, "b": 39, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "marks": [42, 39]}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 16, "b": 12}),
    ],
    "youdo": [
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 20, "marks": [10, 7]}),
        ({"k": "base10", "a": 26, "b": 31, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 40, "marks": [26, 31]}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 20, "marks": [15, 15]}),
        ({"k": "base10", "a": 41, "b": 37, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "marks": [41, 37]}),
        ({"k": "base10", "a": 24, "b": 18, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 30, "marks": [24, 18]}),
        ({"k": "base10", "a": 11, "b": 21, "op": "show", "cols": ["T", "O"]}, {"k": "compare", "a": 11, "b": 21}),
        ({"k": "base10", "a": 29, "b": 30, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 40, "marks": [29, 30]}),
        ({"k": "base10", "a": 25, "b": 52, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 5}),
    ],
    "exit": [
        ({"k": "base10", "a": 53, "b": 47, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 60, "marks": [53, 47]}),
        ({"k": "base10", "a": 36, "b": 40, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "marks": [36, 40]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 6 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 8, 'count2': 6}),
        dict(mode='point', prompt='Point to the hexagon.', at=3, correct_when='Points to the hexagon (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'hexagon', 'circle'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[59, 60, 61], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 60, 'show': '?'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 28', tool={'k': 'tenframe', 'count': 28, 'frames': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10']]}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Omar', 'Aisha'], answer='Omar', correct_when='Points to or taps Omar: Omar has 23. Aisha has 19. Omar has more.', tool={'k': 'compare', 'a': 23, 'b': 19}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: 17 < 21', tool={'k': 'compare', 'a': 17, 'b': 21}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: 32 = 32', tool={'k': 'compare', 'a': 32, 'b': 32}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Mona', 'Omar'], answer='Omar', correct_when='Points to or taps Omar: Omar. Mona has 40, Omar has 38. 38 is less than 40.', tool={'k': 'compare', 'a': 38, 'b': 40}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: 45 < 54', tool={'k': 'compare', 'a': 45, 'b': 54}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Noor has 42, Rami has 39. Noor has more.', tool={'k': 'compare', 'a': 42, 'b': 39}),
        dict(mode='build', prompt='Use base ten blocks to show 16 > 12.', correct_when='Builds it: 16: 1 ten and 6 ones. 12: 1 ten and 2 ones.', tool={'k': 'base10', 'a': 0, 'b': 0, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: 10 > 7', tool={'k': 'compare', 'a': 10, 'b': 7}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: 26 < 31', tool={'k': 'compare', 'a': 26, 'b': 31}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: 15 = 15', tool={'k': 'compare', 'a': 15, 'b': 15}),
        dict(mode='hold_up', card='number', prompt='Show each answer, one at a time.', steps=[{'prompt': 'Bag A: ___', 'choices': [14, 41, 40], 'answer': 41, 'card': 'number'}, {'prompt': 'Bag B: ___', 'choices': [37, 73, 30], 'answer': 37, 'card': 'number'}, {'prompt': '41 is ___ 37.', 'choices': ['less than', 'greater than', 'equal to'], 'answer': 'greater than', 'card': 'word'}], correct_when='Says 41, 37, then greater than: 41 > 37', tool={'k': 'compare', 'a': 41, 'b': 37}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Rami', 'Salma'], answer='Salma', correct_when='Points to or taps Salma: 18 is less than 24. Salma has fewer.', tool={'k': 'compare', 'a': 24, 'b': 18}),
        dict(mode='build', prompt='Use base ten blocks to show 11 < 21.', correct_when='Builds it: 11: 1 ten and 1 one. 21: 2 tens and 1 one.', tool={'k': 'base10', 'a': 11, 'b': 21, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Omar right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Khalid has 3 tens, Omar has 2 tens. 30 > 29, so Khalid has more.', tool={'k': 'compare', 'a': 29, 'b': 30}),
        dict(mode='say', prompt='Say greater than, less than or equal to for each one.', frame='2 tens 5 ones is ___ 5 tens 2 ones.', correct_when='Says it (or shows the sign cards): 25 < 52 · 40 = 40, so =', tool={'k': 'compare', 'a': 25, 'b': 52}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: 53 > 47', tool={'k': 'compare', 'a': 53, 'b': 47}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Ali', 'Sara'], answer='Sara', correct_when='Points to or taps Sara: Sara. 40 is greater than 36.', tool={'k': 'compare', 'a': 36, 'b': 40}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): both groups are counted; students compare the tens and circle the name
add_problem(L, "wedo", dict(prompt="Noor and Yousef have stickers. Each bag has 10 stickers. Who has more? Circle the name.",
                            svg=row_lab([(bag(3, 4), "Noor"), (bag(2, 8), "Yousef")], gap=70),
                            work=eq("Noor has 34. Yousef has 28.") + choices(["Noor", "Yousef"]), a="Noor has more. 34 is greater than 28.",
                            notes="Partly worked: both groups are counted (34 and 28). Students compare the tens and circle Noor."),
            dict(intro="In this problem we finish the last step.", point="Both groups are counted: Noor has 34, Yousef has 28. 3 tens is more than 2 tens, so Noor has more, even with fewer loose ones.",
                 steps=["Read the done line together: Noor has 34. Yousef has 28.", "Compare the tens: 3 bags and 2 bags.", "3 tens is more. Students circle Noor."],
                 say="“Noor has 34. Yousef has 28. Who has more bags of 10? Circle the name.”", student="“Noor has more. 34 is greater than 28.”",
                 ell="Frame: “___ has more.”", tier2="Cover the loose ones; compare the bags.",
                 watch="Circling Yousef (8 loose is more than 4). Response: “Tens first. Who has more bags of 10?”",
                 stuck="Reteach the prerequisite: a bag of 10 is worth more than loose ones. Build 34 and 28 with rods and cubes and line up the rods.",
                 tools=[BU(34), BU(28), CMP(34, 28)]),
            _c(34, 28, "Noor", "Yousef"),
            best=[CMP(34, 28), {"k": "numberline", "from": 20, "to": 40, "marks": [34, 28]}, BU(34)],
            tools=({"k": "base10", "a": 34, "b": 28, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 40, "marks": [34, 28]}),
            nopencil=dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Noor', 'Yousef'], answer='Noor',
                          correct_when='Points to or taps Noor: Noor has 34. Yousef has 28. Noor has more.', tool=CMP(34, 28)),
            at=0)
# the first 3 You Do problems are already 3 ★ "Write <, > or =." with pictures (10 and 7, 26 and 31, 15 and 15)
_T = "Reteach the prerequisite: a ten is worth more than ones. Build both with rods and cubes and line up the rods first."
_O = "Reteach the prerequisite: same tens, then compare the ones. Build both with rods and cubes and line up the cubes."
_E = "Reteach the prerequisite: equal means the same number. Count both groups in 10s, then in 1s."
_D = "Reteach the prerequisite: draw a ten as a line and a one as a dot. Build the number with rods and cubes first."
_W = "Reteach the prerequisite: write the number first. 2 tens 5 ones is 25: build it with rods and cubes."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: a full ten frame is 10. Count full frames in 10s, then count on."),
               (None, "Reteach the prerequisite: count in 10s to 50 with rods, one rod for each 10.")],
    "ido": [(None, _T), (None, _T), (None, _E)],
    "wedo": [(None, None), (None, _T), (None, _T), (None, _T), (None, _D)],
    "youdo": [(None, _T), (None, _T), (None, _E), (None, _T), (None, _T), (None, _D), (None, _T), (None, _W)],
    "exit": [("“Read it yourself. Tens first.”", _T), ("“Read it yourself. Count the tens.”", _T)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write <, > or =." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
