"""G1 · Introduce the multiplication symbol (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 4 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL: plates and boxes of counters in dice patterns (each plate is one group).
Fixed math words: "equal groups", "groups of" and "times" (never "lots of")."""
import svg
from lessons import _gd
from defs._yb02 import eq, calc, picks, W, guides, plates, groups_frames, DRAW, RED, GRN, YEL

L = dict(
    id="G1_Introduce_the_multiplication_symbol", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "array", "numberline"],
    grade="Grade 1",
    title="Introduce the multiplication symbol",
    ican="I can write equal groups as an addition and as a multiplication with ×.",
    ccss="3.OA.A.1",
    wrm="WRM Year 2 · Spring Block 2 · Step 4",
    warm_domains=["Subtract", "Add", "Place value", "Shapes"],
    warm=[],
    prereq=[
        dict(q='Count in 5s.' + eq("5, 10, 15, {S}"), a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=f'Count the groups. Count in each group.<div class="vis">{plates(3, 2, r=10)}</div>' + eq("{S} groups") + eq("{S} in each"),
             a="3 groups of 2", slide="Count the groups. Count in each group."),
        dict(q="Add the 2s." + eq("2 + 2 + 2 = {B}"), a="6", slide="Add the 2s: 2 + 2 + 2 = ___"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("repeated addition", "add the same number again"), ("multiply", "× means groups of, times")],
        svg=plates(4, 3, r=14),
        rule="4 equal groups of 3: 3 + 3 + 3 + 3 = 12. We can write 4 × 3 = 12. The 4 is the groups. The 3 is in each group.",
        stem="___ groups of ___ is ___ + ___ + ___. It is ___ × ___.",
    ),
    ido=[
        dict(prompt="Complete the sentences.", svg=plates(4, 3, r=15),
             work=eq("There are {B} equal groups of {B}.") + eq("3 + 3 + 3 + 3 = {B}") + eq("{B} × {B} = {B}"),
             a="4 groups of 3 · 12 · 4 × 3 = 12",
             notes="DO: Touch each plate: 'One group, two, three, four. 3 on each plate.' Write one 3 for each group: 3 + 3 + 3 + 3 = 12. SAY: 'A shorter way: 4 groups of 3 is 4 × 3.' Point to the 4 (groups) and the 3 (in each)."),
        dict(prompt="Write the addition. Then write the multiplication.", svg=plates(5, 4, r=13, color=RED),
             work=eq("4 + 4 + 4 + 4 + 4 = {B}") + eq("{B} × 4 = {B}"), a="20 · 5 × 4 = 20",
             notes="THINK ALOUD: '5 plates. 4 on each plate. I add one 4 for each plate: 4, 8, 12, 16, 20. 5 groups of 4 is 5 × 4 = 20.'"),
    ],
    wedo=[
        dict(prompt="Complete the sentences.", svg=plates(2, 3, r=16, color=GRN),
             work=groups_frames(6) + eq("{B} + {B} = 6"), a="2 groups of 3 · 2 × 3 = 6 · 3 + 3 = 6",
             notes="ASK: 'How many groups? How many in each group?' Choral: '2 groups of 3. 3 + 3. 2 × 3.'"),
        dict(extra=True,  # page cap 5: this We Do goes to Extra Practice (two tall sentence We Dos cannot share a page)
             prompt="Complete the sentences.", svg=plates(3, 6, r=12, shape="box", color=RED),
             work=groups_frames(18) + eq("{B} + {B} + {B} = 18"), a="3 groups of 6 · 3 × 6 = 18 · 6 + 6 + 6 = 18",
             notes="SAY: 'Each box is one group.' Partners: A counts the boxes, B counts one box. Then write the × together."),
        dict(prompt="Write the addition as a multiplication.", work=eq("5 + 5 + 5 = {B} × {B}"), a="3 × 5",
             notes="ASK: 'How many 5s?' Touch each 5: 1, 2, 3. 'So 3 groups of 5: 3 × 5.'"),
        dict(prompt="Write the multiplication as an addition.", work=eq("2 × 10 = {B} + {B}"), a="10 + 10",
             notes="SAY: '2 × 10 is 2 groups of 10. One 10 for each group: 10 + 10.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=plates(4, 5, r=13), work=groups_frames(20), a="4 groups of 5 · 4 × 5 = 20"),
        dict(stars=1, prompt="Complete the sentences.", svg=plates(2, 4, r=16, color=GRN),
             work=eq("{B} + {B} = 8") + eq("{B} × {B} = 8"), a="4 + 4 = 8 · 2 × 4 = 8"),
        dict(stars=1, prompt="Write the addition as a multiplication.", work=eq("2 + 2 + 2 + 2 = {B} × {B}"), a="4 × 2"),
        dict(stars=2, prompt="Write the multiplication as an addition.", work=eq("3 × 10 = {B} + {B} + {B}"), a="10 + 10 + 10"),
        dict(stars=2, prompt="Use counters. Find the missing number.", work=eq("3 × {B} = 12"), a="4"),
        dict(stars=2, prompt="Use counters. Find the missing number.", work=eq("{B} × 4 = 8"), a="2"),
        dict(stars=3, prompt="1. Draw 2 groups of 5. 2. Write the multiplication.", work=DRAW + eq("{B} × {B} = {B}"), a="2 groups of 5 · 2 × 5 = 10"),
        dict(stars=3, prompt="The total is 16. Write a multiplication.", work=eq("{B} × {B} = 16"), a="8 × 2, 2 × 8, 4 × 4, 16 × 1 or 1 × 16"),
    ],
    exit=[
        dict(wide=True, prompt="Write the addition. Then write the multiplication.", svg=plates(3, 4, r=12, color=YEL),
             work=eq("{B} + {B} + {B} = {B}") + eq("{B} × {B} = {B}"), a="4 + 4 + 4 = 12 · 3 × 4 = 12"),
        dict(wide=True, prompt="Write the addition as a multiplication.", work=eq("2 + 2 + 2 + 2 + 2 = {B} × {B}"), a="5 × 2"),
    ],
)
for _k in ("ido", "wedo", "youdo"):
    for _p in L[_k]:
        _p["wide"] = True

