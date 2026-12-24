"""G1 · Multiplication sentences (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 5 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL: plates and boxes of counters, pairs of shoes in rings, and two pictures to compare
2 × 5 and 5 × 2. WRM says "lots of"; our fixed word is "groups of"."""
import svg
from lessons import BOX, coins_svg, _gd
from defs._yb02 import eq, eqs, calc, picks, W, guides, plates, pairs_of, DRAW, RED, GRN, YEL

SENT = eq("{B} groups of {B} = {B}") + eq("{B} × {B} = {B}")
MULT = eq("{B} × {B} = {B}")

L = dict(
    id="G1_Multiplication_sentences", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "array", "objects"],
    grade="Grade 1",
    title="Multiplication sentences",
    ican="I can write a multiplication sentence for equal groups and find the total.",
    ccss="3.OA.A.1",
    wrm="WRM Year 2 · Spring Block 2 · Step 5",
    warm_domains=["Add", "Place value", "Money", "Subtract"],
    warm=[],
    prereq=[
        dict(q='Write 3 + 3 + 3 + 3 with ×.' + eq("{S} × {S}"), a="4 × 3", slide="Write 3 + 3 + 3 + 3 with ×: ___ × ___"),
        dict(q=f'Circle what × means.{picks("groups of", "take away")}', a="groups of", slide="Circle what × means: groups of or take away."),
        dict(q=f'Count the groups. Count in each group.<div class="vis">{plates(3, 4, r=9)}</div>' + eq("{S} groups") + eq("{S} in each"),
             a="3 groups of 4", slide="Count the groups. Count in each group."),
    ],
    intro=dict(
        vocab=[("groups of", "equal groups: the same in each"), ("multiply", "× means groups of"), ("total", "how many in all")],
        svg=plates(5, 3, r=14),
        rule="5 groups of 3 = 15. We write 5 × 3 = 15. Groups first, then how many in each, then the total.",
        stem="___ groups of ___ = ___. ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Complete the sentences.", svg=plates(5, 3, r=15), work=SENT, a="5 groups of 3 = 15 · 5 × 3 = 15",
             notes="DO: Touch each plate: 'One group, two ... five. 3 on each.' Count in 3s for the total: 3, 6, 9, 12, 15. SAY: '5 groups of 3 = 15. We write 5 × 3 = 15.'"),
        dict(prompt="Count the shoes. Complete the sentences.", svg=pairs_of(6, kind="shoe", s=1.15), work=SENT,
             a="6 groups of 2 = 12 · 6 × 2 = 12",
             notes="THINK ALOUD: 'A pair is 2 shoes. 6 pairs. Count in 2s: 2, 4, 6, 8, 10, 12. 6 groups of 2 = 12, so 6 × 2 = 12.'"),
    ],
    wedo=[
        dict(prompt="Count the eggs. Complete the sentences.", svg=plates(2, 6, r=14, shape="box", color=YEL), work=SENT,
             a="2 groups of 6 = 12 · 2 × 6 = 12",
             notes="ASK: 'How many boxes? How many in each box?' Partners count on: 6, 12. Choral: '2 groups of 6 = 12.'"),
        dict(prompt="Draw 4 groups of 5. Then find the total.", work=DRAW + eq("4 × 5 = {B}"), a="4 circles with 5 dots · 20",
             notes="DO: Draw 4 circles first. Then 5 dots in each. Count in 5s: 5, 10, 15, 20."),
        dict(prompt="Complete. Explain what is the same.", svg=svg.stack(plates(2, 5, r=16, color=RED), plates(5, 2, r=16, color=GRN), gap=26),
             work=eq("2 × 5 = {B}") + eq("5 × 2 = {B}"), a="10 · 10. Same numbers, the other way around. Same total.",
             notes="ASK: 'Top: how many groups? Bottom: how many groups?' Both make 10. SAY: '2 × 5 and 5 × 2 have the same total.'"),
        dict(prompt="Write the multiplication.", svg=plates(9, 1, r=20, per_row=3), work=MULT, a="9 × 1 = 9 (3 × 3 = 9 is right too: 3 rows of 3)",
             notes="ASK: 'How many in each group? Just 1.' SAY: '9 groups of 1 is 9.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the multiplication.", svg=plates(4, 3, r=15, color=GRN), work=MULT, a="4 × 3 = 12"),
        dict(stars=1, prompt="Write the multiplication.", svg=plates(6, 5, r=12, per_row=6, color=RED), work=MULT, a="6 × 5 = 30"),
        dict(stars=1, prompt="Draw 2 groups of 4. Then find the total.", work=DRAW + eq("2 × 4 = {B}"), a="8"),
        dict(stars=2, prompt="Count the shoes. Write the multiplication.", svg=pairs_of(5, kind="shoe", s=1.15), work=MULT,
             a="5 × 2 = 10"),
        dict(stars=2, prompt="Complete.", work=eq("3 groups of 5 = {B}") + eq("3 × 5 = {B}"), a="15 · 15"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=eq("2 × 3 {B} 3 × 2"), a="= (both are 6)"),
        dict(stars=3, prompt="The answer is 10. Write 2 multiplications.", work=eqs("{S} × {S} = 10", "{S} × {S} = 10"),
             a="2 × 5, 5 × 2, 1 × 10 or 10 × 1"),
        dict(stars=3, prompt="The answer is 15. Write a multiplication.", work=eq("{S} × {S} = 15"), a="3 × 5, 5 × 3, 1 × 15 or 15 × 1"),
    ],
    exit=[
        dict(wide=False, prompt="Write the multiplication.", svg=plates(5, 4, r=11), work=MULT, a="5 × 4 = 20"),
        dict(wide=False, prompt="The answer is 12. Write a multiplication.", work=eq("{B} × {B} = 12"), a="2 × 6, 6 × 2, 3 × 4, 4 × 3, 1 × 12 or 12 × 1"),
    ],
)
for _k, _i in (("ido", 0), ("ido", 1), ("wedo", 0), ("youdo", 0), ("youdo", 1), ("youdo", 3), ("youdo", 4), ("youdo", 6), ("youdo", 7)):
    L[_k][_i]["wide"] = True

