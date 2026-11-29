"""G1 · Use arrays.
Sources: WRM Y2 Spring Block 1 (Multiplication and division) Step 6 teaching slides, worksheet, TA pre-teach,
TA worksheet, answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: object
and counter arrays with the rows or the columns looped, and boxes to draw arrays in. CCSS test format added
(2.OA.C.4): draw an array for a repeated addition (3 + 3 + 3 + 3 + 3 = 15)."""
import svg
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._g1_w10 import eq, eqs
from defs._g2_mult import groups
from defs._yb26 import finish, W, big, arr, objarr, blankbox, coins_row, mc, tf_rows, RED, BLUE, YEL, GRN

A = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
CT = lambda n, r: {"k": "counters", "n": n, "rows": r}


def mult2():
    return eqs("{S} × {S} = {S}", "{S} × {S} = {S}")


L = dict(
    id="G1_Use_arrays", warm_h=30, check_h=46,
    tools=["array", "counters", "equalgroups", "grid"],
    grade="Grade 1",
    title="Use arrays",
    ican="I can use an array to write additions and multiplications.",
    ccss="2.OA.C.4, 1.OA.C.5",
    wrm="WRM Year 2 · Spring Block 1 · Step 6",
    warm_domains=["Add", "Money", "Compare", "Add tens"],
    warm=[],
    prereq=[
        dict(q=f'5 + 5 + 5 = ? Circle it.{choices([10, 15, 20])}', a="15", slide="5 + 5 + 5 = ___"),
        dict(q=f'How many?<div class="vis">{groups(3, 2, r=9)}</div><p class="big">3 groups of 2 = {SBOX}</p>', a="6", slide="3 groups of 2 = ___"),
        dict(q=f'Row or column?<div class="vis">{arr(1, 5, r=11, gap=30, color=BLUE)}</div>{choices(["row", "column"])}', a="row (it goes across)", slide="Is it a row or a column?"),
    ],
    intro=dict(
        vocab=[("row", "goes across ↔"), ("column", "goes down ↕"), ("array", "equal rows and equal columns")],
        svg=svg.side_by_side(arr(3, 5, r=14, gap=38, ring="rows"), arr(3, 5, r=14, gap=38, ring="cols", color=BLUE), gap=40),
        rule="3 rows of 5: 5 + 5 + 5 = 15 and 3 × 5 = 15. 5 columns of 3: 3 + 3 + 3 + 3 + 3 = 15 and 5 × 3 = 15.",
        stem="There are ___ rows of ___. ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="How many apples? Read the rows.", svg=objarr(3, 5, "apple", s=44, gap=12),
             work=eqs("5 + 5 + 5 = {B}", "3 × 5 = {B}"), a="15 · 3 × 5 = 15",
             notes="DO: Loop each row. SAY: 'A row goes across. 3 rows. Each row has 5.' Write 5 + 5 + 5 = 15. SAY: '3 rows of 5. 3 × 5 = 15.' The × sign means “groups of” or “rows of”."),
        dict(prompt="Same apples. Read the columns.", svg=objarr(3, 5, "apple", s=44, gap=12),
             work=eqs("3 + 3 + 3 + 3 + 3 = {B}", "5 × 3 = {B}"), a="15 · 5 × 3 = 15",
             notes="DO: Loop each column. SAY: 'A column goes down. 5 columns. Each column has 3.' Write 3 + 3 + 3 + 3 + 3 = 15 and 5 × 3 = 15. ASK: 'Same apples. Same total?' (Yes: 3 × 5 = 5 × 3.)"),
    ],
    wedo=[
        dict(prompt="How many stars?", svg=objarr(2, 6, "star", s=34, gap=8), work=eqs("6 + 6 = {B}", "2 × 6 = {B}"), a="12 · 2 × 6 = 12",
             notes="Partner A loops the rows, B says the addition. Together: '2 rows of 6. 2 × 6 = 12.'"),
        dict(prompt="Write 2 multiplications for the array.", svg=arr(3, 4, r=13, gap=36, color=GRN), work=mult2(), a="3 × 4 = 12 · 4 × 3 = 12",
             notes="ASK: 'How many rows? How many in each row?' (3 × 4.) 'How many columns? How many in each?' (4 × 3.) Same 12 counters."),
        dict(prompt="Draw an array to show 3 + 3 + 3 + 3 + 3 = 15.", svg=blankbox(300, 160), work=eq("{S} × 3 = 15"),
             a="5 rows of 3 (or 3 rows of 5). 5 × 3 = 15.",
             notes="ASK: 'How many 3s are added?' (5.) 'So draw 5 rows of 3.' Count in 3s to check: 3, 6, 9, 12, 15. Tests ask it this way."),
        dict(prompt="Draw an array to show 7 × 3.", svg=blankbox(300, 160), work=eq("7 × 3 = {B}"), a="7 rows of 3 (or 3 rows of 7). 21.",
             notes="SAY: '7 × 3: 7 rows of 3.' Draw row by row. Count in 3s or add 7 + 7 + 7 for the columns: 21."),
    ],
    youdo=[
        dict(stars=1, prompt="How many counters?", svg=arr(2, 5, r=14, gap=38), work=eqs("5 + 5 = {B}", "2 × 5 = {B}"), a="10 · 2 × 5 = 10"),
        dict(stars=1, prompt="Read the columns.", svg=arr(2, 4, r=14, gap=38, color=BLUE, lines="cols"), work=eqs("2 + 2 + 2 + 2 = {B}", "4 × 2 = {B}"), a="8 · 4 × 2 = 8"),
        dict(stars=1, prompt="How many eggs?", svg=objarr(2, 3, "egg", s=44, gap=12), work=eqs("There are {S} rows of {S}.", "2 × 3 = {B}"), a="2 rows of 3. 6."),
        dict(stars=2, prompt="Write 2 multiplications for the array.", svg=arr(2, 9, r=10, gap=26), work=mult2(), a="2 × 9 = 18 · 9 × 2 = 18"),
        dict(stars=2, prompt="Which matches the array? Circle it.", svg=arr(4, 3, r=12, gap=32, color=GRN), work=mc(["4 × 3 = 12", "4 + 3 = 7", "3 × 3 = 9"]), a="a) 4 × 3 = 12"),
        dict(stars=2, prompt="Draw an array to show 2 + 2 + 2 = 6.", svg=blankbox(300, 140), work=eq("{S} × 2 = 6"), a="3 rows of 2. 3 × 2 = 6."),
        dict(stars=3, work=True, multistep=True, prompt="A box has 3 rows of 4 cakes. Sam eats 2 cakes. How many cakes are left?",
             a="10. 3 × 4 = 12, 12 − 2 = 10."),
        dict(stars=3, prompt="Can you see 5 × 4 and 4 × 5 in this array?", svg=arr(4, 5, r=11, gap=30), work=yes_no() + eqs("5 × 4 = {S}", "4 × 5 = {S}"),
             a="Yes. 4 rows of 5 and 5 columns of 4. Both 20."),
    ],
    exit=[
        dict(wide=True, prompt="How many counters?", svg=arr(3, 6, r=14, gap=38), work=eqs("6 + 6 + 6 = {B}", "3 × 6 = {B}"), a="18 · 3 × 6 = 18"),
        dict(wide=True, prompt="True or false? Circle.", work=tf_rows("4 × 2 = 2 × 4", "2 × 5 = 5 + 5", "3 × 3 = 6"), a="True · True · False (3 × 3 = 9)"),
    ],
)