L["student_intro"] = "In this lesson we will write equal groups with the × symbol."

L["warm4"] = [
    W(eq("10 − 3 = {B}"), "7", "10 − 3 = ___", "Subtract", "fluency"),
    W(f'Circle the number <b>between</b> 46 and 48.{picks(45, 47, 49)}', "47", "Circle the number between 46 and 48: 45, 47, 49.", "Place value", "last month"),
    W(f'Count the sides.<div class="vis">{svg.triangle()}</div>' + eq("{B} sides"), "3 sides", "A triangle has ___ sides.", "Shapes", "last term"),
    W(calc("30 + 20"), "50", "30 + 20 = ___", "Add", "last week", calc=True),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 4 · Introduce the multiplication symbol"
L["guide_url"] = "https://drive.google.com/file/d/1zEBLRy3Mr5dKgad01CKdoyEOISxdwsol/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal groups added again and again can be written with ×: 3 + 3 + 3 + 3 = 4 × 3, read “4 groups of 3” or “4 times 3”.</p>
<div class="dnm"><b>Do not miss:</b> one number in the addition for each GROUP, not for each counter. In 4 × 3, the 4 is the groups and the 3 is in each group.</div>
<h4>Key model</h4><p>Plates (each plate is one group), then repeated addition, then the × sentence.</p>
<h4>Avoid</h4><p>Times-table drills. Saying “lots of” (our word is “groups of”). Marking 3 × 5 wrong for 5 groups of 3: both make 15.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), place value, shapes, add tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 5s.</li><li>See equal groups: 3 groups of 2.</li><li>Repeated addition: 2 + 2 + 2 = 6.</li></ul>
<div class="dnm"><b>Gate:</b> if repeated addition of equal groups is not secure, stay there: draw 3 groups of 2 and write 2 + 2 + 2 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each group</li><li><b>repeated addition</b> = add the same number again</li><li><b>multiply</b> (×) = groups of, times</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal groups? How many in each group?”</li><li>“Write it as adding: one number for each group.”</li><li>“Write the groups first, then how many in each.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it: addition first, then ×.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 plates of 3: say the groups, write 3 + 3 + 3 + 3.</li><li>Show × as a shorter way: 4 × 3.</li><li>5 plates of 4: addition, then ×.</li></ol>
<h4>Watch for</h4><ul><li><b>A number for each counter:</b> “One number for each GROUP.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the groups, B counts one group; both say “___ groups of ___ is ___ × ___.”</p>
<h4>Watch for</h4><ul><li><b>Writes + for ×:</b> “× means groups of. Point to the groups.”</li><li><b>Swaps the numbers:</b> “How many groups? That number first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and paper plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: picture, repeated addition, × sentence. Leave the drawing and “total 16” (★★★) until one × sentence is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 plates of 4: 4 + 4 + 4 = 12 and 3 × 4 = 12. Shows: groups to + to ×.</li><li>2 + 2 + 2 + 2 + 2 = 5 × 2. Shows: repeated addition to ×.</li></ul>
<h4>Show call</h4><p>Show 3 plates of 5 and 5 plates of 3. “True or false: both show 15?” (True: 3 × 5 and 5 × 3.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ groups of ___ is ___ + ___ + ___. It is ___ × ___.”</p><h4>Support</h4><p>Counters and paper plates.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a ten frame and a hundred square.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal groups, repeated addition, multiply.",
    point="× is a short way to write equal groups added: 4 groups of 3 is 3 + 3 + 3 + 3, and we write 4 × 3.",
    ell="Pre-teach 3 words with real plates. Chorus “groups of” and “times” for ×.",
    student="“___ groups of ___ is ___ × ___.” Rehearse: choral, partner, on your own.",
    tier2="Lay out real plates and counters before any writing. Start with 2 groups of 3.")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