L["student_intro"] = "In this lesson we will write multiplication sentences and find the total."

L["warm4"] = [
    W(calc("7 + 7"), "14", "7 + 7 = ___", "Add", "fluency", calc=True),
    W('Write the number of tens.' + eq("60 = {B} tens"), "6", "60 = ___ tens", "Place value", "last month"),
    W(f'Circle the coin worth the <b>most</b>.{coins_svg([[5], [25], [10]], sep=50, grade="Grade 1")}', "25 dh",
      "Circle the coin worth the most: 5 dh, 25 dh, 10 dh.", "Money", "last term"),
    W(calc("15 − 5"), "10", "15 − 5 = ___", "Subtract", "last week", calc=True),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 5 · Multiplication sentences"
L["guide_url"] = "https://drive.google.com/file/d/1AB8gvEK7-qUX-6IqqV43MSrQvET47BG1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiplication sentence tells the equal groups and the total: “5 groups of 3 = 15”, so 5 × 3 = 15.</p>
<div class="dnm"><b>Do not miss:</b> finish with the total. In 5 × 3, the 5 is the groups and the 3 is in each group.</div>
<h4>Key model</h4><p>Equal groups picture, then “___ groups of ___ = ___”, then ___ × ___ = ___.</p>
<h4>Avoid</h4><p>“Lots of” (say “groups of”). Times-table drills and division. Marking 2 × 5 wrong for 5 × 2: same total.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Repeated addition to ×: 4 × 3.</li><li>× means groups of.</li><li>See groups and how many in each.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read × as “groups of” (yesterday), stay there: label × with “groups of” beside a picture.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>groups of</b> = equal groups</li><li><b>multiply</b> (×) = groups of</li><li><b>total</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups? How many in each group?”</li><li>“Write the groups first, then in each, then the total.”</li><li>“What is the same? What is different?”</li></ul>
<h4>Routine</h4><p>Read it, say “groups of”, write ×, find the total.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 plates of 3: say it, write it, count in 3s for the total.</li><li>6 pairs of shoes: 6 × 2 = 12.</li></ol>
<h4>Watch for</h4><ul><li><b>Stops before the total:</b> “Now how many in all?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the groups, B says how many in each; together say the total.</p>
<h4>Watch for</h4><ul><li><b>Writes + for ×:</b> “× means groups of. Point to the groups.”</li><li><b>Thinks 2 × 5 and 5 × 2 have different totals:</b> count both pictures.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: picture, “groups of”, × sentence, total. Leave the ★★★ “many ways” problems until one sentence and total are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 × 4 = 20 from 5 plates of 4. Shows: picture to × and total.</li><li>A × for 12. Shows: finds a × for a total.</li></ul>
<h4>Show call</h4><p>Show 2 + 2 + 2, 2 × 3, 3 × 2 and 3 + 3. “True or false: they all make 6?” (True.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ groups of ___ = ___. ___ × ___ = ___.”</p><h4>Support</h4><p>Counters, plates and cups.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, real coins and a hundred square.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: groups of, multiply, total.",
    point="A × sentence says how many groups, how many in each, and the total: 5 groups of 3 is 15, so 5 × 3 = 15.",
    ell="Pre-teach 3 words with plates. Hold up 5 plates and chorus “5 groups of 3”.",
    student="“___ groups of ___ = ___. ___ × ___ = ___.” Rehearse: choral, partner, on your own.",
    tier2="Find the × sentence first, then the total: one step at a time. Start with 2 groups of 3.")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
guides(L, "prereq", [
    _gd(intro="In this problem we change an addition into ×.", steps=["Count the 3s: 4.", "4 groups of 3.", "Write 4 × 3."],
        tools=[EG(4, 3)], point="Repeated addition to × (yesterday).", say="“How many 3s?”", ell="Touch each 3 and count.",
        tier2="Build 4 groups of 3.", watch="Writing 3 × 3. Response: “Count the 3s again.”",
        stuck="Gate: if × is not read as “groups of”, rehearse with plates first."),
    _gd(intro="In this problem we say what × means.", steps=["Read ×.", "× means groups of.", "Circle “groups of”."],
        tools=[EG(2, 3)], point="Read ×.", say="“× means groups of, or times.”", ell="Chorus: “groups of”.",
        tier2="Point to a picture of plates.", watch="Circling take away. Response: “Take away is −.”"),
    _gd(intro="In this problem we count groups and how many in each.", steps=["Count the plates: 3.", "Count one plate: 4."],
        tools=[EG(3, 4)], point="See equal groups.", say="“How many plates? How many on each?”", ell="Frame: “___ groups of ___.”",
        tier2="Use real plates.", watch="Writing 12 groups. Response: “Count the plates, not the counters.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we write a sentence for 5 groups of 3.",
        steps=["Count the plates: 5 groups.", "3 on each plate.", "Count in 3s: 3, 6, 9, 12, 15.", "Write 5 groups of 3 = 15 and 5 × 3 = 15."],
        tools=[EG(5, 3)], point="The × sentence tells the groups, how many in each, and the total.", say="“5 groups of 3 = 15.”",
        student="“There are 5 groups of 3. 5 × 3 = 15.”", ell="Point to each plate as you say “group”.", tier2="Use real plates and counters.",
        watch="Writing 5 × 3 with no total. Response: “Now how many in all?”"),
    _gd(intro="In this problem we count shoes in pairs.",
        steps=["A pair is 2 shoes.", "Count the pairs: 6.", "Count in 2s: 2, 4 ... 12.", "Write 6 × 2 = 12."],
        tools=[EG(6, 2), {"k": "objects", "kind": "sock", "n": 12}], point="A pair is a group of 2, so 6 pairs of shoes is 6 groups of 2: 6 × 2.", say="“6 pairs: 6 groups of 2.”",
        student="“6 groups of 2 = 12.”", ell="Teach “pair” with real shoes.", tier2="Count in 2s on a number line.",
        watch="Writing 2 × 6 = 12. Response: “Also 12. Today: groups first. How many pairs?”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem each box is a group.", steps=["Count the boxes: 2.", "6 eggs in each.", "Count on: 6, 12.", "Write 2 × 6 = 12."],
        tools=[EG(2, 6)], point="Each box is 1 group of 6, so 2 boxes is 2 × 6.", say="“How many boxes? How many in each box?”", student="“2 groups of 6 = 12.”",
        ell="Frame: “___ groups of ___ = ___.”", tier2="Count each egg to check.", watch="Writing 6 groups. Response: “Count the boxes.”"),
    _gd(intro="In this problem we draw 4 groups of 5.", steps=["Draw 4 circles.", "Draw 5 dots in each.", "Count in 5s: 5, 10, 15, 20."],
        tools=[EG(4, 5)], point="4 × 5 means 4 groups of 5: drawing the groups shows the total, 20.", say="“Circles first, then dots.”", student="“4 groups of 5 = 20.”",
        ell="Teach “draw” with gestures.", tier2="Draw the circles for them.", watch="Drawing 5 groups of 4. Response: “How many groups? 4.”"),
    _gd(intro="In this problem we compare 2 × 5 and 5 × 2.", steps=["Top: 2 groups of 5 = 10.", "Bottom: 5 groups of 2 = 10.", "Same total."],
        tools=[{"k": "array", "rows": 2, "cols": 5, "showTotal": True}], point="Swap the numbers, the total stays the same.",
        say="“What is the same? What is different?”", student="“They have the same numbers, the other way around.”",
        ell="Frame: “The same: ___. Different: ___.”", tier2="Build both with counters and count.", watch="Thinking the totals differ. Response: “Count both pictures.”"),
    _gd(intro="In this problem each group has 1.", steps=["Count the groups: 9.", "1 in each.", "Write 9 × 1 = 9."],
        tools=[EG(9, 1)], point="Groups of 1: the total is the number of groups.", say="“9 groups of 1.”", student="“9 × 1 = 9.”",
        ell="Choral count the plates.", tier2="Touch each plate.", watch="Writing 10. Response: “Count the plates again.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we write the multiplication for 4 groups of 3.", steps=["1. Count the plates: the groups.", "2. Count one plate.", "3. Count in 3s for the total.", "4. Write 4 × 3 = 12."],
        tools=[EG(4, 3)], point="The first number is the groups, the second is how many in each, the answer is the total.", tell="“Do not forget the total.”", ell="Frame: “___ groups of ___ = ___.”",
        tier2="Say “4 groups of 3” first, then write.", watch="Writing 3 × 4. Response: “How many plates? That number first.”"),
    _gd(intro="In this problem we write the multiplication for 6 groups of 5.", steps=["1. Count the plates: 6.", "2. 5 on each.", "3. Count in 5s: 5 ... 30.", "4. Write 6 × 5 = 30."],
        tools=[EG(6, 5)], point="Each plate has 5, so count in 5s once for each group to find the total.", tell="“Count in 5s, not 1s.”", ell="Clap on each count.",
        tier2="Use a hundred square for 5s.", watch="Writing 25. Response: “Touch each plate as you count.”"),
    _gd(intro="In this problem we draw 2 groups of 4.", steps=["1. Draw 2 circles.", "2. Draw 4 dots in each.", "3. Count the total."],
        tools=[EG(2, 4)], point="Draw a picture for ×.", tell="“Circles first.”", ell="Frame: “I drew 2 groups of 4.”",
        tier2="Draw the circles for them.", watch="Drawing 4 groups of 2. Response: “2 circles, 4 in each.”"),
    _gd(intro="In this problem we count shoes in pairs.", steps=["1. Count the pairs.", "2. 2 shoes in each.", "3. Count in 2s."],
        tools=[EG(5, 2)], point="★★ Each pair is a group of 2, so 5 pairs is 5 × 2 = 10.", tell="“A pair is 2.”", ell="Frame: “5 groups of 2.”",
        tier2="Count in 2s on a number line.", watch="Writing 5. Response: “5 pairs. How many shoes?”"),
    _gd(intro="In this problem there is no picture.", steps=["1. 3 groups of 5.", "2. Count in 5s: 5, 10, 15.", "3. Write 15 twice."],
        tools=[EG(3, 5)], point="★★ “3 groups of 5” and “3 × 5” say the same thing, so they have the same total.", tell="“Draw a picture if it helps.”", ell="Read “groups of” and “×” the same way.",
        tier2="Draw 3 circles with 5 dots.", watch="Writing 8 (3 + 5). Response: “3 groups OF 5.”"),
    _gd(intro="In this problem we compare 2 × 3 and 3 × 2.", steps=["1. 2 × 3 = 6.", "2. 3 × 2 = 6.", "3. Write =."],
        tools=[{"k": "array", "rows": 2, "cols": 3, "showTotal": True}], point="★★ 2 groups of 3 and 3 groups of 2 both make 6, so 2 × 3 = 3 × 2.", tell="“Find each total first.”",
        ell="Frame: “2 × 3 is equal to 3 × 2.”", tier2="Build both with counters.", watch="Writing < or >. Response: “Find each total.”"),
    _gd(intro="In this problem we find multiplications for 10.", steps=["1. Take 10 counters.", "2. Make equal groups.", "3. Write two sentences."],
        tools=[{"k": "counters", "n": 10}], point="★★★ Many × sentences make one total.", tell="“Every group must be the same size.”",
        ell="Frame: “___ groups of ___ = 10.”", tier2="Try groups of 2 first.", watch="Writing 5 × 5. Response: “Count it: 25.”",
        reveals="Sees a total in many ways. Skip if overloaded."),
    _gd(intro="In this problem we find a multiplication for 15.", steps=["1. Take 15 counters.", "2. Try groups of 3, then 5.", "3. Write a sentence."],
        tools=[{"k": "counters", "n": 15}], point="★★★ 15 makes equal groups of 3 or 5 (and 1 or 15), so 3 × 5 and 5 × 3 both work.", tell="“Try groups of 2: is any left over?”",
        ell="Frame: “___ groups of ___ = 15.”", tier2="Try groups of 5.", watch="Writing 7 × 2. Response: “7 groups of 2 is 14.”",
        reveals="Tests groups systematically. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we write the multiplication for 5 groups of 4.", steps=["Count the plates: 5 groups.", "Count one plate: 4 in each.", "Count in 4s: 4, 8, 12, 16, 20.", "5 × 4 = 20."],
        point="The plates show 5 equal groups of 4, so the × sentence is 5 × 4 and the total is 20.", reveals="Students who stop at 5 × 4 need to find the total.", ell="Read aloud.", tier2="Read aloud.",
        watch="Writing 4 × 5 or no total. Note it."),
    _gd(intro="In this problem we find a multiplication for 12.", steps=["Make equal groups of 12.", "Write it."],
        point="12 can be shared into equal groups in many ways, so any × with a total of 12 is right.", reveals="Any of 2 × 6, 3 × 4, 4 × 3, 6 × 2, 1 × 12.", ell="Read aloud.", tier2="Allow counters.",
        watch="Writing 6 + 6. Note it for tomorrow."),
])


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, pre-loaded tools, warm-up guides ----------
import re as _re  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _nl(g, e):
    t = g * e
    return {"k": "numberline", "from": 0, "to": t, "step": 1 if t <= 20 else (2 if t <= 30 else 5), "labels": "all" if t <= 20 else [e * i for i in range(g + 1)],
            "jumps": [[e * i, e * (i + 1), f"+{e}"] for i in range(g)]}


def _eg(g, e, thing="counters"):
    t = g * e
    return dict(concrete=[f"Put out {g} plates.", f"Put {e} {thing} on each plate.", f"Count in {e}s, one plate at a time: {', '.join(str(e * i) for i in range(1, g + 1))}.",
                          f"Say it: {g} groups of {e} = {t}. Write {g} × {e} = {t}."],
                visual=[f"Draw {g} circles with {e} dots in each.", f"Jump {g} jumps of {e} on a number line to {t}."],
                say=f"“{g} groups of {e}. The first number is the groups, the second is in each group.”",
                tools=[EG(g, e), _nl(g, e)])


_sup(L["prereq"][0], **_eg(4, 3) | dict(concrete=["Make 4 towers of 3 cubes, one for each 3.", "Count the towers: 4 groups.", "3 in each: 4 × 3."]))
_sup(L["prereq"][1], concrete=["Put out 2 plates with 3 counters each.", "Say “2 groups of 3”.", "Write 2 × 3 under the plates: × says groups of."],
     visual=["Draw 2 circles with 3 dots.", "Write “groups of” and × under them."], say="“× means groups of. We are not taking any away.”", tools=[EG(2, 3)])
_sup(L["prereq"][2], **_eg(3, 4))
_sup(L["ido"][0], **_eg(5, 3))
_sup(L["ido"][1], **_eg(6, 2, "shoes") | dict(concrete=["Put out 6 pairs of real shoes (or socks).", "Point to each pair: 1 group of 2.", "Count in 2s: 2, 4, 6, 8, 10, 12."]))
_sup(L["wedo"][0], **_eg(2, 6, "eggs") | dict(concrete=["Use 2 egg boxes (or cups).", "Put 6 cubes in each box.", "Count on: 6, 12. 2 × 6 = 12."]))
_sup(L["wedo"][1], **_eg(4, 5, "cubes"))
_sup(L["wedo"][2], concrete=["Make 2 towers of 5 cubes: 10.", "Break them into towers of 2: 5 towers.", "Count both ways: 10 and 10."],
     visual=["Draw 2 rows of 5 dots: an array.", "Turn the page: 5 rows of 2.", "Count both: 10."], say="“Same counters, new groups. 2 × 5 and 5 × 2 both make 10.”",
     tools=[{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "array", "rows": 5, "cols": 2, "showTotal": True}, EG(2, 5), EG(5, 2)])
_sup(L["wedo"][3], **_eg(9, 1) | dict(say="“9 groups of 1 is 9. The total is the number of groups.”"))
_sup(L["youdo"][0], **_eg(4, 3))
_sup(L["youdo"][1], **_eg(6, 5))
_sup(L["youdo"][2], **_eg(2, 4))
_sup(L["youdo"][3], **_eg(5, 2, "shoes"))
_sup(L["youdo"][4], **_eg(3, 5))
_sup(L["youdo"][5], concrete=["Make 2 towers of 3 cubes: 6.", "Make 3 towers of 2 cubes: 6.", "Same total: write =."],
     visual=["Draw a 2 by 3 array.", "Turn it: 3 by 2. Same dots: 6."], say="“Both make 6, so they are equal.”",
     tools=[{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "compare", "a": 6, "b": 6}])
_settools(L["youdo"][6], [{"k": "counters", "n": 10}, EG(2, 5), EG(5, 2)])
_sup(L["youdo"][6], concrete=["Take 10 counters.", "Make groups of 2: 5 groups. Make groups of 5: 2 groups.", "Write 5 × 2 = 10 and 2 × 5 = 10."],
     visual=["Draw 10 dots in a 2 by 5 array.", "Ring the rows, then the columns."], say="“10 can make equal groups in more than one way.”",
     tools=[{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, EG(2, 5), EG(5, 2)])
_settools(L["youdo"][7], [{"k": "counters", "n": 15}, EG(3, 5), EG(5, 3)])
_sup(L["youdo"][7], concrete=["Take 15 counters.", "Make groups of 5: 3 groups.", "Write 3 × 5 = 15."],
     visual=["Draw 15 dots in a 3 by 5 array.", "Ring each row of 5: 3 rows."], say="“Groups of 5 work: none left over.”",
     tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, EG(3, 5)])
_settools(L["exit"][0], [EG(5, 4)])
_sup(L["exit"][0], **_eg(5, 4))
_settools(L["exit"][1], [{"k": "counters", "n": 12}, EG(2, 6), EG(3, 4)])
_sup(L["exit"][1], concrete=["Take 12 counters.", "Make groups of 2, then 3, then 4, then 6.", "Pick one: 3 groups of 4 = 12."],
     visual=["Draw 12 dots in a 3 by 4 array.", "Ring each row of 4: 3 × 4 = 12."], say="“Every group must be the same size.”",
     tools=[{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, EG(3, 4), EG(2, 6)])

L["warm4_guides"] = [
    _gd(intro="In this box we add the double 7 + 7.", steps=["Show 7 and 7.", "7 + 3 makes 10.", "4 more: 14."], point="Double 7: 7 + 3 makes 10, and 4 more is 14.",
        ell="Frame: “7 + 7 = ___.”", tier2="Use two ten frames.", watch="Writing 77 or 15. Response: “7 and 7 more. Fill the frame first.”",
        tools=[{"k": "tenframe", "count": 7, "count2": 7}],
        support=dict(concrete=["Put 7 counters on each ten frame.", "Move 3 to fill the first frame.", "10 and 4 is 14."], visual=["Draw 2 ten frames with 7 dots.", "Ring 10. Count 4 more."],
                     say="“Double 7 is 14.”", tools=[{"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 10, "+3"], [10, 14, "+4"]]}])),
    _gd(intro="In this box we find the tens in 60.", steps=["60 is 6 tens.", "Count in 10s: 10, 20 ... 60.", "Write 6."], point="Each ten rod is 10, so 60 is 6 rods.",
        ell="Frame: “60 = ___ tens.”", tier2="Use 6 rods.", watch="Writing 60 or 0. Response: “How many rods?”",
        tools=[{"k": "bundles", "tens": 6, "ones": 0}],
        support=dict(concrete=["Count out 6 ten rods.", "Count in 10s: 10, 20, 30, 40, 50, 60.", "6 rods: 6 tens."], visual=["Draw 6 sticks.", "Write 10 under each: 6 tens."],
                     say="“60 is 6 tens and 0 ones.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[10 * i, 10 * i + 10, "+10"] for i in range(6)]}])),
    _gd(intro="In this box we find the coin worth the most.", steps=["Read each coin: 5, 25, 10.", "25 is the biggest number.", "Circle 25 dh."], point="The number on a coin is its value, not its size.",
        ell="Frame: “___ dh is worth the most.”", tier2="Use coin cards.", watch="Circling the biggest circle. Response: “Read the number on it.”",
        tools=[{"k": "coins", "coins": [5, 25, 10]}],
        support=dict(concrete=["Use coin cards 5 dh, 25 dh, 10 dh.", "Swap each for cubes: 5, 25, 10.", "The longest tower is 25."], visual=["Mark 5, 10 and 25 on a number line 0 to 30.", "25 is furthest right: the most."],
                     say="“25 dirhams is worth more than 10 or 5.”", tools=[{"k": "coins", "coins": [5, 25, 10]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [5, 10, 25]}])),
    _gd(intro="In this box we take 5 away from 15.", steps=["15 is 10 and 5.", "Take away the 5.", "10 is left."], point="15 is 10 and 5, so taking away 5 leaves 10.",
        ell="Frame: “15 − 5 = ___.”", tier2="Use two ten frames.", watch="Writing 20 (adding). Response: “− means take away.”",
        tools=[{"k": "tenframe", "count": 15}],
        support=dict(concrete=["Put 15 counters on two ten frames.", "Take away the 5 in the second frame.", "One full frame is left: 10."], visual=["Draw a number line 0 to 15.", "Jump back 5 from 15: 10."],
                     say="“Take away the 5 ones. 10 is left.”", tools=[{"k": "tenframe", "count": 15}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[15, 10, "−5"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Multiplication sentences are Grade 3 (3.OA.A.1)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [5, 25, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 15}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 × 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['groups of', 'take away'], answer='groups of', correct_when='Points to or taps groups of: groups of', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 groups of 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of ... = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 groups of ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '5 groups of 3 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '5 × 3 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 5 groups of 3 = 15 · 5 × 3 = 15 (or holds up the cards): 5 groups of 3 = 15 · 5 × 3 = 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of ... = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 groups of ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '6 groups of 2 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 × ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '6 × 2 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 6 groups of 2 = 12 · 6 × 2 = 12 (or holds up the cards): 6 groups of 2 = 12 · 6 × 2 = 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of ... = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 groups of ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '2 groups of 6 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 × ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '2 × 6 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 2 groups of 6 = 12 · 2 × 6 = 12 (or holds up the cards): 2 groups of 6 = 12 · 2 × 6 = 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='build', prompt='Use counters in equal groups to show 4 groups of 5.', correct_when='Builds it: 4 circles with 5 dots · 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 × 5 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '5 × 2 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 10 and 10 (or holds up the cards): 10 · 10. Same numbers, the other way around. Same total.', tool={'k': 'array', 'rows': 2, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '9 × ___ = ...', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '9 × 1 = ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 9, 1 and 9 (or holds up the cards): 9 × 1 = 9', tool={'k': 'equalgroups', 'groups': 9, 'each': 1, 'total': 9}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '4 × 3 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 4, 3 and 12 (or holds up the cards): 4 × 3 = 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 × ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '6 × 5 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 6, 5 and 30 (or holds up the cards): 6 × 5 = 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': 30}),
        dict(mode='build', prompt='Use counters in equal groups to show 2 groups of 4.', correct_when='Builds it: 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '5 × 2 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 5, 2 and 10 (or holds up the cards): 5 × 2 = 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '3 groups of 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '3 × 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 15 and 15 (or holds up the cards): 15 · 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: = (both are 6)', tool={'k': 'array', 'rows': 2, 'cols': 3, 'showTotal': True}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × ___ = 10, ___ × ___ = 10', correct_when='Says 2 × 5, 5 × 2, 1 × 10 or 10 × 1 (or holds up the cards): 2 × 5, 5 × 2, 1 × 10 or 10 × 1', tool={'k': 'counters', 'n': 10}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × ___ = 15', correct_when='Says 3 × 5, 5 × 3, 1 × 15 or 15 × 1 (or holds up the cards): 3 × 5, 5 × 3, 1 × 15 or 15 × 1', tool={'k': 'counters', 'n': 15}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × ___ = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '5 × 4 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 5, 4 and 20 (or holds up the cards): 5 × 4 = 20', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': 20}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × ___ = 12', correct_when='Says 2 × 6, 6 × 2, 3 × 4, 4 × 3, 1 × 12 or 12 × 1 (or holds up the cards): 2 × 6, 6 × 2, 3 × 4, 4 × 3, 1 × 12 ...', tool={'k': 'counters', 'n': 12}),
    ],
})