# ---------- Guide D (Y2 Spr B1 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 6 · Use arrays"
L["guide_url"] = "https://drive.google.com/file/d/1406QsptGJmqbj4tDb_z5Ip3p6IKrUCRA/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>One array shows 2 additions and 2 multiplications: “There are ___ rows of ___. ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> rows go across, columns go down. 3 rows of 5 is 3 × 5; 5 columns of 3 is 5 × 3. Same counters, same total.</div>
<h4>Key model</h4><p>Counter arrays: loop the rows, then the columns. Draw arrays from a repeated addition or a multiplication.</p>
<h4>Avoid</h4><p>The word “commutative”. Big arrays to count in 1s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add equal numbers: 5 + 5 + 5.</li><li>Equal groups: 3 groups of 2.</li><li>A row goes across.</li></ul>
<div class="dnm"><b>Gate:</b> if repeated addition is shaky, run the TA pre-teach: make 3 rows of 4 counters and add the rows.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>row</b> = goes across ↔</li><li><b>column</b> = goes down ↕</li><li><b>array</b> = equal rows and equal columns</li></ul>
<h4>Teacher words</h4><ul><li>“How many rows? How many in each row?”</li><li>“What addition do you see? What multiplication?”</li><li>“What do you notice?”</li></ul>
<h4>Routine</h4><p>Loop it, add it, multiply it, say it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Loop the rows: 5 + 5 + 5 = 15, 3 × 5 = 15.</li><li>Loop the columns: 3 + 3 + 3 + 3 + 3 = 15, 5 × 3 = 15.</li><li>Same array, same total.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 3 + 5:</b> “3 rows OF 5: add 5 three times.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the rows, B reads the columns. Compare the totals.</p>
<h4>Watch for</h4><ul><li><b>Unequal rows when drawing:</b> “Every row the same.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and grid paper on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read rows and columns, write the addition and the multiplication. Leave the cakes story until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 rows of 6: 6 + 6 + 6 = 18, 3 × 6 = 18.</li><li>True, true, false. Shows: links × to repeated addition.</li></ul>
<h4>Show call</h4><p>“Draw 2 different arrays for 12. What multiplications do they show?” (2 × 6, 3 × 4 ...)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ rows of ___. ___ × ___ = ___.”</p><h4>Support</h4><p>Counters, grid paper and a 10 by 10 array mat.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 5 three times.", steps=["5 + 5 = 10.", "10 + 5 = 15."], tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        point="Repeated addition.", say="“5, 10, 15.”", ell="Count in 5s on fingers.", tier2="3 hands of 5.", watch="Writing 10. Response: “How many 5s?”"),
    _gd(intro="In this problem we count 3 groups of 2.", steps=["Each plate has 2.", "Count in 2s: 2, 4, 6."], tools=[{"k": "equalgroups", "groups": 3, "each": 2}],
        point="Equal groups.", say="“3 groups of 2.”", ell="Frame: “3 groups of 2 is ___.”", tier2="Counters on 3 plates.", watch="Writing 5. Response: “Count every counter.”",
        stuck="Gate: if equal groups are shaky, run the TA pre-teach first."),
    _gd(intro="In this problem we decide: row or column?", steps=["It goes across.", "Across is a row."], tools=[A(1, 5)],
        point="A row goes across.", say="“Across or down?”", ell="Sweep a hand across: “row”.", tier2="Lay a pencil along it.", watch="Circling column. Response: “Down is a column.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: row, column and array.", point="An array shows equal groups in rows (and in columns), so it shows repeated addition and multiplication.",
                       ell="Pre-teach row, column, array with hand sweeps.", student="“There are ___ rows of ___. ___ × ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build 3 rows of 5 counters; loop each row with string.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read the rows of apples.", steps=["Loop each row: 3 rows.", "Each row has 5.", "5 + 5 + 5 = 15.", "3 × 5 = 15."], tools=[A(3, 5)],
        point="3 rows of 5 is 5 added 3 times: 3 × 5.", say="“3 rows of 5. 3 × 5 = 15.”", student="“There are 3 rows of 5. 3 × 5 = 15.”",
        ell="Read × as “rows of”.", tier2="Build it with counters.", watch="Writing 3 + 5 = 8. Response: “3 rows OF 5.”"),
    _gd(intro="In this problem we read the columns of the same apples.", steps=["Loop each column: 5 columns.", "Each column has 3.", "3 + 3 + 3 + 3 + 3 = 15.", "5 × 3 = 15."], tools=[A(3, 5)],
        point="The same array read down: 5 × 3 = 15, the same total.", say="“Same apples. Same total?”", student="“There are 5 columns of 3. 5 × 3 = 15.”",
        ell="Sweep down for “column”.", tier2="Lay pencils down the columns.", watch="Counting rows again. Response: “Down, not across.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count the stars in rows.", steps=["2 rows of 6.", "6 + 6 = 12.", "2 × 6 = 12."], tools=[A(2, 6)],
        point="Rows give the addition and the multiplication.", say="“How many rows? How many in each?”", student="“2 rows of 6. 2 × 6 = 12.”",
        ell="Partners say the stem.", tier2="Counters on the stars.", watch="Writing 2 + 6. Response: “2 rows OF 6.”"),
    _gd(intro="In this problem we write 2 multiplications for one array.", steps=["Rows: 3 rows of 4: 3 × 4 = 12.", "Columns: 4 columns of 3: 4 × 3 = 12."], tools=[A(3, 4)],
        point="One array, two multiplications, same total.", say="“Read it across. Now read it down.”", student="“3 × 4 = 12 and 4 × 3 = 12.”",
        ell="Frame: “___ rows of ___.”", tier2="Loop rows in one color, columns in another.", watch="Writing 3 × 4 twice. Response: “Now read the columns.”"),
    _gd(intro="In this problem we draw an array for 3 + 3 + 3 + 3 + 3. Tests ask it this way.", steps=["Count the 3s: 5.", "Draw 5 rows of 3.", "Count: 15.", "5 × 3 = 15."],
        tools=[A(5, 3), {"k": "grid", "cols": 8, "rows": 6}], point="Each 3 in the addition is one row of 3.", say="“How many 3s are added?”",
        student="“5 rows of 3. 5 × 3 = 15.”", ell="Point to each 3 and draw one row for it.", tier2="Place counters first, then draw.",
        watch="Drawing 3 rows of 3. Response: “Count the 3s in the addition.”"),
    _gd(intro="In this problem we draw an array for 7 × 3.", steps=["7 × 3: 7 rows of 3.", "Draw 7 rows of 3 dots.", "Count in 3s: 21."], tools=[A(7, 3)],
        point="A multiplication tells you the array: 7 rows of 3.", say="“7 × 3 is 7 rows of 3.”", student="“7 × 3 = 21.”",
        ell="Read × as “rows of”.", tier2="Use grid paper: 1 dot per square.", watch="Drawing 7 dots and 3 dots. Response: “7 rows, 3 in each.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count 2 rows of 5.", steps=["2 rows. 5 in each.", "5 + 5 = 10.", "2 × 5 = 10."], tools=[A(2, 5)],
        point="★ Rows to addition and multiplication.", ell="Frame: “2 rows of 5.”", tier2="Counters on the array.", tell="“Each row is one 5.”",
        watch="Writing 2 + 5. Response: “2 rows OF 5.”"),
    _gd(intro="In this problem we read the columns.", steps=["4 columns. 2 in each.", "2 + 2 + 2 + 2 = 8.", "4 × 2 = 8."], tools=[A(2, 4)],
        point="★ Columns go down.", ell="Sweep down: “column”.", tier2="Lay pencils down the columns.", tell="“Read down this time.”",
        watch="Writing 4 + 4. Response: “Each column has 2.”"),
    _gd(intro="In this problem we count the eggs.", steps=["2 rows of 3.", "2 × 3 = 6."], tools=[A(2, 3)],
        point="★ Object arrays.", ell="Frame: “There are 2 rows of 3.”", tier2="Counters on the eggs.", tell="“Rows first, then each row.”",
        watch="Writing 3 rows. Response: “Across is a row.”"),
    _gd(intro="In this problem we write 2 multiplications.", steps=["Rows: 2 × 9 = 18.", "Columns: 9 × 2 = 18."], tools=[A(2, 9)],
        point="★★ One array, two multiplications.", ell="Frame: “___ rows of ___.”", tier2="Loop the rows, then the columns.", tell="“Read across, then down.”",
        watch="Same fact twice. Response: “Now read the columns.”"),
    _gd(intro="In this problem we choose the multiplication. Tests ask it this way.", steps=["4 rows of 3.", "4 × 3 = 12.", "Circle a)."], tools=[A(4, 3)],
        point="★★ Match a multiplication to an array.", ell="Read each choice aloud.", tier2="Count the array first.", tell="“Rows of how many?”",
        watch="Circling b) 4 + 3. Response: “4 rows OF 3.”"),
    _gd(intro="In this problem we draw an array for 2 + 2 + 2.", steps=["Count the 2s: 3.", "Draw 3 rows of 2.", "3 × 2 = 6."], tools=[A(3, 2), {"k": "grid", "cols": 6, "rows": 4}],
        point="★★ Repeated addition to an array.", ell="Point to each 2: one row.", tier2="Counters first, then draw.", tell="“One row for each 2.”",
        watch="Drawing 2 rows of 2. Response: “How many 2s?”"),
    _gd(intro="In this problem we solve a story in 2 steps.", steps=["Step 1: 3 rows of 4: 3 × 4 = 12.", "Step 2: Sam eats 2: 12 − 2 = 10.", "Write: 10 cakes are left."],
        tools=[A(3, 4), {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [2, "?"]}], point="★★★ Use the array, then take away.",
        ell="Teach “left”: what is still there.", tier2="Draw the box of cakes on the grid. Cross out 2.", tell="“2 steps. Draw the cakes on the grid.”",
        watch="Stopping at 12. Response: “Then Sam eats 2.”", reveals="Two-step problem with an array. Skip if overloaded."),
    _gd(intro="In this problem we look for 5 × 4 and 4 × 5.", steps=["Rows: 4 rows of 5: 4 × 5 = 20.", "Columns: 5 columns of 4: 5 × 4 = 20.", "Circle Yes."], tools=[A(4, 5)],
        point="★★★ Both multiplications are in one array.", ell="Frame: “I can see ___ because ___.”", tier2="Loop rows in red, columns in blue.",
        tell="“Read it across and down.”", watch="Saying no. Response: “Read the columns.”", reveals="Sees both facts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read 3 rows of 6.", steps=["6 + 6 + 6 = 18.", "3 × 6 = 18."], tools=[A(3, 6)],
        point="Array to addition and multiplication.", reveals="18 both ways. Students who write 3 + 6 need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow counters.", watch="Writing 9. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we decide true or false.", steps=["Check each one with an array.", "3 × 3 = 9, not 6."], tools=[A(3, 3)],
        point="Link × to repeated addition.", reveals="True, true, false.", ell="Teach “true” and “false”: thumbs up, thumbs down.",
        tier2="Read aloud; allow counters.", watch="True for 3 × 3 = 6. Note it for tomorrow."),
]): p["guide"] = g

