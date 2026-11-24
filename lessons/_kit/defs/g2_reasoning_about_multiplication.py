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
        dict(q=f'What does <b>5 × 4</b> mean?{choices(["5 groups of 4", "5 + 4"])}', a="5 groups of 4", slide="What does 5 × 4 mean?  5 groups of 4, or 5 + 4?"),
        dict(q=f'Which shows this array?<div class="vis">{array(2, 5, r=10, gap=27)}</div>{choices(["2 × 5", "2 × 4"])}',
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
        dict(stars=2, prompt="Share 12 slices into 4 bowls, or onto 3 plates. Which has more: a bowl or a plate?",
             svg=bars(12, 4, 3, show=False),
             work=f'<p class="frame">12 ÷ 4 = {BOX}</p><p class="frame">12 ÷ 3 = {BOX}</p>' + choices(["bowl", "plate"]),
             a="3 · 4 · a plate (4 > 3)"),
        dict(stars=3, prompt="Tiny says 8 × 4 is more than 4 × 8. Is Tiny correct?",
             svg=svg.speech("Tiny", "8 × 4 is more. It starts with 8.", 290),
             work=yes_no() + cmp("8 × 4", "4 × 8"), a="No. The factors are swapped, so they are equal: 32 = 32"),
        dict(stars=3, prompt="Write a number to make it true.",
             work=f'<p class="frame">7 × 3 &gt; {BOX} × 3</p><p class="frame">6 × 4 = 4 × {BOX}</p><p class="frame">2 × 9 &lt; {BOX} × 2</p>',
             a="any number 0 to 6 · 6 · 10 or more"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =. How do you know?",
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
<div class="dnm"><b>Gate:</b> if students cannot say what 5 × 4 means as “5 groups of 4”, reasoning will not work. Run the TA pre-teach first: arrange 15 cubes into 5 groups of 3, then 3 groups of 5.</div>""",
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
        stuck="Gate: if “groups of” is not secure, run the TA pre-teach: 15 cubes as 5 groups of 3, then 3 groups of 5."),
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
    _gd(point="★★★ Tiny judges by the first number.", student="“Tiny is wrong. The factors are the same the other way round, so they are equal.”",
        steps="1. Read both as “groups of”. 2. Are the factors swapped? 3. Work out both to check. 4. Is Tiny correct?",
        tell="“The first number does not decide. Check both totals.”",
        ell="Pre-teach “correct” = right. Frame: “Tiny is not correct because ___.”",
        tier2="Build 8 × 4 with counters and turn it to 4 × 8.",
        watch="Agreeing with Tiny. Response: “Turn the array. Did any counters change?”",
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
              "In this problem we check if Tiny is correct.", "In this problem we find numbers that make it true."],
    "exit": ["In this problem we compare 4 × 5 and 5 × 4.", "In this problem we compare 2 divisions."],
}, learn="In this part we learn 3 words: groups of, factor and commutative.")
# exit: picture stacked big on top, the compare sentence under it (Tim, 24 Nov: never a small picture beside text)
L["exit"][0]["svg"] = compare(array(4, 5), "4 × 5", array(5, 4, color=BLUE), "5 × 4", gap=70)
L["exit"][0]["work"] = cmp("4 × 5", "5 × 4") + '<p class="frame">I know because</p>' + lines(1)
L["exit"][1]["svg"] = compare(bar(20, 4, 220, show=False), "20 ÷ 4", bar(20, 5, 220, show=False), "20 ÷ 5", gap=60)
L["exit"][1]["work"] = cmp("20 ÷ 4", "20 ÷ 5")
_upgrade_notes(L)
