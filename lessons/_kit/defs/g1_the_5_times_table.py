"""G1 · The 5 times-table.
Sources: WRM Y2 Spring Block 1 (Multiplication and division) Step 15 teaching slides, worksheet, TA pre-teach,
TA worksheet, answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hands of
5 fingers, rows of 5, a number line in jumps of 5 and plain 5 dh coins (Qatari money, no real designs)."""
import svg
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._g1_w10 import eq, eqs
from defs._g2_mult import groups
from defs._yb26 import finish, W, big, arr, objarr, blankbox, coins_row, hands, nline, tens_bar, mc, tf_rows, RED, BLUE

NL = lambda n, hide=(): {"k": "numberline", "from": 0, "to": 5 * n, "step": 5, "labels": "all", "jumps": [[5 * i, 5 * i + 5, "+5"] for i in range(n)]}
MC5 = {"k": "multchart", "col": 5, "upTo": 12}
EG = lambda g: {"k": "equalgroups", "groups": g, "each": 5}
COINS = lambda n: {"k": "coins", "coins": [5] * n}

L = dict(
    id="G1_The_5_times_table", warm_h=30, check_h=46,
    tools=["numberline", "multchart", "equalgroups", "coins", "hundred"],
    grade="Grade 1",
    title="The 5 times-table",
    ican="I can use the 5 times-table.",
    ccss="2.NBT.A.2, 2.OA.C.4",
    wrm="WRM Year 2 · Spring Block 1 · Step 15",
    warm_domains=["Add", "Money", "Compare", "Arrays"],
    warm=[],
    prereq=[
        dict(q=f'5, 10, 15. What comes next?{choices([16, 20])}', a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=f'How many?<div class="vis">{groups(2, 5, r=9)}</div><p class="big">{SBOX}</p>', a="10", slide="2 groups of 5. How many?"),
        dict(q=f'5 + 5 + 5 = ? Circle it.{choices([10, 15, 20])}', a="15", slide="5 + 5 + 5 = ___"),
    ],
    intro=dict(
        vocab=[("times-table", "count in equal groups"), ("multiply ×", "groups of"), ("equal groups", "the same in each group")],
        svg=hands(4, s=30),
        rule="Each hand has 5 fingers. 4 hands: 5, 10, 15, 20. 4 groups of 5 = 20, so 4 × 5 = 20.",
        stem="___ groups of 5 = ___. ___ × 5 = ___.",
    ),
    ido=[
        dict(wide=True, prompt="How many fingers? Count in 5s.", svg=svg.stack(hands(3, s=32), tens_bar([5, 10, None], cell=64, h=54), gap=14),
             work=eqs("3 groups of 5 = {B}", "3 × 5 = {B}"), a="15 · 3 × 5 = 15",
             notes="DO: Touch each hand. SAY: '5, 10, 15.' Write 15 on the track. SAY: '3 groups of 5 is 15. 3 × 5 = 15.' ASK: 'What is the next one? 4 × 5?' (20.)"),
        dict(wide=True, prompt="Complete the number line. Count in 5s.", svg=nline(5, 7, blanks=(2, 4, 6), unit=62),
             work=eq("7 × 5 = {B}"), a="10, 20, 30 · 7 × 5 = 35",
             notes="DO: Point to each jump. SAY: 'Each jump is 5.' Fill 10, 20, 30 together. Count the jumps: 7 jumps of 5 is 35. ASK: 'What do you notice about the last digits?' (0 or 5.)"),
    ],
    wedo=[
        dict(prompt="How much money?", svg=coins_row(6, 5, r=26, gap=8), work=eqs("6 × 5 = {B}", "{B} dirhams"), a="30 · 30 dirhams",
             notes="Partner A touches each coin, B counts in 5s: 5, 10, 15, 20, 25, 30. Together: '6 × 5 = 30. 30 dirhams.'"),
        dict(prompt="Draw a picture to show 4 × 5.", svg=blankbox(300, 150), work=eq("4 × 5 = {B}"), a="4 groups of 5 (or 4 rows of 5). 20.",
             notes="ASK: 'What does 4 × 5 mean?' (4 groups of 5.) Draw 4 hands, 4 rows of 5 dots or 4 bags of 5. Count in 5s: 20."),
        dict(prompt="Compare. Circle <, > or =.", work=big("7 × 5 &nbsp;?&nbsp; 5 × 8") + choices(["<", ">", "="]), a="< (7 fives is less than 8 fives)",
             notes="ASK: '7 groups of 5 or 8 groups of 5: which is more?' (8.) So 7 × 5 < 5 × 8. Then 12 × 5 = 5 × 12: same numbers."),
        dict(prompt="Find the missing numbers.", work=eqs("{S} = 9 × 5", "40 = 5 × {S}"), a="45 · 8",
             notes="ASK: 'Count 9 fives.' (45.) Then: 'How many 5s make 40?' Count in 5s on fingers: 8."),
    ],
    youdo=[
        dict(stars=1, prompt="How many stars?", svg=objarr(2, 5, "star", s=40, gap=10), work=eqs("2 × 5 = {B}"), a="10"),
        dict(stars=1, prompt="Count the jumps.", svg=nline(5, 4, unit=62), work=eq("4 × 5 = {B}"), a="20"),
        dict(stars=1, prompt="Complete the track. Count in 5s.", svg=tens_bar([5, 10, 15, None, None, 30], cell=56, h=52), a="20, 25"),
        dict(stars=2, prompt="Find the missing numbers.", work=eqs("{S} = 11 × 5", "35 = {S} × 5", "5 × 0 = {S}", "10 = 5 × {S}"), a="55 · 7 · 0 · 2"),
        dict(stars=2, prompt="Which times-table does the number line show? Circle it.", svg=nline(5, 3, unit=64),
             work=mc(["1 times-table", "2 times-table", "5 times-table"]), a="c) 5 times-table: the jumps are 5"),
        dict(stars=2, wide=True, prompt="Compare. Circle <, > or =.", work=big("6 × 5 &nbsp;?&nbsp; 4 × 5 + 2 × 5") + choices(["<", ">", "="]), a="= (both are 30)"),
        dict(stars=3, work=True, multistep=True, prompt="A sandwich costs 5 dh. Jassim buys 4 sandwiches. Jassim pays with 50 dh. How much change does Jassim get?",
             a="30 dh. 4 × 5 = 20, 50 − 20 = 30."),
        dict(stars=3, prompt="Tiny says: “5 × 7 = 30.” Is Tiny right?", svg=nline(5, 7, unit=50), work=yes_no() + eq("5 × 7 = {B}"), a="No. 7 jumps of 5: 35."),
    ],
    exit=[
        dict(wide=True, prompt="Find the missing numbers.", work=eqs("10 × 5 = {B}", "{B} × 5 = 15"), a="50 · 3"),
        dict(wide=True, prompt="How much money?", svg=coins_row(5, 5, r=28), work=eqs("5 × 5 = {B}"), a="25 (25 dirhams)"),
    ],
)