guides(L, "prereq", [
    _gd(intro="In this problem we count in 5s.", steps=["Say 5, 10, 15.", "Add 5 more.", "Write 20."],
        tools=[{"k": "hundred", "end": 30, "multiples": 5}], point="Skip count in 5s.", say="“Add 5 each time.”", ell="Clap on each number.",
        tier2="Use a hundred square.", watch="Writing 16. Response: “Add 5, not 1.”"),
    _gd(intro="In this problem we count groups and how many in each.", steps=["Count the plates: 3.", "Count one plate: 2.", "Say: “3 groups of 2.”"],
        tools=[EG(3, 2)], point="See equal groups.", say="“How many plates? How many on each plate?”", ell="Frame: “___ groups of ___.”",
        tier2="Use real plates.", watch="Writing 6 groups. Response: “Count the plates, not the counters.”",
        stuck="Gate: if this is not secure, build equal groups with real plates first."),
    _gd(intro="In this problem we add 2 three times.", steps=["2 + 2 = 4.", "4 + 2 = 6.", "Write 6."],
        tools=[{"k": "numberline", "from": 0, "to": 6, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}],
        point="Repeated addition.", say="“Add 2 again and again.”", ell="Frame: “2 and 2 and 2 make ___.”",
        tier2="Use cubes in pairs.", watch="Writing 222 or 4. Response: “Add each 2.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we write 4 groups of 3 two ways.",
        steps=["Touch each plate: 4 groups.", "Count one plate: 3.", "Write one 3 for each plate: 3 + 3 + 3 + 3 = 12.", "Write 4 × 3 = 12."],
        tools=[EG(4, 3)], point="× is a short way to write equal groups added. The 4 is the groups; the 3 is in each group.",
        say="“4 groups of 3 is 4 × 3.”", student="“There are 4 equal groups of 3.”", ell="Read × as “groups of” and “times”.",
        tier2="Put real counters on 4 plates.", watch="Writing 3 + 3 + 3 (missing a group). Response: “One 3 for each plate. Touch and say.”"),
    _gd(intro="In this problem we write 5 groups of 4.",
        steps=["Count the plates: 5.", "4 on each plate.", "Add: 4, 8, 12, 16, 20.", "Write 5 × 4 = 20."],
        tools=[EG(5, 4), {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 4, 8, 12, 16, 20]}],
        point="The addition has one 4 for each plate, so 5 × 4.", say="“How many 4s did I add? 5.”", student="“5 groups of 4 is 5 × 4.”",
        ell="Point to each plate as you add.", tier2="Count on in 4s on a number line.", watch="Writing 4 × 5. Response: “Both are 20. Today we write the groups first.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we write 2 groups of 3.", steps=["Count the groups: 2.", "Count one group: 3.", "Write 2 × 3 = 6.", "Write 3 + 3 = 6."],
        tools=[EG(2, 3)], point="Picture, addition and × all show the same groups.", say="“How many groups? How many in each?”",
        student="“2 groups of 3 is 2 × 3.”", ell="Choral read each line.", tier2="Use real plates.", watch="Writing 2 + 3. Response: “One 3 for each group.”"),
    _gd(intro="In this problem each box is one group.", steps=["Count the boxes: 3.", "Count one box: 6.", "Write 3 × 6 = 18.", "Write 6 + 6 + 6 = 18."],
        tools=[EG(3, 6)], point="A box is a group too: 3 boxes with 6 in each is 6 + 6 + 6, so 3 × 6 = 18.", say="“Each box is one group.”", student="“There are 3 equal groups of 6.”",
        ell="Frame: “There are ___ equal groups of ___.”", tier2="Count on 6 more each time.", watch="Writing 18 groups. Response: “Count the boxes.”"),
    _gd(intro="In this problem we change an addition into ×.", steps=["Count the 5s: 3.", "3 groups of 5.", "Write 3 × 5."],
        tools=[EG(3, 5)], point="5 + 5 + 5 adds 5 three times, so it is 3 groups of 5: 3 × 5.", say="“How many 5s?”", student="“5 + 5 + 5 is 3 × 5.”",
        ell="Touch each 5 and count.", tier2="Build 3 groups of 5 cubes.", watch="Writing 5 × 5. Response: “How many 5s are there?”"),
    _gd(intro="In this problem we change × into an addition.", steps=["2 × 10 is 2 groups of 10.", "One 10 for each group.", "Write 10 + 10."],
        tools=[EG(2, 10)], point="2 × 10 is 2 groups of 10, so we add one 10 for each group: 10 + 10.", say="“2 groups of 10.”", student="“2 × 10 is 10 + 10.”",
        ell="Frame: “___ × ___ is ___ + ___.”", tier2="Use 2 ten rods.", watch="Writing 2 + 10. Response: “2 groups OF 10.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we write 4 groups of 5.", steps=["1. Count the plates.", "2. Count one plate.", "3. Write the groups first, then in each."],
        tools=[EG(4, 5)], point="4 plates with 5 on each: the first number is the groups, the second is in each group, so 4 × 5 = 20.", tell="“Count the plates first.”", ell="Frame: “There are ___ equal groups of ___.”",
        tier2="Use real plates.", watch="Writing 5 groups of 4. Response: “How many plates?”"),
    _gd(intro="In this problem we write 2 groups of 4.", steps=["1. One 4 for each plate: 4 + 4.", "2. 2 groups of 4: 2 × 4."],
        tools=[EG(2, 4)], point="Addition and × show the same groups.", tell="“One number for each plate.”", ell="Choral: “2 groups of 4.”",
        tier2="Count the counters to check: 8.", watch="Writing 2 + 4. Response: “What is on each plate?”"),
    _gd(intro="In this problem we change 2 + 2 + 2 + 2 into ×.", steps=["1. Count the 2s.", "2. That many groups of 2.", "3. Write it with ×."],
        tools=[EG(4, 2)], point="2 + 2 + 2 + 2 adds 2 four times, so it is 4 groups of 2: 4 × 2.", tell="“Touch each 2 and count.”", ell="Frame: “There are ___ twos.”",
        tier2="Build pairs of cubes.", watch="Writing 2 × 2. Response: “How many 2s?”"),
    _gd(intro="In this problem we change 3 × 10 into an addition.", steps=["1. 3 × 10 is 3 groups of 10.", "2. Write one 10 for each group."],
        tools=[EG(3, 10)], point="★★ 3 × 10 means 3 groups of 10, so we add one 10 for each group: 10 + 10 + 10.", tell="“3 groups, so 3 numbers.”", ell="Frame: “3 groups of 10.”",
        tier2="Lay 3 ten rods side by side.", watch="Writing 3 + 3 + ... (10 times). Response: “3 groups, so 3 numbers. What is in each group?”"),
    _gd(intro="In this problem we find how many in each group.", steps=["1. 3 groups. Total 12.", "2. Share 12 counters onto 3 plates.", "3. Count one plate: 4."],
        tools=[EG(3, 4)], point="★★ 3 groups and 12 in all: share 12 counters into 3 equal groups to find how many in each (4).", tell="“Put the same number on each plate.”", ell="Frame: “3 groups of ___ is 12.”",
        tier2="Give 12 counters and 3 plates.", watch="Writing 9 (12 − 3). Response: “Check: 3 groups of 9 is not 12.”"),
    _gd(intro="In this problem we find how many groups.", steps=["1. 4 in each group. Total 8.", "2. Make groups of 4 from 8 counters.", "3. Count the groups: 2."],
        tools=[EG(2, 4)], point="★★ 4 in each group and 8 in all: make groups of 4 until you have 8, so there are 2 groups.", tell="“Make groups of 4 until none are left.”", ell="Frame: “___ groups of 4 is 8.”",
        tier2="Give 8 counters.", watch="Writing 4. Response: “4 groups of 4 is 16.”"),
    _gd(intro="In this problem we draw 2 groups of 5.", steps=["1. Draw 2 circles.", "2. Draw 5 dots in each.", "3. Write 2 × 5 = 10."],
        tools=[EG(2, 5)], point="★★★ The picture shows what × means: 2 groups with 5 in each, so 2 × 5 = 10.", tell="“Every group has the same number.”", ell="Frame: “I drew 2 groups of 5.”",
        tier2="Draw circles for them; they add the dots.", watch="Drawing 5 groups of 2. Response: “2 circles first, then 5 in each.”", reveals="Moves from × to a picture. Skip if overloaded."),
    _gd(intro="In this problem we find a multiplication for 16.", steps=["1. Take 16 counters.", "2. Make equal groups.", "3. Write groups × in each = 16."],
        tools=[{"k": "counters", "n": 16}], point="★★★ 16 can be split into equal groups in more than one way (2 groups of 8, 4 groups of 4), so many × sentences make 16.", tell="“Every group must be the same size.”",
        ell="Frame: “___ groups of ___ is 16.”", tier2="Try groups of 2 first.", watch="Writing 8 × 8. Response: “Count it: 8 groups of 8 is much more.”",
        reveals="Sees a total in many ways. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we write 3 groups of 4 two ways.", steps=["4 + 4 + 4 = 12.", "3 × 4 = 12."],
        point="3 plates with 4 on each: 4 + 4 + 4 = 12 and 3 × 4 = 12 show the same groups.", reveals="Students who write 3 + 4 mix groups and counters.", ell="Read aloud.", tier2="Read aloud.",
        watch="Writing 4 × 3. Accept it (also 12); note it."),
    _gd(intro="In this problem we change an addition into ×.", steps=["Count the 2s: 5.", "5 × 2."],
        point="2 is added 5 times, so it is 5 groups of 2: 5 × 2.", reveals="5 × 2.", ell="Read aloud.", tier2="Read aloud.", watch="Writing 2 × 2. Note it for tomorrow."),
])


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, exit tools, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _nl(g, e):
    t = g * e
    return {"k": "numberline", "from": 0, "to": t, "step": 1 if t <= 20 else 2, "labels": [e * i for i in range(g + 1)],
            "jumps": [[e * i, e * (i + 1), f"+{e}"] for i in range(g)]}


