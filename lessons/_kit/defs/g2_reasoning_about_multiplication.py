"""G2 · Reasoning about multiplication.
Sources: WRM Y3 Spring Block 1 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: two arrays side by side,
each labeled with its multiplication, so students compare by structure (same factors swapped, or the same
factor with more lots), and bar models for sharing the same whole into more or fewer parts."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs.g2_the_4_times_table import array
from defs.g2_doubling_and_halving import _ctr, _w, _h

_F = 'font-family="Andika, sans-serif"'
RED, BLUE, YEL, GRN = "#e04a3a", "#2f86d6", "#f2c300", "#3a9a4a"


def label(s, text, size=26):
    """a picture with its calculation written underneath, centered."""
    W = max(_w(s), 14 * len(text) + 10)
    t = svg._svg(W, size + 12, f'<text x="{W/2}" y="{size+4}" {_F} font-size="{size}" font-weight="700" text-anchor="middle">{text}</text>')
    return svg.stack(_ctr(s, W), t, gap=8)


def _bottom(s, H):
    """pad an svg at the top so it sits on the bottom of height H (pictures line up on their labels)."""
    import re
    w, h = _w(s), _h(s)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    return svg._svg(w, H, f'<svg x="0" y="{H-h}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')


def compare(a, la, b, lb, gap=46):
    """two pictures side by side, each labeled underneath, bottoms lined up."""
    A, B = label(a, la), label(b, lb)
    H = max(_h(A), _h(B))
    return svg.side_by_side(_bottom(A, H), _bottom(B, H), gap=gap)


def bar(whole, n, w=300, h=46, show=True, color="#fdeebd"):
    """bar model: the whole on top, split into n equal parts. show=True writes the value in each part."""
    top = 30
    body = (f'<text x="{4+w/2}" y="20" {_F} font-size="20" font-weight="700" text-anchor="middle">{whole}</text>'
            f'<line x1="4" y1="26" x2="{4+w}" y2="26" stroke="#222" stroke-width="2"/>'
            f'<line x1="4" y1="20" x2="4" y2="30" stroke="#222" stroke-width="2"/>'
            f'<line x1="{4+w}" y1="20" x2="{4+w}" y2="30" stroke="#222" stroke-width="2"/>')
    pw = w / n
    for i in range(n):
        x = 4 + i * pw
        body += f'<rect x="{x}" y="{top}" width="{pw}" height="{h}" fill="{color}" stroke="#222" stroke-width="2"/>'
        if show:
            body += f'<text x="{x+pw/2}" y="{top+h/2+7}" {_F} font-size="20" text-anchor="middle">{whole // n}</text>'
    return svg._svg(w + 8, top + h + 4, body)


def bars(whole, n1, n2, show=True, w=200):
    """two bar models of the same whole, side by side, each labeled with its division."""
    a = label(bar(whole, n1, w, show=show), f'{whole} ÷ {n1}', 24)
    b = label(bar(whole, n2, w, show=show), f'{whole} ÷ {n2}', 24)
    return svg.side_by_side(a, b, gap=40)


def draw_box(w, h):
    """an empty dashed box to draw rows of counters in."""
    return svg._svg(w + 6, h + 6, f'<rect x="3" y="3" width="{w}" height="{h}" rx="10" fill="white" stroke="#222" stroke-width="2" stroke-dasharray="8 6"/>')


def pw(pic, work, k=1):
    """picture left, writing right, inside the work (sheet only: exit slides show text only)."""
    return (f'<div class="pw"><div class="vis" style="flex:{k} 1 0">{pic}</div>'
            f'<div class="pwork" style="flex:1.25 1 0">{work}</div></div>')


def roomy(pic):
    """mark a key picture so the sheet gives it the bigger minimum height."""
    return pic.replace('<svg ', '<svg data-write="1" ', 1)


def cmp(a, b):
    return f'<p class="frame">{a} {SBOX} {b}</p>'


L = dict(
    id="G2_Reasoning_about_multiplication", warm_h=30, check_h=48,
    tools=["counters", "cube", "dots", "multchart"],
    grade="Grade 2",
    title="Reasoning about multiplication",
    ican="I can compare multiplications and divisions with <, > or =.",
    ccss="2.OA.C.4, 3.OA.B.5",
    wrm="WRM Year 3 · Spring Block 1 · Step 3",
    warm_domains=["Number", "Add", "Time", "Mass"],
    warm=[
        dict(low=dict(q=f'<p class="big">5 tens and 7 ones = {SBOX}</p>', a="57", slide="5 tens and 7 ones = ___"),
             high=dict(q=f'<p class="big">900 + 4 = {SBOX}</p>', a="904", slide="900 + 4 = ___")),
        dict(low=dict(q=f'<p class="big">9 + 6 = {SBOX}</p>', a="15", slide="9 + 6 = ___"),
             high=dict(q=f'<p class="big">37 + 20 = {SBOX}</p>', a="57", slide="37 + 20 = ___")),
        dict(low=dict(q=f'Half past 6 is 6:{SBOX}', a="30", slide="Half past 6 is 6:___"),
             high=dict(q=f'Quarter past 7 is 7:{SBOX}', a="15", slide="Quarter past 7 is 7:___")),
        dict(low=dict(q=f'Write g or kg.<p>A bag of rice is 2 {SBOX}. A pencil is 5 {SBOX}.</p>', a="2 kg, 5 g", slide="Write g or kg: a bag of rice is 2 ___, a pencil is 5 ___"),
             high=dict(q=f'A cat is about…{choices(["4 g", "4 kg", "40 kg"])}', a="4 kg", slide="A cat is about 4 g, 4 kg or 40 kg?")),
    ],
    prereq=[
        dict(q=f'Circle what <b>5 × 4</b> means.{choices(["5 groups of 4", "5 + 4"])}', a="5 groups of 4", slide="What does 5 × 4 mean?  5 groups of 4, or 5 + 4?"),
        dict(q=f'Circle the multiplication for this array.<div class="vis">{array(2, 5, r=10, gap=27)}</div>{choices(["2 × 5", "2 × 4"])}',
             a="2 × 5", slide="2 rows of 5. Which shows this array: 2 × 5 or 2 × 4?"),
        dict(q=f'<p class="big">4 × 5 = {SBOX}</p>', a="20", slide="4 × 5 = ___"),
    ],
    intro=dict(
        vocab=[("groups of", "equal groups: 5 × 4 is 5 groups of 4"), ("factor", "a number we multiply"), ("commutative", "swap the order, same answer")],
        svg=compare(array(2, 4, r=11, gap=30), "2 × 4", array(4, 2, r=11, gap=30, color=BLUE), "4 × 2", gap=70),
        rule="Turn the array: 2 × 4 = 4 × 2. Swap the factors, the answer stays the same. Same factor? Compare the other number.",
        stem="___ groups of ___. The factors are the same the other way round, so they are equal.",
    ),
    ido=[
        dict(prompt="Write &lt;, &gt; or =.", svg=roomy(compare(array(4, 3), "4 × 3", array(3, 4, color=BLUE), "3 × 4")),
             work=cmp("4 × 3", "3 × 4"), a="4 × 3 = 3 × 4 (12 = 12)",
             notes="DO: Point to the rows. SAY: '4 groups of 3.' Then the other array: '3 groups of 4.' Turn the first array (or rotate your hand). SAY: 'It is the same array turned round. The factors are the same, just swapped. So they are equal.' Write =. ASK: 'Did we need to work it out?' (No.)"),
        dict(prompt="Write &lt;, &gt; or =.", svg=roomy(compare(array(2, 6, color=GRN), "2 × 6", array(2, 7, color=GRN), "7 × 2")),
             work=cmp("2 × 6", "7 × 2"), a="2 × 6 < 7 × 2 (12 < 14)",
             notes="THINK ALOUD: 'Is there a factor that is the same? Yes, 2. So I compare the other numbers: 6 groups of 2 and 7 groups of 2. 7 groups of 2 is more.' Write <. SAY: 'The picture of 2 × 6 is not smaller by luck: it has one fewer column of 2.'"),
        dict(prompt="Write &lt;, &gt; or =.", svg=roomy(bars(15, 3, 5)),
             work=cmp("15 ÷ 3", "15 ÷ 5"), a="15 ÷ 3 > 15 ÷ 5 (5 > 3)",
             notes="DO: Point to each bar. SAY: 'Both bars are 15. This one is shared into 3 parts. This one into 5 parts. More parts, so each part is smaller.' Write >. ASK: 'Is 15 ÷ 5 bigger because 5 is bigger?' (No: more parts means smaller parts.)"),
    ],
    wedo=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=roomy(compare(array(3, 5, color=RED), "3 × 5", array(5, 3, color=RED), "5 × 3", gap=90)),
             work=cmp("3 × 5", "5 × 3"), a="3 × 5 = 5 × 3 (15 = 15)",
             notes="ASK: 'Which side has more?' Some will say the taller one. Count both together: 15 and 15. Partners say: 'The factors are the same the other way round, so they are equal.'"),
        dict(prompt="Write &lt;, &gt; or =.", svg=roomy(compare(array(5, 6, r=10, gap=26), "5 × 6", array(4, 6, r=10, gap=26, color=BLUE), "4 × 6")),
             work=cmp("5 × 6", "4 × 6"), a="5 × 6 > 4 × 6 (30 > 24)",
             notes="ASK: 'Which factor is the same?' (6). 'So compare the other one: 5 groups of 6 or 4 groups of 6?' Cold call one student to say the sentence: '5 groups of 6 is more than 4 groups of 6.'"),
        dict(prompt="Write &lt;, &gt; or =.", svg=roomy(bars(18, 2, 3, show=False)),
             work=cmp("18 ÷ 2", "18 ÷ 3"), a="18 ÷ 2 > 18 ÷ 3 (9 > 6)",
             notes="ASK: 'Same whole? How many parts in each?' Partners: A says 'fewer parts', B says 'so each part is bigger'. Then check: 18 ÷ 2 = 9 and 18 ÷ 3 = 6. Write 9 and 6 in the bars."),
        dict(wide=True, prompt="Write a number to make it true. Draw it.",
             svg=roomy(compare(array(3, 8, r=10, gap=27), "3 groups of 8", draw_box(250, 92), "? groups of 8", gap=60)),
             work=f'<p class="frame">3 × 8 &gt; 8 × {BOX}</p>', a="0, 1 or 2 (any number less than 3)",
             notes="SAY: '3 × 8 is 3 groups of 8. 8 × ___ is ___ groups of 8. It must be fewer lots.' Students draw fewer rows of 8 in the box. Collect answers: 2, 1, 0. ASK: 'Can it be 3?' (No: then they are equal.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=roomy(compare(array(3, 6, color=YEL), "3 × 6", array(6, 3, color=YEL), "6 × 3")),
             work=cmp("3 × 6", "6 × 3"), a="="),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=compare(array(2, 5, color=RED), "5 × 2", array(2, 4, color=RED), "4 × 2"),
             work=cmp("5 × 2", "4 × 2"), a=">"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=cmp("6 × 5", "5 × 6") + cmp("3 × 4", "3 × 5") + cmp("9 × 2", "8 × 2"),
             a="= · < · >"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=cmp("4 × 3", "2 × 6") + cmp("8 × 3", "4 × 6") + cmp("5 × 3", "3 × 4"),
             a="= · = · >"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=cmp("24 ÷ 2", "24 ÷ 3") + cmp("30 ÷ 10", "30 ÷ 6") + cmp("16 ÷ 2", "16 ÷ 4"),
             a="> · < · >"),
        dict(stars=2, prompt="Share 12 slices into 4 bowls, or onto 3 plates. Circle which has more: a bowl or a plate.",
             svg=bars(12, 4, 3, show=False),
             work=f'<p class="frame">12 ÷ 4 = {BOX}</p><p class="frame">12 ÷ 3 = {BOX}</p>' + choices(["bowl", "plate"]),
             a="3 · 4 · a plate (4 > 3)"),
        dict(stars=3, prompt="Laith says 8 × 4 is more than 4 × 8. Is Laith correct? Circle Yes or No.",
             svg=svg.speech("Laith", "8 × 4 is more. It starts with 8.", 290),
             work=yes_no() + cmp("8 × 4", "4 × 8"), a="No. The factors are swapped, so they are equal: 32 = 32"),
        dict(stars=3, prompt="Write a number to make it true.",
             work=f'<p class="frame">7 × 3 &gt; {BOX} × 3</p><p class="frame">6 × 4 = 4 × {BOX}</p><p class="frame">2 × 9 &lt; {BOX} × 2</p>',
             a="any number 0 to 6 · 6 · 10 or more"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =. Explain how you know.",
             work=pw(svg.stack(label(array(4, 5), "4 × 5"), label(array(5, 4, color=BLUE), "5 × 4"), gap=14),
                     cmp("4 × 5", "5 × 4") + '<p class="frame">I know because</p>' + lines(2)),
             a="=. The factors are the same, swapped (20 = 20)"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.",
             work=pw(svg.stack(label(bar(20, 4, 200, show=False), "20 ÷ 4", 24), label(bar(20, 5, 200, show=False), "20 ÷ 5", 24), gap=18),
                     cmp("20 ÷ 4", "20 ÷ 5"), k=1.7), a="> (5 > 4). Same whole, fewer parts, so each part is bigger"),
    ],
)

# ---------- Guide D (Y3 Spr B1 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 3 · Reasoning about multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1v2XmVX4zc4eVN4Ef5bhJ-A7eGKnB-h2V/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Students compare multiplications and divisions by reasoning about their structure, often without working the answers out: “___ groups of ___ … the factors are the same but the other way round, so they are equal.”</p>
<div class="dnm"><b>Do not miss:</b> reason, do not always calculate. Use commutativity (4 × 5 = 5 × 4) and the same factor (compare the other number). Same whole shared into more parts gives smaller parts.</div>
<h4>Key model</h4><p>Arrays turned round to show a × b = b × a; bar models for division shares.</p>
<h4>Avoid</h4><p>Formal column multiplication (a later step). Accepting “it looks bigger”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, time, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read × as “groups of”: 5 × 4 is 5 groups of 4.</li><li>Match an array to a multiplication: 2 rows of 5 is 2 × 5.</li><li>Recall a fact: 4 × 5 = 20.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say what 5 × 4 means as “5 groups of 4”, reasoning will not work. Run the instructional assistant pre-teach first: arrange 15 cubes into 5 groups of 3, then 3 groups of 5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>groups of</b> = groups of</li><li><b>factor</b> = a number we multiply</li><li><b>commutative</b> = swap the order, same answer</li></ul>
<h4>Teacher words</h4><ul><li>“What does each calculation mean? Read it as ‘groups of’.”</li><li>“Are the factors the same, just swapped? Then it is equal.”</li><li>“Same number here, so compare the other one.”</li><li>“Can you decide without working it all out?”</li></ul>
<h4>Routine</h4><p>Read it, say “groups of”, look for the same factor, decide the sign, justify. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Say what each calculation means (“5 groups of 4”).</li><li>Read the arrays; turn one: a × b = b × a.</li><li>Same factor? Compare only the other number.</li><li>Division: same whole, more parts gives a smaller share.</li></ol>
<h4>Watch for</h4><ul><li><b>“This side has more” (taller or longer picture):</b> “Count both. Same total.” Turn the array.</li><li><b>Thinks 15 ÷ 3 &lt; 15 ÷ 5:</b> bar model: “Same 15, fewer parts, so each part is bigger.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says what each side means (“___ groups of ___”), partner B chooses the sign and says why; swap.</p>
<h4>Watch for</h4><ul><li><b>Always calculates both sides:</b> “Same factor here. Do you need to work it out?”</li><li><b>Swaps a division</b> (20 ÷ 4 = 4 ÷ 20): commutative is for × only.</li></ul>
<h4>If stuck</h4><p>Forced choice: “&lt;, &gt; or =?” first, then “How do you know without calculating?” Or give both totals (20 and 20) and ask students to name the structure.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and cubes on the tables to build arrays.</p>
<h4>Skip if overloaded</h4><p>Protect: commutativity (a × b = b × a) and same-factor comparison. Leave the division problems and the ★★★ missing numbers until multiplication comparison is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 × 5 = 5 × 4. Shows: uses commutativity to reason.</li><li>20 ÷ 4 &gt; 20 ÷ 5. Shows: reasons about division shares (same whole, fewer parts, bigger share).</li></ul>
<h4>Show call</h4><p>Display 8 × 3 ◯ 3 × 8. “Which sign? Can you decide without calculating? Why?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ groups of ___.” “The factors are the same the other way round, so they are equal.” “7 groups of 2 is more than 6 groups of 2.” “Same whole, more parts, so each part is smaller.”</p><h4>Support</h4><p>Counters or cubes to build and turn arrays.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, a clock and a 1 kg bag on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Read × as “groups of”.", say="“What does 5 × 4 mean?”",
        ell="Chorus: “5 groups of 4.” Point to 5 groups of 4 cubes.",
        tier2="Show 5 cups with 4 cubes in each next to the two choices.",
        watch="Choosing 5 + 4. Response: “Times means groups of. 5 groups of 4.”",
        stuck="Gate: if “groups of” is not secure, run the instructional assistant pre-teach: 15 cubes as 5 groups of 3, then 3 groups of 5."),
    _gd(point="Match an array to a multiplication.", say="“How many rows? How many in each row?”",
        ell="Pre-teach “row” with an arm sweep across. Frame: “2 rows of ___.”",
        tier2="Build the array with counters first.",
        watch="Choosing 2 × 4 by miscounting a row. Response: “Touch each counter in one row.”"),
    _gd(point="Recall a fact from the 4s or 5s.", say="“4 × 5? How do you know?”",
        ell="Read it as “4 groups of 5”. Frame: “4 groups of 5 is ___.”",
        tier2="Skip count in 5s on fingers.",
        watch="Writing 9 (4 + 5). Response: “4 groups of 5. Count in 5s 4 times.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Turn an array round: the total stays the same, so a × b = b × a.",
                       ell="Pre-teach 3 words only: groups of, factor, commutative. Say each word, students repeat, point to the arrays.",
                       student="“___ groups of ___. The factors are the same the other way round, so they are equal.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the array in counters, then turn it so students SEE it is the same before writing a sign.")
for p, g in zip(L["ido"], [
    _gd(point="Commutativity: 4 × 3 = 3 × 4.", say="“Read it as groups of. Are the factors the same, just swapped?”",
        student="“4 groups of 3 and 3 groups of 4. The factors are the same the other way round, so they are equal.”",
        ell="Point to the rows, say “4 groups of 3”, then compare. Pre-teach the signs: “less than”, “greater than”, “equal to”.",
        tier2="Build 4 rows of 3 counters on paper and turn the paper round.",
        watch="“This side has more” (judging by shape). Response: “Turn the array. Count both.”"),
    _gd(point="Same factor: compare the other number.", say="“Same number here, so compare the other one.”",
        student="“7 groups of 2 is more than 6 groups of 2.”",
        ell="Circle the 2 on both sides and say “same”. Frame: “7 groups of 2 is ___ than 6 groups of 2.”",
        tier2="Build 6 pairs and 7 pairs of cubes side by side.",
        watch="Calculating both sides every time. Response: “Same factor. Do you need to work it out?”"),
    _gd(point="Division: same whole, more parts gives a smaller share.", say="“Both are 15. Which is shared into more parts?”",
        student="“Same whole, more parts, so each part is smaller.”",
        ell="Gesture: share a strip of paper into 3, then into 5. Pre-teach “share” and “part”.",
        tier2="Share 15 cubes into 3 groups, then into 5 groups, and compare one group from each.",
        watch="Thinks 15 ÷ 3 &lt; 15 ÷ 5 (“5 is bigger”). Response: “Same 15, fewer parts, so each part is bigger.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Commutativity with an array turned round.", say="“Which side has more? Count both.”", student="“The factors are the same the other way round, so they are equal.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Build 3 × 5 with counters and turn it.",
        watch="Choosing the taller array as bigger. Response: “Count both. Same counters, just turned.”"),
    _gd(point="Same factor (6): 5 groups of 6 &gt; 4 groups of 6.", say="“Which factor is the same? Compare the other one.”",
        student="“5 groups of 6 is more than 4 groups of 6.”",
        ell="Circle the 6 on both sides and say “same”. Frame: “5 groups of 6 is more than ___.”",
        tier2="Cover one row of the 5 × 6 array: “Now they match. So the uncovered one has one more row.”",
        watch="Writing the sign the wrong way. Response: “The open side faces the bigger amount.”",
        stuck="Forced choice: “&lt;, &gt; or =?” then “How do you know without calculating?”"),
    _gd(point="Same whole, fewer parts gives bigger parts: 18 ÷ 2 &gt; 18 ÷ 3.", say="“Same whole? How many parts?”",
        student="“Same whole, fewer parts, so each part is bigger.”",
        ell="Point to the two bars and say “2 parts”, “3 parts”. Frame: “Fewer parts, so each part is ___.”",
        tier2="Share 18 cubes into 2 groups, then into 3 groups.",
        watch="Choosing &lt; because 3 is bigger than 2. Response: “Look at one part of each bar. Which is longer?”"),
    _gd(point="Reason to fill a missing number: fewer groups of 8.", say="“3 groups of 8. How many groups of 8 is less?”",
        student="“2 groups of 8 is less than 3 groups of 8.”",
        ell="Read “8 × ___” as “___ groups of 8”. Pre-teach “make it true”.",
        tier2="Forced choice: “2 or 4?” Draw rows of 8 to check.",
        watch="Writing 4 or more. Response: “Is 4 groups of 8 more or less than 3 groups of 8?”",
        reveals="Whether students use structure, not just facts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Commutativity: arrays turned round.",
        steps="1. Read both sides as “groups of”. 2. Are the factors the same, swapped? 3. Then write =.",
        tell="“Look at the numbers, not the shape. Same factors swapped means equal.”",
        ell="Frame: “3 groups of 6 and 6 groups of 3 are ___.”",
        tier2="Build both arrays with counters.",
        watch="Choosing the longer picture. Response: “Count both. Are they the same?”"),
    _gd(point="Same factor 2: 5 groups of 2 and 4 groups of 2.",
        steps="1. Find the same factor: 2. 2. Compare the other numbers: 5 and 4. 3. More lots is bigger.",
        tell="“Find the number that is the same on both sides. Then compare the other one.”",
        ell="Frame: “5 groups of 2 is ___ than 4 groups of 2.”",
        tier2="Build 5 pairs and 4 pairs with cubes.",
        watch="Writing &lt; (the sign the wrong way). Response: “The open mouth eats the bigger one.”"),
    _gd(point="Use structure first: swapped factors or the same factor.", say="“Can you decide without working it out?”",
        steps="1. Are the factors swapped? Write =. 2. Is one factor the same? Compare the other. 3. Write the sign.",
        tell="“Look before you work it out. Check for swapped or same numbers.”",
        ell="Pre-teach “swapped” by swapping two cards. Students say “swapped” or “same” for each one.",
        tier2="Highlight the matching factor on each line with a color.",
        watch="Working out every fact in full. Response: “Which number is the same? Do you need to calculate?”"),
    _gd(point="★★ No shared factor: work out both or use a known fact (4 × 3 = 12 = 2 × 6).",
        steps="1. Check for swapped or same factors. 2. If none, work out each side. 3. Compare the totals.",
        tell="“Different numbers can still make the same total. Work them out to check.”",
        ell="Frame: “4 × 3 is ___ and 2 × 6 is ___, so ___.”",
        tier2="Give a times table square or counters to find each total.",
        watch="Assuming not equal because the numbers are different. Response: “Work them out. What is each total?”",
        reveals="Whether students know when to calculate."),
    _gd(point="★★ Division: same whole, more parts gives smaller parts.",
        steps="1. Is the whole the same? 2. Which is shared into more parts? 3. More parts means smaller parts.",
        tell="“Look out: a bigger number after ÷ makes a smaller answer.”",
        ell="Read “÷” as “shared into”. Frame: “24 shared into 2 is ___ than 24 shared into 3.”",
        tier2="Draw a quick bar for each.",
        watch="Thinks 30 ÷ 10 &gt; 30 ÷ 6 because 10 is bigger. Response: “Same 30. 10 parts or 6 parts: which parts are bigger?”"),
    _gd(point="★★ Sharing story: same 12, 4 bowls or 3 plates.", student="“Same whole, fewer parts, so each plate has more.”",
        steps="1. Share 12 into 4: 12 ÷ 4. 2. Share 12 into 3: 12 ÷ 3. 3. Compare. 4. Circle the bigger share.",
        tell="“The same 12 slices are shared both times. Fewer places means more each.”",
        ell="Pre-teach “bowl”, “plate” and “share”. Frame: “A ___ has more because ___.”",
        tier2="Deal 12 counters into 4 bowls, then 3 plates.",
        watch="Choosing bowl because 4 is more. Response: “Count what is in one bowl and one plate.”"),
    _gd(point="★★★ Laith judges by the first number.", student="“Laith is wrong. The factors are the same the other way round, so they are equal.”",
        steps="1. Read both as “groups of”. 2. Are the factors swapped? 3. Work out both to check. 4. Is Laith correct?",
        tell="“The first number does not decide. Check both totals.”",
        ell="Pre-teach “correct” = right. Frame: “Laith is not correct because ___.”",
        tier2="Build 8 × 4 with counters and turn it to 4 × 8.",
        watch="Agreeing with Laith. Response: “Turn the array. Did any counters change?”",
        reveals="Whether the student uses commutativity to reason."),
    _gd(point="★★★ Reason to find all the missing numbers.", say="“Is there more than one answer?”",
        steps="1. Find the same factor on both sides. 2. Compare the other numbers. 3. Choose a number that makes it true.",
        tell="“Some boxes have more than one answer. Check the sign.”",
        ell="Read each sign aloud: “greater than”, “equal to”, “less than”.",
        tier2="Forced choice for each box: “Is it 4 or 8?” Build with counters to check.",
        watch="Writing 7 for 7 × 3 &gt; ___ × 3. Response: “7 groups of 3 is equal, not greater. Try smaller.”",
        reveals="Reasoning with the same factor. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="4 × 5 ◯ 5 × 4 and explain.",
        ell="Students use the stem: “The factors are the same the other way round, so ___.”",
        tier2="Allow counters to build both arrays.",
        watch="Writing &gt; because 5 × 4 looks longer. Response: “Count both arrays.”",
        reveals="Uses commutativity to reason: the factors are swapped, so they are equal."),
    _gd(point="20 ÷ 4 ◯ 20 ÷ 5.",
        ell="Point to the two bars. Frame: “Fewer parts, so each part is ___.”",
        tier2="Allow 20 cubes to share.",
        watch="Writing &lt; because 5 is bigger. Response: “Compare one part from each bar.”",
        reveals="Reasons about division shares: same whole, fewer parts, bigger share. Students who write &lt; think a bigger divisor gives a bigger answer."),
]): p["guide"] = g

# ---------- Upgrade (year build yb07, 24 Nov rules): 4 spaced warm-up boxes, student lines, intro on every note ----------
from lessons import coins_svg as _coins
from defs._yb07 import (w4 as _w4, big as _big, vis as _vis, add_intros as _add_intros, warm_guide as _warm_guide,
                        upgrade_notes as _upgrade_notes)
L["warm4"], L["warm"] = _w4([
    dict(q=_big("9 + 6 = {B}"), a="15", slide="9 + 6 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the money.{_vis(_coins([50, 10, 5], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="65 dirhams",
         slide="50 dh, 10 dh and 5 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=_big("70 + {B} = 100"), a="30", slide="70 + ___ = 100", strand="Bonds to 100", when="last month"),
    dict(q=_big("73 − 28 = {B}"), a="45", slide="73 − 28 = ___", strand="Subtract", when="last term", calc=True),
])
L["warm_domains"] = ["Add facts", "Money", "Bonds to 100", "Subtract"]
L["guide"]["Warm-up"] = """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, money, bonds to 100, subtract.</p>"""
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _warm_guide("Read every box aloud. Help: make 10 (9 + 1 + 5); count the coins from the biggest; count on in 10s from 70; subtract 30, then add 2.")
L["student_intro"] = "In this lesson we will compare multiplications and divisions with <, > or =."
for _sec, _i in (("wedo", 2), ("youdo", 4), ("youdo", 6), ("exit", 1)):
    L[_sec][_i]["wide"] = True          # compare sentences with two facts need the full width
_add_intros(L, {
    "prereq": ["In this problem we find what 5 × 4 means.", "In this problem we match an array to a multiplication.", "In this problem we find 4 × 5."],
    "ido": ["In this problem we compare 4 × 3 and 3 × 4.", "In this problem we compare 2 × 6 and 7 × 2.", "In this problem we compare 15 ÷ 3 and 15 ÷ 5."],
    "wedo": ["In this problem we compare 3 × 5 and 5 × 3.", "In this problem we compare 5 × 6 and 4 × 6.", "In this problem we compare 18 ÷ 2 and 18 ÷ 3.",
             "In this problem we find a number that makes it true."],
    "youdo": ["In this problem we compare 2 arrays.", "In this problem we compare 2 arrays with the same factor.", "In this problem we compare 3 pairs of facts.",
              "In this problem we compare 3 more pairs of facts.", "In this problem we compare divisions.", "In this problem we share 12 slices 2 ways.",
              "In this problem we check if Laith is correct.", "In this problem we find numbers that make it true."],
    "exit": ["In this problem we compare 4 × 5 and 5 × 4.", "In this problem we compare 2 divisions."],
}, learn="In this part we learn 3 words: groups of, factor and commutative.")
# exit: picture stacked big on top, the compare sentence under it (Tim, 24 Nov: never a small picture beside text)
L["exit"][0]["svg"] = compare(array(4, 5), "4 × 5", array(5, 4, color=BLUE), "5 × 4", gap=70)
L["exit"][0]["work"] = cmp("4 × 5", "5 × 4") + '<p class="frame">I know because</p>' + lines(1)
L["exit"][1]["svg"] = compare(bar(20, 4, 220, show=False), "20 ÷ 4", bar(20, 5, 220, show=False), "20 ÷ 5", gap=60)
L["exit"][1]["work"] = cmp("20 ÷ 4", "20 ÷ 5")
_upgrade_notes(L)


# ---------- 26 Nov: problem tools (pre-loaded), Visual / concrete support card on every problem; warm-up wording ----------
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}
CMP2 = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}
MCH = lambda col: {"k": "multchart", "col": col, "upTo": 10}
def _add(p, tools, concrete, visual, say, stools):
    p["guide"] = _gd(tools=tools) + str(p.get("guide", "")) + _gd(support=dict(concrete=concrete, visual=visual, say=say, tools=stools))
TURN = lambda r, c: [f"Build {r} rows of {c} counters on a tray.", "Turn the tray a quarter turn.", f"Now it is {c} rows of {r}: the same counters."]
for p, a in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    ([{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}], ["Make 5 cups with 4 counters each.", "5 cups is 5 groups, 4 in each."], ["Draw 5 circles with 4 dots each."], "“5 × 4 is 5 groups of 4, not 5 + 4.”", [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}]),
    ([AR(2, 5)], ["Build 2 rows of 5 counters.", "Count the rows: 2. Count one row: 5."], ["Draw a loop round each row.", "2 loops of 5: 2 × 5."], "“2 rows of 5 is 2 × 5.”", [AR(2, 5)]),
    ([AR(4, 5), MCH(5)], ["Make 4 rows of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw a 4 by 5 array.", "Count in 5s down the rows."], "“4 fives is 20.”", [AR(4, 5)]),
    ([AR(4, 3), AR(3, 4)], TURN(4, 3), ["Draw the 4 by 3 array.", "Draw it again turned: 3 by 4.", "Count both: 12 and 12."], "“Same factors swapped: equal.”", [AR(4, 3), AR(3, 4)]),
    ([AR(2, 6), AR(2, 7)], ["Build 6 columns of 2 and 7 columns of 2.", "Put them side by side.", "The 7 columns have 1 more column: more."], ["Draw both arrays.", "Cross off column by column: one column is left on 7 × 2."], "“Same factor 2. 6 groups or 7 groups: 7 is more.”", [AR(2, 6), AR(2, 7)]),
    ([SH(15, 3), SH(15, 5)], ["Share 15 counters onto 3 plates: 5 each.", "Share 15 counters onto 5 plates: 3 each.", "Compare one plate from each."], ["Draw 2 bars of 15.", "Split one into 3 parts and one into 5 parts.", "The 3 parts are bigger."], "“Same whole. Fewer parts, bigger parts.”", [SH(15, 3), SH(15, 5)]),
    ([AR(3, 5), AR(5, 3)], TURN(3, 5), ["Draw the 3 by 5 array.", "Draw the 5 by 3 array.", "Count both: 15 and 15."], "“Turned round, same counters: equal.”", [AR(3, 5), AR(5, 3)]),
    ([AR(5, 6), AR(4, 6)], ["Build 5 rows of 6 and 4 rows of 6.", "Line them up: one has an extra row of 6."], ["Draw both arrays.", "Cover the matching rows: 1 row of 6 is left."], "“Same factor 6. 5 groups is more than 4 groups.”", [AR(5, 6), AR(4, 6)]),
    ([SH(18, 2), SH(18, 3)], ["Share 18 counters onto 2 plates: 9 each.", "Share 18 onto 3 plates: 6 each.", "Compare one plate from each."], ["Draw 2 bars of 18.", "Split into 2 parts and 3 parts.", "Write 9 and 6 in the parts."], "“Fewer parts, so each part is bigger.”", [SH(18, 2), SH(18, 3)]),
    ([AR(3, 8), MCH(8)], ["Build 3 rows of 8.", "Build fewer rows of 8: 2, 1 or 0.", "Compare: 3 rows is more."], ["Draw 3 rows of 8.", "Draw 2 rows of 8 in the box."], "“8 × ___ must be fewer groups of 8 than 3.”", [AR(3, 8), AR(2, 8)]),
    ([AR(3, 6), AR(6, 3)], TURN(3, 6), ["Draw the 3 by 6 array.", "Draw it turned: 6 by 3.", "Count both: 18."], "“Same factors swapped: equal.”", [AR(3, 6), AR(6, 3)]),
    ([AR(2, 5), AR(2, 4)], ["Build 5 columns of 2 and 4 columns of 2.", "Line them up: 5 columns has 1 more."], ["Draw both arrays.", "Cover the matching columns: 1 column of 2 is left."], "“Same factor 2. 5 groups is more than 4 groups.”", [AR(2, 5), AR(2, 4)]),
    ([AR(6, 5), AR(3, 4), AR(9, 2)], ["Build 6 rows of 5 and turn it: 5 rows of 6.", "Build 3 rows of 4 and 3 rows of 5: compare.", "Build 9 rows of 2 and 8 rows of 2: compare."], ["Draw each pair as arrays.", "Same factor? Compare the other number."], "“Swapped: equal. Same factor: compare the other one.”", [AR(3, 4), AR(3, 5), CMP2(18, 16)]),
    ([AR(4, 3), AR(2, 6), CMP2(24, 24)], ["Build 4 × 3 with 12 counters.", "Move them into 2 rows of 6: still 12.", "Do the same for 8 × 3 and 4 × 6: 24 and 24."], ["Draw each array.", "Write the total under each: 12 = 12, 24 = 24, 15 > 12."], "“Different factors can still be equal. Check the totals.”", [AR(4, 3), AR(2, 6), AR(5, 3)]),
    ([SH(24, 2), SH(24, 3), SH(16, 4)], ["Share 24 counters onto 2 plates and onto 3 plates.", "Share 30 onto 10 and onto 6 plates.", "Compare one plate from each."], ["Draw 2 bars for each pair.", "Fewer parts: bigger parts."], "“Same whole: dividing by a smaller number gives a bigger share.”", [SH(24, 2), SH(24, 3), SH(30, 10)]),
    ([SH(12, 4), SH(12, 3)], ["Share 12 counters into 4 bowls: 3 each.", "Share 12 counters onto 3 plates: 4 each.", "A plate has more."], ["Draw 2 bars of 12.", "Split into 4 parts and 3 parts.", "3 parts are bigger: 4 each."], "“Fewer plates, so each plate gets more.”", [SH(12, 4), SH(12, 3)]),
    ([AR(8, 4), AR(4, 8)], TURN(8, 4), ["Draw 8 rows of 4 and 4 rows of 8.", "Count both: 32."], "“Starting with 8 does not make it more. Swapped: equal.”", [AR(8, 4), AR(4, 8)]),
    ([AR(7, 3), AR(6, 4), MCH(2)], ["Build 7 rows of 3. Build fewer rows of 3.", "Build 6 rows of 4, turn it: 4 rows of 6.", "Build 9 columns of 2, then more than 9 columns."], ["Draw arrays for each.", "Same factor: compare the other number."], "“Fewer groups is less. Swapped is equal. More groups is more.”", [AR(7, 3), AR(6, 4), AR(2, 9)]),
    ([AR(4, 5), AR(5, 4)], TURN(4, 5), ["Draw both arrays.", "Count both: 20."], "“Same factors swapped: equal.”", [AR(4, 5), AR(5, 4)]),
    ([SH(20, 4), SH(20, 5)], ["Share 20 counters onto 4 plates: 5 each.", "Share 20 onto 5 plates: 4 each."], ["Draw 2 bars of 20.", "Split into 4 parts and 5 parts.", "4 parts are bigger."], "“Fewer parts, bigger parts.”", [SH(20, 4), SH(20, 5)]),
]):
    _add(p, *a)

L["warm4_guides"] = [
    _gd(intro="In this box we find 9 + 6.", steps=["Make 10: 9 + 1 = 10.", "5 more: 15.", "Write 15."],
        point="Split 6 into 1 and 5 so 9 makes 10 first: 10 and 5 is 15.", ell="Frame: “9 + 6 = ___.”",
        tier2="Use 2 ten frames.", watch="Writing 14. Response: “Make 10 first, then count on.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 and 6 counters on 2 ten frames.", "Move 1 to fill the first frame: 10 and 5."], visual=["Number line 0 to 20.", "Jump 1 from 9 to 10, then 5 to 15."],
                     say="“9 and 1 make 10. 10 and 5 is 15.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coin: 50.", "Count on 10: 60.", "Count on 5: 65 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 3 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out play coins: 50, 10, 5 dh.", "Count on: 50, 60, 65."], visual=["Number line 0 to 70.", "Jump 50, 10, 5."],
                     say="“65 dirhams.”", tools=[{"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}])),
    _gd(intro="In this box we find the number bond to 100.", steps=["Start at 70.", "Count on in 10s: 80, 90, 100.", "3 tens: write 30."],
        point="7 + 3 = 10, so 7 tens and 3 tens make 10 tens: 70 + 30 = 100.", ell="Frame: “70 and ___ make 100.”",
        tier2="Count on in 10s on a hundred square.", watch="Writing 3. Response: “3 tens is 30.”",
        tools=[{"k": "hundred", "shade": [70, 80, 90, 100]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}],
        support=dict(concrete=["Lay out 7 rods.", "Add rods to make 10 rods: 3 more.", "3 rods is 30."], visual=["Number line 0 to 100 in tens.", "Jump from 70 to 100: 3 jumps of 10."],
                     say="“70 and 30 make 100.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}])),
    _gd(intro="In this box we find 73 − 28.", steps=["Subtract 30: 73 − 30 = 43.", "Add 2 back: 45.", "Write 45."],
        point="28 is 2 less than 30: take 30 away, then give 2 back.", ell="Frame: “73 − 28 = ___.”",
        tier2="Build 73 with base 10; exchange a ten for 10 ones.", watch="Writing 55 (8 − 3). Response: “3 take away 8? Exchange a ten.”",
        tools=[{"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[73, 43, "−30"], [43, 45, "+2"]]}, {"k": "column", "op": "-", "a": 73, "b": 28}],
        support=dict(concrete=["Build 73: 7 rods, 3 cubes.", "Take away 2 rods. Exchange 1 rod for 10 cubes.", "Take away 8 cubes: 4 rods and 5 cubes."], visual=["Open number line.", "Jump back 30 to 43, then forward 2 to 45."],
                     say="“73 take away 28 is 45.”", tools=[{"k": "bundles", "tens": 7, "ones": 3}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The array (turn it: same total) first, then the bar model, then equal groups.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 65, "step": 5, "labels": [50, 60, 65], "jumps": [[50, 60, "+10"], [60, 65, "+5"]]}],
        [{"k": "hundred", "shade": [70, 80, 90, 100]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}, {"k": "bundles", "tens": 7, "ones": 0}],
        [{"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[73, 43, "−30"], [43, 45, "+2"]]}, {"k": "column", "op": "-", "a": 73, "b": 28}, {"k": "bundles", "tens": 7, "ones": 3}],
    ],
    "prereq": [
        [{"k": "array", "rows": 5, "cols": 4}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 5, "each": 4, "answer": 20}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "multchart", "col": 5, "upTo": 10}],
    ],
    "ido": [
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}],
        [{"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}],
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 6, "total": "?", "answer": 30}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}}],
        [{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 8, "total": "?", "answer": 24}, {"k": "multchart", "col": 8, "upTo": 10}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "compare", "a": 18, "b": 16, "towers": False}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}, {"k": "compare", "a": 24, "b": 24, "towers": False}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 2, "each": "?", "answer": 12}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "share", "total": 24, "groups": 2, "each": "?", "answer": 12}}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "barbuilder", "story": "Share 12 slices into 4 bowls, or onto 3 plates. Circle which has more: a bowl or a plate.", "target": {"mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}}],
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "answer": 32}],
        [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "multchart", "col": 2, "upTo": 10}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}),
        ({"k": "coins", "coins": [50, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 65, "step": 5, "labels": [50, 60, 65], "jumps": [[50, 60, "+10"], [60, 65, "+5"]]}),
        ([{"k": "base10", "a": 70, "b": 30, "op": "+"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}),
        ([{"k": "base10", "a": 73, "b": 28, "op": "-"}, {"k": "bundles", "tens": 7, "ones": 3}], {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[73, 43, "−30"], [43, 45, "+2"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 5, "cols": 4}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
    ],
    "ido": [
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}),
        ({"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}),
        ({"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}),
    ],
    "wedo": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 6, "total": "?", "answer": 30}),
        ({"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}),
        ({"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 8, "total": "?", "answer": 24}),
    ],
    "youdo": [
        ({"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}),
        ({"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}),
        ({"k": "barmodel", "mode": "share", "total": 24, "groups": 2, "each": "?", "answer": 12}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 2, "each": "?", "answer": 12}),
        ({"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}),
        ({"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "answer": 32}),
        ({"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
        ({"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['55 dirhams', '65 dirhams', '75 dirhams'], answer='65 dirhams', correct_when='Points to or taps 65 dirhams: 65 dirhams', tool={'k': 'coins', 'coins': [50, 10, 5], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'hundred', 'shade': [70, 80, 90, 100]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 73 − 28 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 80, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[73, 43, '−30'], [43, 45, '+2']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the card:  or 5 + 4?', choices=['', '5 + 4'], answer='', correct_when='Shows : 5 groups of 4', tool={'k': 'array', 'rows': 5, 'cols': 4}),
        dict(mode='hold_up', card='word', prompt='Show the card: 2 × 5 or 2 × 4?', choices=['2 × 5', '2 × 4'], answer='2 × 5', correct_when='Shows 2 × 5: 2 × 5', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 4 × 3 = 3 × 4 (12 = 12)', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 2 × 6 < 7 × 2 (12 < 14)', tool={'k': 'array', 'rows': 2, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 15 ÷ 3 > 15 ÷ 5 (5 > 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 3, 'each': '?', 'answer': 5}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 3 × 5 = 5 × 3 (15 = 15)', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 5 × 6 > 4 × 6 (30 > 24)', tool={'k': 'array', 'rows': 5, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 18 ÷ 2 > 18 ÷ 3 (9 > 6)', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 2, 'each': '?', 'answer': 9}),
        dict(mode='build', prompt='Use counters in an array to show write a number to make it true.', correct_when='Builds it: 0, 1 or 2 (any number less than 3)', tool={'k': 'array', 'rows': 3, 'cols': 8, 'showTotal': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): =', tool={'k': 'array', 'rows': 3, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the card: <, > or =?', choices=['<', '>', '='], answer='=', correct_when='Shows =: = ·', tool={'k': 'array', 'rows': 6, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the card: <, > or =?', choices=['<', '>', '='], answer='=', correct_when='Shows =: = · = · >', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the card: <, > or =?', choices=['<', '>', '='], answer='>', correct_when='Shows >: > ·', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 2, 'each': '?', 'answer': 12}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 · 4 · a plate (4 > 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': '?', 'answer': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Laith correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The factors are swapped, so they are equal: 32 = 32', tool={'k': 'array', 'rows': 8, 'cols': 4, 'showTotal': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='any number 0 to ___.', correct_when='Says it (or points while the adult says it): any number 0 to 6 · 6 · 10 or more', tool={'k': 'array', 'rows': 7, 'cols': 3, 'showTotal': True}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): =. The factors are the same, swapped (20 = 20)', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (5 > 4). Same whole, fewer parts, so each part is bigger', tool={'k': 'barmodel', 'mode': 'share', 'total': 20, 'groups': 4, 'each': '?', 'answer': 5}),
    ],
})