# ---------- Guide D (Y2 Spr B1 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 15 · The 5 times-table"
L["guide_url"] = "https://drive.google.com/file/d/15B8AJrGmSKUk9qXml-BRz2g7mj65vP1p/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The 5 times-table counts equal groups of 5: “___ groups of 5 = ___. ___ × 5 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> every multiple of 5 ends in 0 or 5. 7 × 5 means 7 groups of 5: count 7 jumps, not 7 ones. 5 × 7 = 7 × 5.</div>
<h4>Key model</h4><p>Hands of 5 fingers, rows of 5, a number line in jumps of 5, 5 dh coins.</p>
<h4>Avoid</h4><p>Reciting the table with no picture. Counting every finger in 1s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 5s to 20.</li><li>2 groups of 5 = 10.</li><li>5 + 5 + 5 = 15.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s is shaky, run the instructional assistant pre-teach: hands of 5, count in 5s to 50 and back.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>times-table</b> = count in equal groups</li><li><b>multiply ×</b> = groups of</li><li><b>equal groups</b> = the same in each group</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups? How many in each group?”</li><li>“What do you notice about the last digit?”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Count in 5s with hands, then say the fact: “4 groups of 5 is 20. 4 × 5 = 20.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hands: count in 5s, 3 × 5 = 15.</li><li>Number line: jumps of 5, fill the gaps.</li><li>Count the jumps: 7 × 5 = 35.</li><li>Notice: the ones digit is 0 or 5.</li></ol>
<h4>Watch for</h4><ul><li><b>7 × 5 = 12:</b> “× is groups of. 7 groups of 5.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each group, B counts in 5s. Swap. Say the fact together.</p>
<h4>Watch for</h4><ul><li><b>Counts every finger:</b> “Each hand is 5. Count the hands in 5s.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 5s number line and the multiplication chart (the 5 column, read down) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 5s and the facts to 10 × 5. Leave the comparing and the sandwich story until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>10 × 5 = 50, 3 × 5 = 15. Shows: knows the facts.</li><li>5 coins of 5 dh: 25. Shows: uses × for money.</li></ul>
<h4>Show call</h4><p>“Is 42 in the 5 times-table? How do you know?” (No: it does not end in 0 or 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ groups of 5 = ___. ___ × 5 = ___.”</p><h4>Support</h4><p>A 0 to 60 number line in 5s, 5 dh coins and the multiplication chart.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 5s.", steps=["Say 5, 10, 15.", "5 more is 20.", "Circle 20."], tools=[NL(4)],
        point="Count in 5s.", say="“5, 10, 15, ___.”", ell="Show a hand for each 5.", tier2="Count hands.", watch="Circling 16. Response: “5 more, not 1 more.”",
        stuck="Gate: if counting in 5s is shaky, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count 2 groups of 5.", steps=["Each plate has 5.", "5, 10."], tools=[EG(2)],
        point="Equal groups of 5.", say="“2 groups of 5.”", ell="Frame: “2 groups of 5 is ___.”", tier2="Counters on 2 plates.", watch="Writing 7. Response: “2 groups OF 5.”"),
    _gd(intro="In this problem we add 5 three times.", steps=["5 + 5 = 10.", "10 + 5 = 15."], tools=[NL(3)],
        point="Repeated addition.", say="“5, 10, 15.”", ell="Count on fingers.", tier2="3 hands of 5.", watch="Writing 10. Response: “How many 5s?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: times-table, multiply and equal groups.",
                       point="The 5 times-table counts equal groups of 5, so every answer is a count in 5s.",
                       ell="Pre-teach times-table, multiply (× = groups of), equal groups. Hold up hands of 5.",
                       student="“___ groups of 5 = ___. ___ × 5 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: students hold up hands; count the class in 5s.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count fingers in 5s.", steps=["Each hand has 5.", "Count: 5, 10, 15.", "3 groups of 5 = 15.", "3 × 5 = 15."], tools=[EG(3), NL(3)],
        point="3 × 5 means 3 groups of 5.", say="“3 groups of 5 is 15.”", student="“3 groups of 5 = 15. 3 × 5 = 15.”", ell="Read × as “groups of”.",
        tier2="Students hold up hands in a group of 3.", watch="Writing 8. Response: “3 groups OF 5.”"),
    _gd(intro="In this problem we fill the gaps on a 5s number line.", steps=["Each jump is 5.", "Fill 10, 20, 30.", "Count the jumps: 7.", "7 × 5 = 35."], tools=[NL(7)],
        point="Each jump of 5 is one group: 7 jumps is 7 × 5.", say="“Count the jumps, not the marks.”", student="“7 jumps of 5 is 35. 7 × 5 = 35.”",
        ell="Point to each jump: “one 5.”", tier2="Move a counter along the line.", watch="Writing 11 and 12. Response: “Each jump is 5.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count 5 dh coins.", steps=["Each coin is 5 dh.", "Count in 5s: 5 ... 30.", "6 × 5 = 30.", "30 dirhams."], tools=[COINS(6)],
        point="Money in 5s: 6 coins of 5 dh is 6 × 5.", say="“Each coin is 5 dirhams.”", student="“6 × 5 = 30. 30 dirhams.”", ell="Teach “dirhams”.",
        tier2="Real or paper 5 dh coins.", watch="Writing 6. Response: “6 coins. Each is 5.”"),
    _gd(intro="In this problem we draw 4 × 5.", steps=["4 × 5 means 4 groups of 5.", "Draw 4 groups of 5 dots.", "Count in 5s: 20."], tools=[EG(4), {"k": "grid", "cols": 8, "rows": 5}],
        point="A drawing shows what × means.", say="“What does 4 × 5 mean?”", student="“4 groups of 5. 4 × 5 = 20.”", ell="Frame: “I drew ___ groups of ___.”",
        tier2="Give 20 counters to group first.", watch="Drawing 4 and 5 dots. Response: “4 groups, 5 in each.”"),
    _gd(intro="In this problem we compare multiplications.", steps=["7 groups of 5 or 8 groups of 5?", "8 groups is more.", "7 × 5 < 5 × 8: circle <."],
        tools=[MC5], point="More groups of 5 is more. Swapping the numbers keeps the answer.", say="“Which has more groups?”", student="“7 × 5 is less than 5 × 8.”",
        ell="Teach < (less than) and > (greater than): the open side faces the bigger.", tier2="Find each side first.", watch="Writing >. Response: “7 fives or 8 fives?”"),
    _gd(intro="In this problem we find missing numbers.", steps=["Count 9 fives: 45.", "How many 5s make 40? 8."], tools=[NL(9), MC5],
        point="= means “is the same as”, so the answer can come first.", say="“How many 5s make 40?”", student="“5 × 8 = 40.”",
        ell="Read = as “is the same as”.", tier2="Count in 5s on fingers.", watch="Writing 35 for 5 × ___ = 40. Response: “The box is how many 5s.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count 2 rows of 5 stars.", steps=["2 rows of 5.", "5, 10.", "2 × 5 = 10."], tools=[{"k": "array", "rows": 2, "cols": 5}],
        point="★ 2 groups of 5.", ell="Frame: “2 × 5 = ___.”", tier2="Count each row on a hand.", tell="“Each row is 5.”", watch="Writing 7. Response: “2 groups OF 5.”"),
    _gd(intro="In this problem we count jumps of 5.", steps=["Count the jumps: 4.", "5, 10, 15, 20."], tools=[NL(4)],
        point="★ Jumps of 5.", ell="Point to each jump.", tier2="Move a counter.", tell="“Count jumps, not marks.”", watch="Writing 5. Response: “Where do you land?”"),
    _gd(intro="In this problem we count in 5s on a track.", steps=["5, 10, 15.", "20, 25.", "Check: 30."], tools=[NL(6)],
        point="★ Count in 5s.", ell="Say the count aloud.", tier2="Use a hundred square with the 5s shaded.", tell="“Each box is 5 more.”",
        watch="Writing 16, 17. Response: “5 more each time.”"),
    _gd(intro="In this problem we find missing numbers.", steps=["11 × 5 = 55.", "35 is 7 fives.", "5 × 0 = 0.", "10 is 2 fives."], tools=[MC5],
        point="★★ Facts in any order; 0 groups is 0.", ell="Read = as “is the same as”.", tier2="Use the multiplication chart: read down the 5 column.",
        tell="“Look out: 5 × 0 means 5 groups of nothing.”", watch="Writing 5 for 5 × 0. Response: “0 groups of 5 is 0.”"),
    _gd(intro="In this problem we choose the times-table. Assessments ask it this way.", steps=["Look at the jumps: 0, 5, 10, 15.", "Each jump is 5.", "Circle c)."], tools=[NL(3)],
        point="★★ The size of the jump tells the table.", ell="Read each choice aloud.", tier2="Count each jump.", tell="“How big is each jump?”",
        watch="Circling 1 (one table?). Response: “Each jump is 5.”"),
    _gd(intro="In this problem we compare. Find each side.", steps=["4 × 5 + 2 × 5 = 20 + 10 = 30.", "6 × 5 = 30.", "Both are 30: circle =."], tools=[MC5],
        point="★★ 4 fives and 2 fives make 6 fives.", ell="Teach =: the same.", tier2="Draw the groups.", tell="“Find each side first.”",
        watch="Writing >. Response: “How many 5s on each side?”"),
    _gd(intro="In this problem we solve a money story in 2 steps.", steps=["Step 1: 4 × 5 = 20 dh.", "Step 2: 50 − 20 = 30 dh.", "Write: Jassim gets 30 dh change."],
        tools=[COINS(4), {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"]}], point="★★★ Multiply, then find the change.",
        ell="Teach “change”: money you get back.", tier2="Act it out with 5 dh coins and a 50 dh note.", tell="“2 steps. Write each step on the grid.”",
        watch="Stopping at 20. Response: “Jassim pays 50. What does Jassim get back?”", reveals="Two-step money problem. Skip if overloaded."),
    _gd(intro="In this problem we check Tiny. Is 5 × 7 = 30?", steps=["5 × 7 = 7 × 5: 7 jumps of 5.", "Count: 35.", "Circle No."], tools=[NL(7)],
        point="★★★ 5 × 7 = 35.", ell="Frame: “Tiny is wrong because ___.”", tier2="Count jumps on the line.", tell="“Count 7 jumps.”",
        watch="Agreeing. Response: “Count the jumps.”", reveals="Checks a fact. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find missing numbers.", steps=["10 × 5 = 50.", "15 is 3 fives."], tools=[NL(10), NL(3)],
        point="Facts in the 5 times-table.", reveals="50 and 3. Students who count in 1s need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow a 5s number line.", watch="Writing 15 for 10 × 5. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we count 5 dh coins.", steps=["5 coins of 5 dh.", "5 × 5 = 25."], tools=[COINS(5)],
        point="Money in 5s.", reveals="25. Uses × for money.", ell="Read aloud.", tier2="Read aloud; allow coins.", watch="Writing 10. Note it for tomorrow."),
]): p["guide"] = g