def _eg(g, e, thing="counters"):
    return dict(concrete=[f"Put out {g} plates.", f"Put {e} {thing} on each plate.", f"Count in {e}s, one plate at a time: {', '.join(str(e * i) for i in range(1, g + 1))}.",
                          f"Say: “{g} groups of {e} is {g} × {e}.”"],
                visual=[f"Draw {g} circles with {e} dots in each.", f"Write {e} under each circle: {' + '.join([str(e)] * g)}.", f"Jump {g} jumps of {e} on a number line to {g * e}."],
                say=f"“{g} equal groups with {e} in each. One {e} for each group, so {g} × {e}.”",
                tools=[EG(g, e), _nl(g, e)])


_sup(L["prereq"][0], concrete=["Build towers of 5 cubes.", "Add one tower at a time: 5, 10, 15.", "Add one more tower: 20."],
     visual=["Draw a number line 0 to 20.", "Jump 5 each time: 5, 10, 15, 20."], say="“Each tower is 5 more.”",
     tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 5, 10, 15, 20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]},
            {"k": "hundred", "window": [1, 20], "multiples": 5}])
_sup(L["prereq"][1], **_eg(3, 2) | dict(say="“Count the plates: 3. Count one plate: 2. 3 groups of 2.”"))
_sup(L["prereq"][2], concrete=["Make 3 pairs of cubes.", "Count the cubes in 2s: 2, 4, 6."], visual=["Draw 3 circles with 2 dots.", "Jump 3 jumps of 2 on a number line: 6."],
     say="“One 2 for each pair. 2, 4, 6.”", tools=[EG(3, 2), _nl(3, 2)])
