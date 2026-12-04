"""Grade 2 · Sharing and grouping (support block, WRM Year 3 Autumn Block 3 Step 5).
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 5 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures redrawn, big and plain: loose counters and cubes
to circle, rings for equal groups (empty rings to draw in), bar models with the whole on top.
CCSS test types added (3.OA.A.2, OA test Q3 and Q4): "Circle groups of 6. How many groups?" with 30 cubes, and "How many
groups of 5 can be made from 35?" with no picture; plus 4-option multiple choice and true or false. Year build yb44 (24 Nov)."""
import svg
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, frs, pick, wq, Wm, calc, TF, choices, F, INK
from defs._yb18 import cbar, W, nc

RED, YEL = "#d62828", "#f2c300"


def counters(n, per_row=10, r=15, gap=10, color=RED):
    """n loose counters in rows of per_row (to circle groups)."""
    d = 2 * r + gap
    b = ""
    for i in range(n):
        cx, cy = 6 + r + (i % per_row) * d, 6 + r + (i // per_row) * d
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6" data-cell="0"/>'
    rows = (n + per_row - 1) // per_row
    return W(svg._svg(12 + min(n, per_row) * d - gap, 12 + rows * d - gap, b))


def cubes(n, per_row=10, s=30, gap=8):
    """n cubes in rows of per_row (to circle groups)."""
    b = ""
    for i in range(n):
        x, y = 6 + (i % per_row) * (s + gap), 6 + (i // per_row) * (s + gap)
        b += (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{YEL}" stroke="{INK}" stroke-width="2" data-cell="0"/>'
              f'<rect x="{x+s*0.3}" y="{y+s*0.3}" width="{s*0.4}" height="{s*0.4}" fill="none" stroke="#b08900" stroke-width="1.4" data-cell="0"/>')
    rows = (n + per_row - 1) // per_row
    return W(svg._svg(12 + min(n, per_row) * (s + gap) - gap, 12 + rows * (s + gap) - gap, b))


def rings(groups, R=56, r=12, gap=22):
    """equal-group rings side by side; groups = counters in each ring (0 = an empty ring to draw in)."""
    b = ""
    for i, k in enumerate(groups):
        cx, cy = 6 + R + i * (2 * R + gap), 6 + R
        b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f6f6f6" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        per = 2 if k <= 4 else 3
        rows = (k + per - 1) // per
        for j in range(k):
            m = min(per, k - (j // per) * per)
            x = cx + ((j % per) - (m - 1) / 2) * (2 * r + 6)
            y = cy + ((j // per) - (rows - 1) / 2) * (2 * r + 6)
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1.4" data-cell="0"/>'
    out = svg._svg(12 + len(groups) * (2 * R + gap) - gap, 12 + 2 * R, b)
    return W(out) if 0 in groups else nc(out)


DIV = lambda a="{S}", b="{S}": fr(f"{a} ÷ {b} = {{S}}")
STEM = frs("There are {S} altogether.", "There are {S} groups.", "There are {S} in each group.") + fr("{S} ÷ {S} = {S}")

WARM4 = [
    calc("10 × 3 =", "30", "Multiplication", "fluency"),
    Wm(fr("Count in 5s.") + big("15, {B}, 25"), "20", "Count in 5s: 15, ___, 25", "Counting", "last month"),
    Wm(wq("Write the equal groups.", rings([3, 3, 3, 3], R=44, r=10, gap=16)) + frs("{S} groups", "{S} in each"), "4 groups, 3 in each",
       "Write the equal groups: ___ groups, ___ in each", "Multiplication", "last week"),
    calc("36 + 27 =", "63", "Addition", "last term"),
]

L = dict(
    id="G2_Sharing_and_grouping", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "barmodel", "array"],
    grade="Grade 2",
    title="Sharing and grouping",
    ican="I can share into equal groups and make groups of a size to divide.",
    ccss="3.OA.A.2",
    wrm="WRM Year 3 · Autumn Block 3 · Step 5",
    prereq=[
        dict(q=fr("Count in 2s.") + big("4, 6, {B}, {B}"), a="8, 10", slide="Count in 2s: 4, 6, ___, ___"),
        dict(q=wq("Are the groups equal?", rings([3, 3, 2], R=44, r=10)) + fr(pick("equal", "not equal")), a="not equal",
             slide="Are the groups equal? 3, 3 and 2"),
        dict(q=big("5 × 3 = {B}"), a="15", slide="5 × 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("share", "split equally into a number of groups"), ("group", "make groups of the same size"), ("divide", "÷: split into equal groups")],
        svg=rings([5, 5]),
        rule="10 ÷ 2 = 5. Sharing: 10 shared into 2 groups is 5 in each group. Grouping: 10 in groups of 5 is 2 groups.",
        stem="There are ___ altogether. There are ___ groups. There are ___ in each group. ___ ÷ ___ = ___.",
    ),
    ido=[
        dict(prompt="Share 15 counters equally into 5 groups.", svg=rings([3, 3, 3, 3, 3], R=48, r=11, gap=16), work=STEM,
             a="15 altogether, 5 groups, 3 in each group. 15 ÷ 5 = 3.",
             notes="Sharing: we know the number of groups (5). Deal 1 at a time into each group until all 15 are used. 3 in each group."),
        dict(prompt="Put 15 counters into groups of 5.", svg=rings([5, 5, 5]), work=STEM,
             a="15 altogether, 3 groups, 5 in each group. 15 ÷ 5 = 3.",
             notes="Grouping: we know the size of each group (5). Make groups of 5 until all 15 are used. 3 groups. Same division: 15 ÷ 5 = 3."),
    ],
    wedo=[
        dict(prompt="Share 12 counters equally into 3 groups. Draw them.", svg=rings([0, 0, 0]), work=DIV(12, 3), a="4",
             notes="Deal 1 counter to each ring, again and again, until 12 are used. 4 in each group."),
        dict(prompt="Circle groups of 2. How many groups?", svg=counters(14, per_row=8, r=20, gap=12), work=DIV(14, 2), a="7",
             notes="Grouping: circle 2, then 2 more. Count the circles: 7 groups."),
        dict(prompt="Use the bar model. Write the number in each part.", svg=cbar(5, whole=30, bw=70, write=True), work=DIV(30, 5), a="6",
             notes="The whole 30 is shared into 5 equal parts. 6 × 5 = 30, so 6 in each part."),
        dict(prompt="20 children make teams of 5. How many teams? Is it sharing or grouping?", work=DIV(20, 5) + fr(pick("sharing", "grouping")),
             a="4 teams. Grouping.", notes="We know the size of each team (5), so it is grouping. Count in 5s to 20: 4 teams."),
    ],
    youdo=[
        dict(stars=1, prompt="Share 10 counters equally into 2 groups. Draw them.", svg=rings([0, 0], R=64), work=DIV(10, 2), a="5"),
        dict(stars=1, prompt="Circle groups of 6. How many groups?", svg=cubes(30, per_row=6, s=40), work=fr("{S} groups"), a="5 groups"),
        dict(stars=1, prompt="Use the bar model. Write the number in each part.", svg=cbar(2, whole=18, bw=150, write=True), work=DIV(18, 2), a="9"),
        dict(stars=2, prompt="How many groups of 5 can be made from 35?", work=fr("{S} groups"), a="7 groups"),
        dict(stars=2, prompt="40 cakes go in boxes of 10. How many boxes? Circle the answer.", work=choices(["4", "10", "30", "50"]), a="4"),
        dict(stars=2, prompt="True or false? 12 shared equally into 4 groups is 3 in each group.", work=TF, a="True. 12 ÷ 4 = 3."),
        dict(stars=3, prompt="Dana has 16 stickers. She shares them equally with 1 friend. How many stickers does each person get?",
             work=fr("{S} ÷ {S} = {S}"), a="16 ÷ 2 = 8"),
        dict(stars=3, prompt="Use 12 counters. Find 3 ways to make equal groups. Write a division for each.",
             work=frs("12 ÷ {S} = {S}", "12 ÷ {S} = {S}", "12 ÷ {S} = {S}"), a="Any 3: 12 ÷ 2 = 6, 12 ÷ 3 = 4, 12 ÷ 4 = 3, 12 ÷ 6 = 2, 12 ÷ 1 = 12, 12 ÷ 12 = 1."),
    ],
    exit=[
        dict(wide=True, prompt="Circle groups of 4. How many groups?", svg=cubes(20, per_row=10), work=DIV(20, 4), a="5"),
        dict(wide=True, prompt="Share 15 candies equally into 3 bags. How many candies in each bag?", work=DIV(15, 3), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will divide by sharing into equal groups and by making groups of the same size."
finish_warm(L, WARM4, "Use rods for 10 × 3; count in 5s on fingers; touch and count each group; add the tens, then the ones.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 5 · Sharing and grouping"
L["guide_url"] = "https://drive.google.com/file/d/1vPZ1yGQ5xMZtFxCRM1a_prflKbkHYBgg/view"
L["guide"] = guide(
    one="Division can mean sharing into a number of equal groups or grouping into groups of a size; both are the same division: “There are ___ altogether, ___ groups, ___ in each group. ___ ÷ ___ = ___.”",
    dnm="sharing: we know how many groups. Grouping: we know how many in each group. The same ÷ sentence; the numbers mean different things.",
    model="Counters dealt into rings (sharing) or circled in groups (grouping), then a bar model: the whole on top, equal parts below.",
    avoid="Calling every division “sharing”. Unequal groups. Remainders and short division (not taught yet).",
    strands=["multiplication (fluency)", "counting (last month)", "multiplication (last week)", "addition (last term)"],
    checks=["Count in 2s: 8, 10.", "3, 3 and 2: not equal.", "5 × 3 = 15."],
    gate="if “equal groups” and counting in 2s, 5s and 10s are not secure, run the instructional assistant pre-teach: group 15 into 5s with counters, write 15 ÷ 5 = 3.",
    vocab=[("share", "split equally into a number of groups"), ("group", "make groups of the same size"), ("divide", "÷: split into equal groups")],
    words=["“How many altogether? How many groups? How many in each?”", "“Are we sharing into groups, or making groups of 5?”",
           "“The division is the same. What does each number mean here?”", "“Show it on the bar model: whole on top, equal parts below.”"],
    routine="Count the whole, share or group, count, say the stem, write the division.",
    route=["Count 15 counters.", "Share into 5 rings, 1 at a time: 3 in each.", "Start again: make groups of 5: 3 groups.",
           "Write 15 ÷ 5 = 3 both times. Say what 5 and 3 mean each time.", "Show it as a bar model."],
    ido_watch=["<b>Unequal groups:</b> “Is it fair? Same number in each?”", "<b>Mixes up groups and in each:</b> “Point to the groups. Now 1 group.”"],
    talk="Partner A shares, partner B makes groups. Say the stem together. Swap.",
    wedo_watch=["<b>Counts all counters as the answer:</b> “How many groups did you circle?”", "<b>Calls grouping sharing:</b> “Do we know the groups, or the size?”"],
    stuck="Deal real counters into paper rings, 1 at a time. Count each ring.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and rings on the tables. Read each question aloud.",
    skip="Protect: share and group with counters. Leave the ★★★ problems until both meanings are secure.",
    exits=["20 ÷ 4 = 5: makes groups of 4.", "15 ÷ 3 = 5: shares into 3 groups."],
    show="Show 14 counters in 2 groups of 6 and 8. “Is this shared equally? How do you know?” (No: 7 and 7.)",
    stems="“There are ___ altogether.” “There are ___ groups.” “There are ___ in each group.” “___ ÷ ___ = ___.”",
    support="Counters, paper rings, cubes and bar model mats on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: share, group, divide.",
                      point="Both pictures show 10 ÷ 2 = 5. Sharing: we know the groups (2), we find how many in each. Grouping: we know the size (5), we find how many groups.",
                      ell="Deal counters to 2 rings: “share”. Scoop 5 together: “group”. Point to ÷: “divide”. Students echo.",
                      student="“There are 10 altogether, 2 groups, 5 in each group. 10 ÷ 2 = 5.” Choral, partner, alone.",
                      tier2="Give 10 real counters and 2 paper rings. Deal 1 at a time. Count each ring.")

CT = lambda n, rows=None: {"k": "counters", "n": n, **({"rows": rows} if rows else {})}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
GR = lambda t, e: {"k": "barmodel", "mode": "group", "total": t, "each": e, "groups": t // e}
attach(L, {
    "prereq": [
        N("In this problem we count in 2s.", "Counting in 2s counts 2 at a time: 8, 10.", ["Say 4, 6.", "Add 2: 8.", "Add 2: 10."],
          "Clap on each number. Students echo.", "Use pairs of counters.", "Writing 7. Response: “Count 2 at a time.”", tools=[CT(10, 2)]),
        N("In this problem we check equal groups.", "Equal groups have the same number in each group. 3, 3 and 2 are not equal.",
          ["Count each group.", "3, 3, 2.", "Not the same: not equal."], "Frame: “The groups are not equal because ___.”",
          "Touch and count each group.", "Saying equal (sees 3 groups). Response: “Count each one.”", tools=[EG(3, 3)]),
        N("In this problem we use the 5 times-table.", "3 groups of 5 is 15.", ["Count in 5s 3 times.", "5, 10, 15.", "15."],
          "Frame: “5 × 3 = 15.”", "Use 3 hands of 5 fingers.", "Writing 8 (adds). Response: “3 groups of 5.”",
          stuck="Gate: if equal groups are not secure, run the instructional assistant pre-teach first.", tools=[EG(3, 5)]),
    ],
    "ido": [
        N("In this problem we share 15 counters.", "Sharing: we know there are 5 groups. Deal 1 at a time until all 15 are used: 3 in each.",
          ["Count 15.", "Deal 1 to each ring.", "Again until none left.", "3 in each group.", "15 ÷ 5 = 3."],
          "Pre-teach “share” with real counters. Frame: “There are 3 in each group.”", "Deal real counters into 5 paper rings.",
          "Unequal rings. Response: “Is it fair? Same number in each?”", say="“We know the groups. How many in each?”", student="“15 ÷ 5 = 3.”",
          tools=[SH(15, 5), CT(15)]),
        N("In this problem we make groups of 5.", "Grouping: we know each group has 5. Make groups until all 15 are used: 3 groups. The same division, 15 ÷ 5 = 3.",
          ["Count 15.", "Take 5: 1 group.", "Take 5 more, and 5 more.", "3 groups.", "15 ÷ 5 = 3."],
          "Pre-teach “group”. Frame: “There are 3 groups.”", "Scoop 5 counters at a time.", "Writing 5 groups. Response: “Count the groups, not the counters.”",
          student="“Now 5 is the size and 3 is the number of groups.”", tools=[GR(15, 5)]),
    ],
    "wedo": [
        N("In this problem we share 12.", "Deal 1 at a time into 3 rings: 4 in each.", ["Draw 1 dot in each ring.", "Again until 12 dots.", "4 in each.", "12 ÷ 3 = 4."],
          "Partner A deals, B counts.", "Use counters first, then draw.", "Drawing 12 in one ring. Response: “Share: 1 for each ring.”", tools=[SH(12, 3)]),
        N("In this problem we make groups of 2.", "Grouping: circle 2 at a time. Count the circles: 7.", ["Circle 2.", "Circle 2 more.", "Count circles: 7.", "14 ÷ 2 = 7."],
          "Frame: “There are 7 groups of 2.”", "Cross out each pair you circle.", "Writing 14. Response: “How many circles?”", tools=[GR(14, 2), CT(14, 2)]),
        N("In this problem we use a bar model.", "The whole is 30, split into 5 equal parts. 5 × 6 = 30, so 6 in each part.",
          ["The whole is 30.", "There are 5 parts.", "Think: ___ × 5 = 30. 6 × 5 = 30.", "6 in each part."], "Frame: “30 ÷ 5 = 6.”",
          "Share 30 counters into 5 parts on the bar.", "Writing 25 (30 − 5). Response: “Equal parts that make 30.”", tools=[SH(30, 5)]),
        N("In this problem we decide: sharing or grouping.", "We know each team has 5: grouping. Count in 5s to 20: 4 teams.",
          ["Read: teams of 5.", "We know the size: grouping.", "5, 10, 15, 20: 4 teams."], "Pre-teach “team”. Frame: “It is grouping because ___.”",
          "Make teams of 5 with counters.", "Writing 5 teams. Response: “5 is the size. Count the teams.”", tools=[GR(20, 5)]),
    ],
    "youdo": [
        N("In this problem we share 10.", "Deal 1 at a time into 2 rings: 5 in each.", ["Draw 1 in each ring.", "Again until 10.", "5 in each."],
          "Read the question aloud.", "Use counters first.", "Unequal rings. Response: “Same in each?”", tell="“Share 1 at a time. Count each ring.”", tools=[SH(10, 2)]),
        N("In this problem we circle groups of 6.", "Circle 6 cubes at a time. Count the circles: 5 groups.", ["Circle 6.", "Again.", "Count the circles: 5."],
          "Frame: “There are 5 groups of 6.”", "Count 6 with a finger, then circle.", "Writing 30. Response: “Count the circles.”",
          tell="“Count 6. Circle. Count the circles.”", tools=[GR(30, 6)]),
        N("In this problem we use a bar model.", "18 in 2 equal parts: 9 in each, because 9 + 9 = 18.", ["The whole is 18.", "2 parts.", "Half of 18 is 9."],
          "Frame: “18 ÷ 2 = 9.”", "Share 18 counters into 2 parts.", "Writing 16. Response: “Equal parts that make 18.”",
          tell="“The top is the whole. The parts are equal.”", tools=[SH(18, 2)]),
        N("In this problem there is no picture.", "Groups of 5 from 35: count in 5s to 35, that is 7 groups.", ["Count in 5s.", "5, 10, 15, 20, 25, 30, 35.", "7 groups."],
          "Frame: “There are 7 groups of 5.”", "Count in 5s on fingers or draw groups.", "Writing 5 or 35. Response: “How many 5s?”",
          tell="“Count in 5s. Count how many 5s.”", tools=[GR(35, 5)]),
        N("In this problem we choose the answer.", "Boxes of 10: count in 10s to 40: 4 boxes.", ["10, 20, 30, 40.", "4 boxes.", "Circle 4."],
          "Read each choice aloud.", "Use 4 tens rods.", "Circling 30 (40 − 10). Response: “How many 10s make 40?”",
          tell="“Work it out first. Then circle.”", tools=[GR(40, 10)]),
        N("In this problem we check a sharing.", "12 shared into 4 groups: deal out, 3 in each. True.", ["Deal 12 into 4 groups.", "3 in each.", "True."],
          "Frame: “It is true because ___.”", "Use 12 counters and 4 rings.", "Circling false. Response: “Share them and see.”",
          tell="“Try it with counters. Then decide.”", tools=[SH(12, 4)]),
        N("In this problem Dana shares stickers.", "Dana and 1 friend: 2 people. 16 ÷ 2 = 8.", ["Count the people: Dana and 1 friend = 2.", "Share 16 into 2.", "8 each.", "16 ÷ 2 = 8."],
          "Pre-teach “each person”.", "Draw 2 rings and deal 16 dots.", "Dividing by 1. Response: “Who gets stickers? Dana too.”",
          tell="“Count the people first.”", reveals="Finds the hidden number of groups. Skip if overloaded.", tools=[SH(16, 2)]),
        N("In this problem we find all the ways.", "12 makes equal groups many ways: 2 groups of 6, 3 of 4, 4 of 3, 6 of 2.",
          ["Try 2 groups: 6 each.", "Try 3 groups: 4 each.", "Try 4 groups: 3 each.", "Write each division."],
          "Frame: “12 ÷ ___ = ___.”", "Move 12 counters into different rings.", "Unequal groups (5 and 7). Response: “Equal groups only.”",
          tell="“Try 2 groups, then 3, then 4.”", reveals="Works systematically. Skip if overloaded.", tools=[CT(12), {"k": "array", "rows": 3, "cols": 4}]),
    ],
    "exit": [
        N("In this problem we circle groups of 4.", "5 groups.", ["Circle 4 at a time.", "Count the circles: 5."], "Read the question aloud.", "Read aloud.",
          "Writing 20. Note it; do not correct now.", reveals="Divides by grouping."),
        N("In this problem we share candies.", "5 in each bag.", ["Share 15 into 3.", "5 each."], "Read the question aloud.", "Read aloud.",
          "Writing 12 (15 − 3). Note it for tomorrow.", reveals="Divides by sharing."),
    ],
})


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _sh(t, g, word="counters"):
    e = t // g
    return SC([f"Take {t} {word} (counters) and {g} paper rings.", "Deal 1 into each ring, again and again, until none are left.", f"Count 1 ring: {e}."],
              [f"Bar model: {t} on top, {g} equal parts below.", f"Write {e} in each part: {' + '.join([str(e)] * g)} = {t}."],
              f"“We know the number of groups ({g}). Sharing finds how many in each: {t} ÷ {g} = {e}.”", [SH(t, g), CT(t)])


def _gr(t, e, word="counters"):
    g = t // e
    return SC([f"Take {t} {word} (counters).", f"Scoop {e} at a time into a ring.", f"Count the rings: {g}."],
              [f"Number line 0 to {t}: jumps of {e}.", f"Count the jumps: {g}."],
              f"“We know the size of each group ({e}). Grouping finds how many groups: {t} ÷ {e} = {g}.”",
              [GR(t, e), {"k": "numberline", "from": 0, "to": t, "step": e, "labels": "all", "jumps": [[i, i + e, str(e)] for i in range(0, t, e)]}])


_add_support(L, {
    "prereq": [SC(["Make pairs of cubes. Add 1 pair at a time.", "Count all: 4, 6, 8, 10."], ["Number line: jumps of 2 from 4."], "“Counting in 2s adds 1 pair each time.”",
                  [CT(10, 2), {"k": "numberline", "from": 0, "to": 10, "step": 2, "labels": "all", "jumps": [[4, 6, "2"], [6, 8, "2"], [8, 10, "2"]]}]),
               SC(["Put 3, 3 and 2 counters in 3 rings.", "Line each ring up in a row. Is one row shorter? Yes."], ["Draw the 3 groups as rows of dots. Compare the rows."],
                  "“Equal groups all have the same number.”", [EG(3, 3)]),
               SC(["Make 3 towers of 5 cubes.", "Count in 5s: 15."], ["Draw 3 rings of 5 dots."], "“3 groups of 5 is 15.”", [EG(3, 5)])],
    "ido": [_sh(15, 5), _gr(15, 5)],
    "wedo": [_sh(12, 3), _gr(14, 2), _sh(30, 5), _gr(20, 5, "children")],
    "youdo": [_sh(10, 2), _gr(30, 6, "cubes"), _sh(18, 2), _gr(35, 5), _gr(40, 10, "cakes"), _sh(12, 4),
              SC(["Dana and 1 friend: 2 people. Give 2 children 16 counters.", "Deal 1 each, again and again.", "Count each pile: 8."],
                 ["Bar model: 16 on top, 2 equal parts.", "8 + 8 = 16."], "“Dana gets stickers too, so we share into 2.”", [SH(16, 2)]),
              SC(["Take 12 counters. Share into 2 rings, then 3, then 4, then 6.", "Write the number in each ring each time."],
                 ["Draw arrays: 2 rows of 6, 3 rows of 4, 4 rows of 3."], "“12 can make equal groups in many ways.”",
                 [CT(12), {"k": "array", "rows": 3, "cols": 4}, {"k": "array", "rows": 2, "cols": 6}])],
    "exit": [_gr(20, 4, "cubes"), _sh(15, 3, "sweets")],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply: 10 × 3.", steps=["3 groups of 10.", "Count in 10s: 10, 20, 30.", "Write 30."],
       point="10 × 3 is 3 groups of 10, so 3 tens: 30.", ell="Frame: “3 tens is ___.”", tier2="Use 3 rods.", watch="Writing 13. Response: “3 groups of 10.”",
       tools=[{"k": "bundles", "tens": 3, "ones": 0}],
       support=SC(["Lay 3 rods of 10. Count in 10s."], ["Draw 3 sticks. Count in 10s."], "“3 tens is 30.”", [EG(3, 10)])),
    gd(intro="In this box we count in 5s.", steps=["Read 15.", "Add 5: 20.", "Check: 20 + 5 = 25."],
       point="Counting in 5s adds 5 each time.", ell="Choral count in 5s.", tier2="Count hands of 5 fingers.", watch="Writing 16. Response: “Jump 5, not 1.”",
       tools=[{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[15, 20, "5"], [20, 25, "5"]]}],
       support=SC(["Show 3 hands of 5 fingers: 15. Add 1 hand: 20."], ["Number line in 5s: jump from 15 to 20."], "“Each hand is 5 more.”", [{"k": "hundred", "multiples": 5}])),
    gd(intro="In this box we describe equal groups.", steps=["Count the rings: 4 groups.", "Count 1 ring: 3 in each.", "Write 4 and 3."],
       point="Equal groups have a number of groups and the same number in each.", ell="Frame: “There are ___ groups. There are ___ in each.”", tier2="Touch each ring.",
       watch="Writing 12 for groups. Response: “Count the rings.”", tools=[EG(4, 3)],
       support=SC(["Make 4 rings with 3 counters in each.", "Count the rings, then 1 ring."], ["Draw 4 rings of 3 dots."], "“4 groups of 3.”", [EG(4, 3)])),
    gd(intro="In this box we add 36 + 27.", steps=["Tens: 30 + 20 = 50.", "Ones: 6 + 7 = 13.", "50 + 13 = 63."],
       point="13 ones is 1 ten and 3 ones, so 50 + 13 = 63.", ell="Frame: “36 plus 27 is ___.”", tier2="Use base 10.",
       watch="Writing 513. Response: “13 ones is 1 ten and 3 ones.”", tools=[{"k": "column", "op": "+", "a": 36, "b": 27, "mode": "steps"}],
       support=SC(["Build 36 and 27 with rods and cubes.", "Swap 10 cubes for 1 rod.", "Count: 6 rods and 3 cubes is 63."],
                  ["Number line: 36 + 20 = 56, + 4 = 60, + 3 = 63."], "“10 ones make 1 ten.”",
                  [{"k": "numberline", "from": 30, "to": 70, "step": 5, "labels": "all", "jumps": [[36, 56, "+20"], [56, 60, "+4"], [60, 63, "+3"]]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Division (sharing and grouping) is Grade 3 (3.OA.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 3 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all', 'jumps': [[15, 20, '5'], [20, 25, '5']]}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 groups, ___ in each.', correct_when='Says it (or points while the adult says it): 4 groups, 3 in each', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 27 with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 63'),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 8, 10', tool={'k': 'counters', 'n': 10, 'rows': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: not equal', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
    ],
    "ido": [
        dict(mode='build', prompt='Use the bar model to share 15 counters equally into 5 groups.', correct_when='Builds it: 15 altogether, 5 groups, 3 in each group. 15 ÷ 5 = 3.', tool={'k': 'barmodel', 'mode': 'share', 'total': 15, 'groups': 5, 'each': 3}),
        dict(mode='build', prompt='Use the bar model to show 15 counters into groups of 5.', correct_when='Builds it: 15 altogether, 3 groups, 5 in each group. 15 ÷ 5 = 3.', tool={'k': 'barmodel', 'mode': 'group', 'total': 15, 'each': 5, 'groups': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 3, 'each': 4}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'barmodel', 'mode': 'group', 'total': 14, 'each': 2, 'groups': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barmodel', 'mode': 'share', 'total': 30, 'groups': 5, 'each': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 20 ÷ 5 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 teams. Grouping.', tool={'k': 'barmodel', 'mode': 'group', 'total': 20, 'each': 5, 'groups': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 ÷ 2 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'share', 'total': 10, 'groups': 2, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 groups (fingers or the 5 card): 5 groups', tool={'k': 'barmodel', 'mode': 'group', 'total': 30, 'each': 6, 'groups': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 18 ÷ 2 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 2, 'each': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 groups (fingers or the 7 card): 7 groups', tool={'k': 'barmodel', 'mode': 'group', 'total': 35, 'each': 5, 'groups': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'group', 'total': 40, 'each': 10, 'groups': 4}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 12 ÷ 4 = 3.', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stickers on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 16 ÷ 2 = 8', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 2, 'each': 8}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): Any 3: 12 ÷ 2 = 6, 12 ÷ 3 = 4, 12 ÷ 4 = 3, 12 ÷ 6 = 2, 12 ÷ 1 = 12, 12 ÷ 12 = 1.', tool={'k': 'counters', 'n': 12}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 3 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5'),
    ],
})