finish(L, "In this lesson we will use the 5 times-table. We count equal groups of 5.",
       [W(big("8 + 2 ="), "10", "8 + 2 = ___", "Add", "fluency", calc=True),
        W(f'How much money?<div class="vis">{coins_row(2, 10, r=26)}</div><p class="big">{BOX} dirhams</p>', "20 dirhams", "How much money? 2 coins of 10 dh.", "Money", "last term"),
        W(f'Circle the <b>greater</b> number.{choices([75, 57])}', "75", "Circle the greater number: 75 or 57.", "Compare", "last month"),
        W(f'How many?<div class="vis">{arr(2, 3, r=12, gap=32)}</div><p class="big">2 × 3 = {SBOX}</p>', "6", "2 rows of 3. 2 × 3 = ___", "Arrays", "last week")],
       "add, money, compare, arrays",
       "Read every box aloud. Let students point first. Help: a ten frame for 8 + 2; count the coins in 10s; compare the tens first; count the array row by row.",
       {})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd(support=s)


def EGt(g): return {"k": "equalgroups", "groups": g, "each": 5, "total": 5 * g}


def _five(n, extra=None, say=None):
    cnt = ", ".join(str(5 * i) for i in range(1, n + 1))
    return _s([f"Make {n} towers of 5 cubes.", f"Count the towers in 5s: {cnt}.", f"{n} groups of 5 = {5 * n}."],
              [f"Draw {n} rows of 5 dots.", f"Jump {n} times in 5s on a number line: {5 * n}."],
              say or f"“{n} groups of 5 is {5 * n}. {n} × 5 = {5 * n}.”", [EGt(n), NL(n)] + (extra or []))