_sup(L["ido"][0], **_eg(4, 3))
_sup(L["ido"][1], **_eg(5, 4))
_sup(L["wedo"][0], **_eg(2, 3))
_sup(L["wedo"][1], **_eg(3, 6, "cubes") | dict(concrete=["Put out 3 boxes (or cups).", "Put 6 cubes in each box.", "Count in 6s: 6, 12, 18.", "Say: “3 groups of 6 is 3 × 6.”"]))
_sup(L["wedo"][2], concrete=["Make 3 towers of 5 cubes.", "Touch each tower: one 5, two 5s, three 5s.", "3 towers of 5 is 3 × 5."],
     visual=["Draw a bar split into 3 equal parts.", "Write 5 in each part.", "Count the parts: 3. So 3 × 5."], say="“How many 5s? That is how many groups.”",
     tools=[EG(3, 5), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": 15}])
_sup(L["wedo"][3], concrete=["Take 2 ten rods.", "Each rod is a group of 10.", "Write one 10 for each rod: 10 + 10."],
     visual=["Draw 2 sticks of 10.", "Write 10 under each stick.", "Jump 2 jumps of 10 on a number line: 20."], say="“2 × 10 is 2 groups of 10: 10 + 10.”",
     tools=[{"k": "bundles", "tens": 2, "ones": 0}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 10, 20], "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}])
_sup(L["youdo"][0], **_eg(4, 5))
_sup(L["youdo"][1], **_eg(2, 4))
_sup(L["youdo"][2], concrete=["Make 4 pairs of cubes.", "Touch each pair and count the pairs: 4.", "4 groups of 2 is 4 × 2."],
     visual=["Draw a bar split into 4 equal parts.", "Write 2 in each part.", "Count the parts: 4. So 4 × 2."], say="“Count the 2s. 4 twos is 4 × 2.”",
     tools=[EG(4, 2), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": 8}])
_sup(L["youdo"][3], concrete=["Take 3 ten rods.", "Each rod is a group of 10.", "Write one 10 for each rod: 10 + 10 + 10."],
     visual=["Draw 3 sticks of 10.", "Write 10 under each stick.", "Jump 3 jumps of 10 on a number line: 30."], say="“3 groups of 10, so three 10s.”",
     tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 30, "step": 2, "labels": [0, 10, 20, 30], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}])
_sup(L["youdo"][4], concrete=["Take 12 counters and 3 plates.", "Put 1 on each plate, again and again.", "When all are used, count one plate: 4."],
     visual=["Draw 3 circles.", "Draw 1 dot in each circle until there are 12 dots.", "Count one circle: 4."], say="“3 equal groups make 12. Each group has the same number.”",
     tools=[{"k": "counters", "n": 12}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}])
_sup(L["youdo"][5], concrete=["Take 8 counters.", "Put 4 on a plate. Put 4 on the next plate.", "Count the plates: 2."],
     visual=["Draw a number line 0 to 8.", "Jump 4 each time: 4, 8.", "Count the jumps: 2."], say="“Groups of 4 until we reach 8. How many groups?”",
     tools=[{"k": "counters", "n": 8, "rows": 4}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"]]}])
_sup(L["youdo"][6], **_eg(2, 5))
_sup(L["youdo"][7], concrete=["Take 16 counters.", "Make groups of 2 until none are left: 8 groups.", "Try groups of 4: 4 groups."],
     visual=["Draw 16 dots in rows of 4.", "Ring each row: 4 groups of 4.", "Write 4 × 4 = 16."], say="“Every group the same size. 8 groups of 2 or 4 groups of 4 both make 16.”",
     tools=[{"k": "counters", "n": 16, "rows": 4}, EG(8, 2), EG(4, 4)])
for _p, _t in zip(L["exit"], ([EG(3, 4)], [EG(5, 2)])):
    import json as _j, html as _h
    _p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(_t))}"></div>' + _p["guide"]
_sup(L["exit"][0], **_eg(3, 4))
_sup(L["exit"][1], concrete=["Make 5 pairs of cubes.", "Count the pairs: 5.", "5 groups of 2 is 5 × 2."],
     visual=["Draw a bar split into 5 equal parts.", "Write 2 in each part.", "Count the parts: 5. So 5 × 2."], say="“Count the 2s: 5 twos is 5 × 2.”",
     tools=[EG(5, 2), {"k": "barmodel", "mode": "equal", "groups": 5, "each": 2, "total": 10}])

L["warm4_guides"] = [
    _gd(intro="In this box we take 3 from 10.", steps=["Show 10 on a ten frame.", "Take away 3.", "Count what is left: 7."], point="10 − 3 is a bond to 10: 7 and 3 make 10.",
        ell="Frame: “10 take away 3 is ___.”", tier2="Use a ten frame and counters.", watch="Writing 13. Response: “Take away makes it smaller.”",
        tools=[{"k": "tenframe", "count": 10}],
        support=dict(concrete=["Put 10 counters on a ten frame.", "Take 3 off.", "Count the counters left: 7."], visual=["Draw a ten frame with 10 dots.", "Cross out 3 dots. Count the rest: 7."],
                     say="“7 and 3 make 10, so 10 − 3 = 7.”", tools=[{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 7, "−3"]]}])),
    _gd(intro="In this box we find the number between 46 and 48.", steps=["Say 46, then the next number.", "47 comes before 48.", "Circle 47."], point="Between means after 46 and before 48: the number that comes next when we count.",
        ell="Frame: “___ is between 46 and 48.”", tier2="Use a number track.", watch="Circling 45 or 49. Response: “Count on from 46. What comes next?”",
        tools=[{"k": "numbertrack", "from": 44, "to": 50, "marker": 46, "hide": [47]}],
        support=dict(concrete=["Build 46 with 4 rods and 6 cubes.", "Add 1 cube: 47.", "Add 1 more: 48. So 47 is between."], visual=["Find 46 and 48 on the hundred square.", "Point to the square between them: 47."],
                     say="“Count 46, 47, 48. The middle one is between.”", tools=[{"k": "hundred", "window": [41, 50], "hide": [47]}, {"k": "bundles", "tens": 4, "ones": 6}])),
    _gd(intro="In this box we count the sides of a triangle.", steps=["Put a finger on one side.", "Count each side as you touch it.", "Write 3."], point="A side is a straight line; a triangle has 3 straight sides.",
        ell="Frame: “A triangle has ___ sides.”", tier2="Give a card triangle to hold.", watch="Counting a side twice. Response: “Start at a dot. Stop when you get back.”",
        tools=[{"k": "shapes2d", "shapes": ["triangle"]}],
        support=dict(concrete=["Hold a card triangle.", "Run a finger along each side and count: 1, 2, 3."], visual=["Draw a triangle.", "Color each side a different color.", "Count the colors: 3."],
                     say="“Touch and count each straight side once.”", tools=[{"k": "shapes2d", "shapes": ["triangle"]}, {"k": "patternblocks", "set": "blocks", "pieces": ["triangle"]}])),
    _gd(intro="In this box we add tens.", steps=["30 is 3 tens.", "20 is 2 tens.", "3 tens and 2 tens is 5 tens: 50."], point="3 + 2 = 5, so 3 tens + 2 tens = 5 tens = 50.",
        ell="Frame: “3 tens and 2 tens is ___ tens.”", tier2="Use ten rods.", watch="Writing 5. Response: “5 tens is 50.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}],
        support=dict(concrete=["Lay down 3 ten rods.", "Add 2 more rods.", "Count the rods in 10s: 10, 20, 30, 40, 50."], visual=["Draw a number line 0 to 50 in 10s.", "Start at 30. Jump 10, then 10: 50."],
                     say="“3 tens and 2 tens is 5 tens.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: The multiplication sign and products are Grade 3 (3.OA.A.1)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 3 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[45, 47, 49], answer=47, correct_when='Points to or taps 47: 47', tool={'k': 'numbertrack', 'from': 44, 'to': 50, 'marker': 46, 'hide': [47]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sides', tool={'k': 'shapes2d', 'shapes': ['triangle']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'end': 30, 'multiples': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 groups of 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 2 + 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 6, 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'There are 4 equal groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 + 3 + 3 + 3 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '4 × 3 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 4 groups of 3 · 12 · 4 × 3 = 12 (or holds up the cards): 4 groups of 3 · 12 · 4 × 3 = 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '4 + 4 + 4 + 4 + 4 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '___ × 4 = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 × 4 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 20, 5, 4 and 20 (or holds up the cards): 20 · 5 × 4 = 20', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': 20}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'There are 2 equal groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ × ... = 6.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 × ___ = 6.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ + ... = 6.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 + ___ = 6.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 2 groups of 3 · 2 × 3 = 6 · 3 + 3 = 6 (or holds up the cards): 2 groups of 3 · 2 × 3 = 6 · 3 + 3 = 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'There are 3 equal groups of ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ × ... = 18.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 × ___ = 18.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ + ... + ... = 18.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + ___ + ... = 18.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 + ___ = 18.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 3 groups of 6 · 3 × 6 = 18 · 6 + 6 + 6 = 18 (or holds up the cards): 3 groups of 6 · 3 × 6 = 18 · 6 + 6 ...', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'total': 18}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + 5 + 5 = ___ × ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '5 + 5 + 5 = 3 × ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 3 and 5 (or holds up the cards): 3 × 5', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 × 10 = ___ + ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '2 × 10 = 10 + ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 10 and 10 (or holds up the cards): 10 + 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 10, 'total': 20}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'There are 4 equal groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ × ... = 20.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × ___ = 20.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 4, 5, 4, 5 and 20 (or holds up the cards): 4 groups of 5 · 4 × 5 = 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ + ... = 8.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 + ___ = 8.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ × ... = 8.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 × ___ = 8.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 4 + 4 = 8 · 2 × 4 = 8 (or holds up the cards): 4 + 4 = 8 · 2 × 4 = 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 2 + 2 + 2 = ___ × ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '2 + 2 + 2 + 2 = 4 × ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 4 and 2 (or holds up the cards): 4 × 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '3 × 10 = ___ + ... + ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '3 × 10 = 10 + ___ + ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '3 × 10 = 10 + 10 + ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 10, 10 and 10 (or holds up the cards): 10 + 10 + 10', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × ___ = ___', correct_when='Says 2, 5, 2, 5 and 10 (or holds up the cards): 2 groups of 5 · 2 × 5 = 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × ___ = 16', correct_when='Says 8 × 2, 2 × 8, 4 × 4, 16 × 1 or 1 × 16 (or holds up the cards): 8 × 2, 2 × 8, 4 × 4, 16 × 1 or 1 × 16', tool={'k': 'counters', 'n': 16}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 + ___ + ... = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 + 4 + ___ = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 + 4 + 4 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 × ___ = ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '3 × 4 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 4 + 4 + 4 = 12 · 3 × 4 = 12 (or holds up the cards): 4 + 4 + 4 = 12 · 3 × 4 = 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 2 + 2 + 2 + 2 = ___ × ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '2 + 2 + 2 + 2 + 2 = 5 × ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 5 and 2 (or holds up the cards): 5 × 2', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': 10}),
    ],
})