finish(L, "In this lesson we will use arrays. We write additions and multiplications.",
       [W(big("7 + 3 ="), "10", "7 + 3 = ___", "Add", "fluency", calc=True),
        W(f'How much money?<div class="vis">{coins_row(3, 10, r=26)}</div><p class="big">{BOX} dirhams</p>', "30 dirhams", "How much money? 3 coins of 10 dh.", "Money", "last term"),
        W(f'Circle the <b>smaller</b> number.{choices([68, 86])}', "68", "Circle the smaller number: 68 or 86.", "Compare", "last month"),
        W(big("30 + 40 ="), "70", "30 + 40 = ___", "Related facts", "last week", calc=True)],
       "add, money, compare, related facts",
       "Read every box aloud. Let students point first. Help: a ten frame for 7 + 3; count the coins in 10s; compare the tens first; 3 + 4 = 7, so 3 tens + 4 tens.",
       {})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd(support=s)


def _arr(r, c, cols=False, draw=False, say=None):
    t = r * c
    if cols:
        c1 = [f"Build {r} rows of {c} counters.", f"Lay a pencil down each column: {c} columns of {r}.", f"Add the columns: {' + '.join([str(r)] * c)} = {t}."]
    else:
        c1 = [f"Build {r} rows of {c} counters." if not draw else f"Put out {r} rows of {c} counters, then copy them as dots.", f"Loop each row: {r} rows, {c} in each.", f"Add the rows: {' + '.join([str(c)] * r)} = {t}."]
    return _s(c1, [f"Draw {r} rows of {c} dots on grid paper.", f"Ring each {'column' if cols else 'row'}. Count in {r if cols else c}s to {t}."],
              say or (f"“{c} columns of {r}. {c} × {r} = {t}.”" if cols else f"“{r} rows of {c}. {r} × {c} = {t}.”"),
              [A(r, c), CT(t, c), {"k": "equalgroups", "groups": c if cols else r, "each": r if cols else c, "total": t}])