_add("prereq", [_five(4, say="“Counting in 5s adds 5 each time: 15, then 20.”"), _five(2), _five(3, say="“5 + 5 + 5 is 3 groups of 5: 15.”")])
_add("ido", [_five(3, [{"k": "fingers", "n": 5}]), _five(7)])
_add("wedo", [_five(6, [COINS(6)], "“6 coins of 5 dh: 6 × 5 = 30 dirhams.”"), _five(4, [{"k": "array", "rows": 4, "cols": 5}]),
              _s(["Make 7 towers of 5 and 8 towers of 5.", "Stand them in 2 rows.", "8 towers is more: 7 × 5 < 5 × 8."], ["Draw 7 jumps and 8 jumps of 5.", "8 jumps go further."], "“Both are groups of 5. More groups make more.”",
                 [{"k": "compare", "a": 35, "b": 40}, NL(8)]),
              _s(["Make 9 towers of 5: 45.", "Count towers of 5 until you reach 40: 8 towers."], ["Jump in 5s to 45 and count the jumps: 9.", "Jump in 5s to 40: 8 jumps."], "“The missing number is how many 5s.”", [NL(9), EGt(8)])])
_add("youdo", [_five(2, [{"k": "array", "rows": 2, "cols": 5}]), _five(4), _five(6, [{"k": "hundred", "multiples": 5, "window": [1, 40]}]),
               _s(["Make towers of 5: 11 towers is 55.", "Count towers to 35: 7.", "0 towers: 0.", "Count towers to 10: 2."], ["Use a number line in 5s to 60.", "Count the jumps for each one."], "“5 × 0 is 5 groups of nothing: 0.”", [MC5, NL(11)]),
               _s(["Put a counter on 0, jump it to 5, 10, 15.", "Each jump is 5 cubes long."], ["Look at the gap between the numbers: 5."], "“The jump size tells the times-table.”", [NL(3)]),
               _s(["Make 4 towers of 5 and 2 towers of 5: 6 towers.", "Make 6 towers of 5.", "Both are 30: equal."], ["Draw 4 jumps of 5, then 2 more: 6 jumps."], "“4 fives and 2 fives make 6 fives.”", [EGt(6), NL(6)]),
               _s(["Put out 4 coins of 5 dh: 20 dh.", "Start with a 50 dh note. Take 20 dh away.", "30 dh is left: the change."], ["Draw a bar of 50 split into 20 and ?.", "50 − 20 = 30."], "“First find what Jassim pays for, then what comes back.”",
                  [COINS(4), {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "answer": 30}]),
               _five(7, say="“5 × 7 is 7 groups of 5: 35, not 30.”")])