_add("prereq", [
    _s(["Make 3 towers of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw 3 jumps of 5 on a number line."], "“5 added 3 times is 15.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}]),
    _s(["Put 2 counters on each of 3 plates.", "Count in 2s: 2, 4, 6."], ["Draw 3 circles with 2 dots in each."], "“3 groups of 2 is 6.”", [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, CT(6, 2)]),
    _s(["Lay 5 counters in a line across the desk.", "Sweep a hand across: a row."], ["Draw 5 dots across. Draw 5 dots down. Label row and column."], "“A row goes across. A column goes down.”", [A(1, 5), A(5, 1)]),
])
_add("ido", [_arr(3, 5), _arr(3, 5, cols=True, say="“Same apples read down: 5 columns of 3. 5 × 3 = 15, the same total.”")])
_add("wedo", [_arr(2, 6), _arr(3, 4, say="“Across: 3 rows of 4, 3 × 4. Down: 4 columns of 3, 4 × 3. Both 12.”"),
              _arr(5, 3, draw=True, say="“Each 3 in the addition is 1 row of 3. 5 rows: 5 × 3 = 15.”"), _arr(7, 3, draw=True)])
_add("youdo", [_arr(2, 5), _arr(2, 4, cols=True), _arr(2, 3), _arr(2, 9, say="“2 rows of 9 and 9 columns of 2: both 18.”"),
               _arr(4, 3, say="“4 rows of 3 is 4 × 3, not 4 + 3.”"), _arr(3, 2, draw=True, say="“Each 2 is a row. 3 rows of 2: 3 × 2 = 6.”"),
               _s(["Build 3 rows of 4 counters: the cakes.", "Count: 12.", "Take 2 away: 10 left."], ["Draw 3 rows of 4 dots.", "Cross out 2. Count the rest."], "“First the array, then take away what Sam eats.”",
                  [A(3, 4), {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [2, "?"], "answer": 10}]),
               _arr(4, 5, say="“4 rows of 5 is 4 × 5. 5 columns of 4 is 5 × 4. Both 20.”")])
_add("exit", [_arr(3, 6), _s(["Build 4 rows of 2, then turn it: 2 rows of 4. Same counters.", "Build 2 rows of 5: 5 + 5.", "Build 3 rows of 3: 9, not 6."], ["Draw each array. Count the dots."], "“An array shows if a fact is true.”", [A(3, 3), A(4, 2)])])

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Show 7 on a ten frame.", "Add 3.", "The frame is full: 10."], point="7 and 3 is a bond to 10.",
        ell="Frame: “7 and 3 make ___.”", tier2="Ten frame and counters.", watch="Writing 11. Response: “Is the frame full or more?”",
        tools=[{"k": "tenframe", "count": 10}], support=_s(["Put 7 counters on a ten frame.", "Add 3: it is full, 10."], ["Draw a ten frame: 7 dots, then 3 more."], "“7 and 3 fill the ten frame.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we count 10 dh coins.", steps=["Each coin is 10 dh.", "10, 20, 30.", "Write 30."], point="Equal coins: count in 10s.",
        ell="Frame: “There are ___ dirhams.”", tier2="Play coins.", watch="Writing 3. Response: “Each coin is 10.”",
        tools=[{"k": "coins", "coins": [10, 10, 10]}], support=_s(["Put out 3 coins of 10 dh.", "Touch each: 10, 20, 30."], ["Jump 3 times in 10s on a number line."], "“3 coins of 10 dh is 30 dirhams.”", [{"k": "coins", "coins": [10, 10, 10]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Look at the tens.", "68 has 6 tens; 86 has 8 tens.", "Circle 68."], point="Fewer tens means a smaller number.",
        ell="Frame: “68 is smaller than 86.”", tier2="Build both with rods and cubes.", watch="Circling 86. Response: “Look at the tens first.”",
        tools=[{"k": "compare", "a": 68, "b": 86}], support=_s(["Build 68 and 86 with ten rods and cubes.", "Compare the rods: 6 and 8."], ["Mark 68 and 86 on a number line 0 to 100."], "“6 tens is less than 8 tens.”",
                                                                                   [{"k": "compare", "a": 68, "b": 86}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [68, 86]}])),
    _gd(intro="In this box we add tens.", steps=["3 + 4 = 7.", "So 3 tens + 4 tens = 7 tens.", "Write 70."], point="3 + 4 = 7 helps: 3 tens and 4 tens make 7 tens.",
        ell="Frame: “3 tens + 4 tens = ___ tens.”", tier2="Ten rods.", watch="Writing 7. Response: “7 tens. What is that worth?”",
        tools=[{"k": "bundles", "tens": 7, "ones": 0}], support=_s(["Put out 3 ten rods and 4 ten rods.", "Count in tens: 10, 20 … 70."], ["Draw a number line in tens. Start at 30, jump +10 four times."], "“3 tens and 4 tens make 7 tens: 70.”",
                                                                                     [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Arrays are Grade 2 (2.OA.C.4)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[68, 86], answer=68, correct_when='Points to or taps 68: 68', tool={'k': 'compare', 'a': 68, 'b': 86}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 40 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 15, 20], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'numberline', 'from': 0, 'to': 15, 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['row', 'column'], answer='row', correct_when='Points to or taps row: row (it goes across)', tool={'k': 'array', 'rows': 1, 'cols': 5, 'showTotal': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + 5 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '3 × 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15, 3, 5 and 15 (or holds up the cards): 15 · 3 × 5 = 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '3 + 3 + 3 + 3 + 3 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '5 × 3 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15, 5, 3 and 15 (or holds up the cards): 15 · 5 × 3 = 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 + 6 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '2 × 6 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 12, 2, 6 and 12 (or holds up the cards): 12 · 2 × 6 = 12', tool={'k': 'array', 'rows': 2, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 × ___ = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '3 × 4 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '4 × 3 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 3 × 4 = 12 · 4 × 3 = 12 (or holds up the cards): 3 × 4 = 12 · 4 × 3 = 12', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='build', prompt='Use counters in rows to show 3 + 3 + 3 + 3 + 3 = 15.', correct_when='Builds it: 5 rows of 3 (or 3 rows of 5). 5 × 3 = 15.', tool={'k': 'array', 'rows': 5, 'cols': 3, 'showTotal': True}),
        dict(mode='build', prompt='Use counters in rows to show 7 × 3.', correct_when='Builds it: 7 rows of 3 (or 3 rows of 7). 21.', tool={'k': 'array', 'rows': 7, 'cols': 3, 'showTotal': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + 5 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '2 × 5 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 10, 2, 5 and 10 (or holds up the cards): 10 · 2 × 5 = 10', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 2 + 2 + 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '4 × 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8, 4, 2 and 8 (or holds up the cards): 8 · 4 × 2 = 8', tool={'k': 'array', 'rows': 2, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ rows of ....', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'There are 2 rows of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '2 × 3 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 2, 3 and 6 (or holds up the cards): 2 rows of 3. 6.', tool={'k': 'array', 'rows': 2, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 × ___ = ...', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '2 × 9 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '9 × ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '9 × 2 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 2 × 9 = 18 · 9 × 2 = 18 (or holds up the cards): 2 × 9 = 18 · 9 × 2 = 18', tool={'k': 'array', 'rows': 2, 'cols': 9, 'showTotal': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['4 × 3 = 12', '4 + 3 = 7', '3 × 3 = 9'], answer='4 × 3 = 12', correct_when='Points to or taps 4 × 3 = 12: a) 4 × 3 = 12', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='build', prompt='Use counters in rows to show 2 + 2 + 2 = 6.', correct_when='Builds it: 3 rows of 2. 3 × 2 = 6.', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cakes on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 after the steps: 10. 3 × 4 = 12, 12 − 2 = 10.', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can you see 5 × 4 and 4 × 5 in this array?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 4 rows of 5 and 5 columns of 4. Both 20.', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 + 6 + 6 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': '3 × 6 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 18, 3, 6 and 18 (or holds up the cards): 18 · 3 × 6 = 18', tool={'k': 'array', 'rows': 3, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True · True · False (3 × 3 = 9)', tool={'k': 'array', 'rows': 3, 'cols': 3, 'showTotal': True}),
    ],
})