_add("exit", [_five(10, [NL(3)], "“10 groups of 5 is 50. 15 is 3 groups of 5.”"), _five(5, [COINS(5)], "“5 coins of 5 dh: 25 dirhams.”")])

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 2.", steps=["Show 8 on a ten frame.", "Add 2.", "The frame is full: 10."], point="8 and 2 is a bond to 10.",
        ell="Frame: “8 and 2 make ___.”", tier2="Ten frame and counters.", watch="Writing 9. Response: “Add 2, not 1.”",
        tools=[{"k": "tenframe", "count": 10}], support=_s(["Put 8 counters on a ten frame.", "Add 2: it is full, 10."], ["Draw a ten frame with 8 dots. Fill the 2 empty boxes."], "“8 and 2 fill the ten frame.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we count 10 dh coins.", steps=["Each coin is 10 dh.", "10, 20.", "Write 20."], point="Equal coins: count in 10s.",
        ell="Frame: “There are ___ dirhams.”", tier2="Play coins.", watch="Writing 2. Response: “Each coin is 10.”",
        tools=[{"k": "coins", "coins": [10, 10]}], support=_s(["Put out 2 coins of 10 dh.", "Touch each: 10, 20."], ["Jump 2 times in 10s on a number line."], "“2 coins of 10 dh is 20 dirhams.”", [{"k": "coins", "coins": [10, 10]}])),
    _gd(intro="In this box we find the greater number.", steps=["Look at the tens.", "75 has 7 tens; 57 has 5 tens.", "Circle 75."], point="More tens means a greater number.",
        ell="Frame: “75 is greater than 57.”", tier2="Build both with rods and cubes.", watch="Circling 57. Response: “Look at the tens first.”",
        tools=[{"k": "compare", "a": 75, "b": 57}], support=_s(["Build 75 and 57 with ten rods and cubes.", "Compare the rods: 7 and 5."], ["Mark 57 and 75 on a number line 0 to 100."], "“7 tens is more than 5 tens.”",
                                                                                   [{"k": "compare", "a": 75, "b": 57}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [57, 75]}])),
    _gd(intro="In this box we count an array.", steps=["2 rows of 3.", "Count each row: 3, 6.", "2 × 3 = 6."], point="An array shows equal rows: 2 rows of 3 is 6.",
        ell="Frame: “2 rows of 3 is ___.”", tier2="Put counters on the array.", watch="Writing 5 (2 + 3). Response: “2 rows, 3 in each row.”",
        tools=[{"k": "array", "rows": 2, "cols": 3}], support=_s(["Put out 2 rows of 3 counters.", "Count row by row: 3, 6."], ["Draw 2 rows of 3 dots.", "Ring each row."], "“2 rows of 3 is 6.”", [{"k": "array", "rows": 2, "cols": 3}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Times tables are Grade 3 (3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 + 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['10 dh', '20 dh', '30 dh'], answer='20 dh', correct_when='Points to or taps 20 dh: 20 dirhams', tool={'k': 'coins', 'coins': [10, 10]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[75, 57], answer=75, correct_when='Points to or taps 75: 75', tool={'k': 'compare', 'a': 75, 'b': 57}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'array', 'rows': 2, 'cols': 3}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 20], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 15, 20], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'numberline', 'from': 0, 'to': 15, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '3 groups of 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '3 × 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15, 3, 5 and 15 (or holds up the cards): 15 · 3 × 5 = 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='7 × 5 = ___', correct_when='Says 10, 20, 30 · 7 × 5 = 35 (or holds up the cards): 10, 20, 30 · 7 × 5 = 35', tool={'k': 'numberline', 'from': 0, 'to': 35, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '6 × 5 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '___ dirhams.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 30 and 30 (or holds up the cards): 30 · 30 dirhams', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
        dict(mode='build', prompt='Use counters in equal groups to show 4 × 5.', correct_when='Builds it: 4 groups of 5 (or 4 rows of 5). 20.', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: < (7 fives is less than 8 fives)', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ = 9 × 5.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': '40 = 5 × ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 45 and 8 (or holds up the cards): 45 · 8', tool={'k': 'numberline', 'from': 0, 'to': 45, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'array', 'rows': 2, 'cols': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 20 and 25 (or holds up the cards): 20, 25', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ = 11 × 5.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}, {'prompt': '35 = ___ × 5.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': '5 × 0 = ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': '10 = 5 × ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 55, 7, 0 and 2 (or holds up the cards): 55 · 7 · 0 · 2', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['1 times-table', '2 times-table', '5 times-table'], answer='5 times-table', correct_when='Points to or taps 5 times-table: c) 5 times-table: the jumps are 5', tool={'k': 'numberline', 'from': 0, 'to': 15, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: = (both are 30)', tool={'k': 'multchart', 'col': 5, 'upTo': 12}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh. 4 × 5 = 20, 50 − 20 = 30.', tool={'k': 'coins', 'coins': [5, 5, 5, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 7 jumps of 5: 35.', tool={'k': 'numberline', 'from': 0, 'to': 35, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 × 5 = ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '___ × 5 = 15.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 50 and 3 (or holds up the cards): 50 · 3', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 5 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25 (25 dirhams)', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5]}),
    ],
})
