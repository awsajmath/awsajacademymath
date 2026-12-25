"""Kindergarten · Subtraction - finding the difference.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 8 teaching slides, worksheet (Mo and Fatima's
strawberries, Bilal and Joud's cakes, Tariq and Majid's crayons, Hamad has 4 more marbles than Khawla), TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: line the two groups up one
to one; the extra ones are the difference: “The difference between ___ and ___ is ___.” Pictures are our own: two
lined-up rows with names, cube towers side by side. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, diff_rows, towers, plain_row, mc,
                        fin, N, guide, learn_guide, warm_guide, CNT, CMP, wide3, side)
from defs._yb01 import take_row
from defs._k_w11 import tower

DIFF = lambda a, b, r="{B}": fr(f"The difference between {a} and {b} is {r}.")
NT = lambda a, b: {"k": "numbertrack", "from": 0, "to": max(a, b) + 2, "marker": min(a, b)}

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=34))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("circle", ("square", "tri", "circle"), "the circle (on the right)"),
    wcmp("smaller", [17, 12], 12),
    wtrack("What comes after 59?", [57, 58, 59, None], 60, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Subtraction_finding_the_difference", warm_h=30, check_h=48,
    tools=["counters", "numbertrack", "barmodel", "cube"],
    grade="Kindergarten",
    title="Subtraction - finding the difference",
    ican="I can line up 2 groups and find the difference.",
    ccss="K.OA.A.1, 1.OA.C.5",
    wrm="WRM Year 1 · Spring Block 2 · Step 8",
    student_intro="In this lesson we will find the difference. We line up 2 groups. The extra ones are the difference.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Cross out 2. How many are left?{vis(take_row(6, 2, s=24, gap=8))}{big("6 − 2 = {B}")}', a="4", slide="6 take away 2. 6 − 2 = ___"),
        dict(q=f'Which row has more?{vis(diff_rows(3, 5, names=("A", "B"), s=24, gap=6))}{choices(["A", "B"])}', a="B", slide="Which row has more: A or B?"),
        dict(q=f'Count on from 5.{big("5, 6, 7, {B}")}', a="8", slide="Count on: 5, 6, 7, ___"),
    ],
    intro=dict(
        vocab=[("difference", "how many more or how many fewer"), ("more", "the bigger group"), ("fewer", "the smaller group")],
        svg=diff_rows(3, 5, "apple", ("Mo", "Fatima"), s=54, mark=True, cols=("#d62828", "#4caf3a")),
        rule="Line up the 2 groups, one under the other. The extra ones are the difference.",
        stem="The difference between ___ and ___ is ___.",
    ),
    ido=[
        dict(prompt="Mo has 3 apples. Fatima has 5 apples. How many more does Fatima have?", svg=diff_rows(3, 5, "apple", ("Mo", "Fatima"), s=54, mark=True, cols=("#d62828", "#4caf3a")),
             work=fr("Fatima has {B} more than Mo.") + DIFF(5, 3), a="Fatima has 2 more than Mo. The difference between 5 and 3 is 2."),
    ],
    wedo=[
        dict(prompt="Bilal has 4 cookies. Joud has 8 cookies. How many fewer does Bilal have?", svg=diff_rows(4, 8, "cookie", ("Bilal", "Joud"), s=44),
             work=fr("Bilal has {B} fewer than Joud."), a="Bilal has 4 fewer than Joud."),
        dict(prompt="Find the difference.", svg=towers(4, 7, s=28),
             work=DIFF(7, 4) + big("7 − 4 = {B}"), a="3. 7 − 4 = 3."),
        dict(prompt="The difference between 11 and 4 is 7. Circle True or False.", svg=diff_rows(11, 4, names=("11", "4"), s=30, gap=6),
             work=TF, a="True. 11 − 4 = 7."),
        dict(prompt="Hamad has 6 marbles. Hamad has 2 more than Khawla. How many marbles does Khawla have?", svg=plain_row(6, "marble", s=44),
             work=fr("Khawla has {B} marbles."), a="4. 6 − 2 = 4."),
    ],
    youdo=[
        dict(stars=1, prompt="How many more stars are in row B?", svg=diff_rows(2, 4, "star", ("A", "B"), s=48),
             work=fr("{B} more"), a="B has 2 more."),
        dict(stars=1, prompt="How many fewer balls are in row B?", svg=diff_rows(5, 3, "ball", ("A", "B"), s=48),
             work=fr("{B} fewer"), a="B has 2 fewer."),
        dict(stars=1, prompt="Find the difference.", svg=diff_rows(3, 6, "counter", ("3", "6"), s=44, gap=8),
             work=DIFF(6, 3), a="3"),
        dict(stars=2, prompt="Find the difference.", svg=diff_rows(10, 7, names=("10", "7"), s=32, gap=6),
             work=DIFF(10, 7) + big("10 − 7 = {B}"), a="3. 10 − 7 = 3."),
        dict(stars=2, prompt="Circle the difference between 9 and 5.", svg=diff_rows(9, 5, names=("9", "5"), s=32, gap=6),
             work=mc(["4", "14", "5"]), a="a) 4"),
        dict(stars=2, wide=True, prompt="Tariq has 12 crayons. Majid has 15 crayons. Find the difference.", svg=diff_rows(12, 15, "crayon", ("Tariq", "Majid"), s=40, gap=4),
             work=DIFF(15, 12), a="3"),
        dict(stars=3, prompt="Hamad has 12 marbles. Hamad has 4 more than Khawla. How many marbles does Khawla have?", svg=plain_row(12, "marble", s=36, per=6),
             work=fr("Khawla has {B} marbles."), a="8. 12 − 4 = 8."),
        dict(stars=3, wide=True, prompt="The difference between 6 and 10 is 16. Circle True or False.", svg=diff_rows(6, 10, "counter", ("6", "10"), s=44, gap=8),
             work=TF + DIFF(10, 6), a="False. The difference is 4."),
    ],
    exit=[
        dict(wide=True, prompt="Mo has 5 cars. Ali has 9 cars. How many more does Ali have?", svg=diff_rows(5, 9, "car", ("Mo", "Ali"), s=32),
             work=fr("Ali has {B} more."), a="4"),
        dict(wide=True, prompt="The difference between 8 and 3 is 5. Circle True or False.", svg=diff_rows(8, 3, names=("8", "3"), s=36),
             work=TF, a="True. 8 − 3 = 5."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 8 · Subtraction - finding the difference"
L["guide_url"] = "https://drive.google.com/file/d/1mJUA-WVZQtNae2HBwLm8cXeHVxrGQNUf/view"
L["guide"] = guide(
    one="The difference is how many more (or fewer) one group has than another: line the groups up one to one and count the extra ones: “The difference between ___ and ___ is ___.”",
    dnm="the difference is only the EXTRA ones, not all of them (Mo 3, Fatima 5: the difference is 2, not 8). Finding the difference is subtraction: 5 − 3 = 2.",
    model="Two rows lined up one under the other (one to one), cube towers side by side, a number track to count on.",
    avoid="Column subtraction. Adding the two groups. Rows that are not lined up.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Take away: 6 − 2 = 4.", "Which row has more: B.", "Count on from 5: 8."],
    gate="if a child cannot say which group has more, compare 2 cube towers side by side first (instructional assistant pre-teach).",
    vocab=[("difference", "how many more or how many fewer"), ("more", "the bigger group"), ("fewer", "the smaller group")],
    words=["“Line them up, one under the other.”", "“Which ones have no partner?”", "“How many more? How many fewer?”",
           "“The difference between ___ and ___ is ___.”"],
    routine="Line up, match one to one, count the extra ones, say the stem. Choral, partner, on your own.",
    route=["Mo 3 apples, Fatima 5: line them up, match, 2 have no partner.", "Say it 2 ways: “Fatima has 2 more. Mo has 2 fewer.”",
           "Link: the difference between 5 and 3 is 2, and 5 − 3 = 2."],
    ido_watch=["<b>Counts all 8</b>: “We want only the extra ones. Which have no partner?”", "<b>Rows not lined up</b>: “Put one under each one.”"],
    talk="Partner A builds a cube tower, partner B builds a taller one. Stand them side by side. Say “The difference between ___ and ___ is ___.”",
    wedo_watch=["<b>Says “Bilal has 8 fewer”</b>: “Count only the cookies with no partner.”", "<b>Khawla has 8</b> (adds 2): “Hamad has MORE. So Khawla has fewer.”"],
    stuck="Use real cubes: build both towers, stand them side by side, snap off the extra cubes and count them.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and number tracks on the tables. Read each problem aloud.",
    skip="Protect: line up, count the extra ones, say the stem with groups to 10. Leave Tariq and Majid (12 and 15) and Hamad's marbles until this is secure.",
    exits=["Ali has 4 more than Mo. Shows: lines up and counts the extra ones.", "True: 8 − 3 = 5. Shows: judges a difference statement."],
    show="True or false: “The difference between 11 and 4 is 7.” (True: line up 11 and 4, 7 have no partner.)",
    stems="“The difference between ___ and ___ is ___.” “___ has ___ more than ___.” “___ has ___ fewer than ___.”",
    support="Cubes (two colors), counters, number tracks to 20, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; count on along a hundred square from 57.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find the difference between 2 groups.",
    point="When we line 2 groups up one to one, the ones with no partner are the extra ones: that is the difference. 5 and 3: 2 have no partner, so the difference is 2.",
    ell="Pre-teach difference, more, fewer. Gesture: hands level for the matched ones, then point to the extra ones: “the difference”.",
    student="“The difference between ___ and ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: 2 cube towers side by side, snap off the extra cubes, count them. Then the picture, then the sentence.",
    watch="Students who add the 2 groups. Response: “Are we putting them together, or finding the extra ones?”")

fin(L, {
    "prereq": [
        N("In this problem we take away 2.", "6 take away 2 leaves 4.", ["Count all: 6.", "2 are crossed out.", "Count the rest: 4."],
          "Frame: “6 take away 2 is 4.”", "6 real counters; take 2 away.", "Writing 8 (adding). Response: “Crossed out means take away.”",
          tools=[CNT(6)]),
        N("In this problem we find the row with more.", "Lined up, row B has 2 with no partner, so B has more.",
          ["Look at the rows lined up.", "Which row is longer? B.", "Circle B."], "Frame: “Row ___ has more.”",
          "Match the counters with a finger.", "Circling A. Response: “Which row goes further?”", tools=[CNT(8)]),
        N("In this problem we count on from 5.", "Start at 5, count on 3: 6, 7, 8.", ["Say 5.", "Count on: 6, 7, 8.", "Write 8."],
          "Choral count on.", "Point along a number track.", "Starting at 1. Response: “Start at 5.”", tools=[NT(5, 8)],
          stuck="Gate: if comparing groups is not secure, compare 2 cube towers side by side first."),
    ],
    "ido": [
        N("In this problem we find how many more apples Fatima has.", "Line them up: 3 apples have a partner, 2 do not. The 2 extra apples are the difference.",
          ["Line up Mo's and Fatima's apples.", "Match them one to one.", "Count the apples with no partner: 2.", "Say “Fatima has 2 more than Mo.”"],
          "Point to each pair: “partner, partner, partner”. Then “extra, extra”.", "Real cubes in 2 colors, lined up.",
          "Writing 8 (all the apples). Response: “Count only the extra ones.”",
          say="“Which apples have no partner?”", student="“The difference between 5 and 3 is 2.”", tools=[CMP(3, "Mo", 5, "Fatima")]),
    ],
    "wedo": [
        N("In this problem we find how many fewer cookies Bilal has.", "4 cookies have a partner. 4 of Joud's do not: Bilal has 4 fewer.",
          ["Match Bilal's cookies to Joud's.", "Count Joud's cookies with no partner: 4.", "Say “Bilal has 4 fewer than Joud.”"],
          "Partners: A points to pairs, B counts the extra ones. Frame: “Bilal has ___ fewer.”", "Cubes: build 4 and 8, snap off the extra.",
          "Writing 8. Response: “How many does Bilal NOT have?”", tools=[CMP(4, "Bilal", 8, "Joud")]),
        N("In this problem we compare 2 towers.", "Side by side, the tall tower has 3 extra cubes: the difference between 7 and 4 is 3, so 7 − 4 = 3.",
          ["Count each tower: 4 and 7.", "Look at the top of the short tower.", "Count the cubes above it: 3.", "Write 3 twice."],
          "Frame: “The difference between 7 and 4 is 3.”", "Build both towers; snap off the extra cubes.",
          "Writing 11. Response: “Are we adding the towers?”", tools=[CMP(4, "A", 7, "B")]),
        N("In this problem we check a difference.", "Line up 11 and 4: 7 have no partner. It is true: 11 − 4 = 7.",
          ["Match the 4 to 4 of the 11.", "Count the extra ones: 7.", "The sentence says 7: circle True."],
          "Thumbs up for true. Frame: “It is true. The difference is 7.”", "Count on from 4 to 11 on a number track: 7 jumps.",
          "Circling False without checking. Response: “Count the ones with no partner.”", tools=[NT(4, 11)]),
        N("In this problem Hamad has 2 more than Khawla.", "Hamad has MORE, so Khawla has fewer: 6 − 2 = 4.",
          ["Hamad has 6.", "Hamad has 2 more, so Khawla has 2 fewer.", "Cross out 2: 4 left.", "Write 4."],
          "Pre-teach “more than”. Frame: “Khawla has ___ marbles.”", "Build Hamad's 6 cubes. Snap off 2 for the extra.",
          "Writing 8 (adds 2). Response: “Who has more, Hamad or Khawla?”", tools=[CMP(6, "Hamad", "?", "Khawla")]),
    ],
    "youdo": [
        N("In this problem we find how many more stars row B has.", "Line them up: 2 stars in B have no partner.",
          ["1. Match the stars one to one.", "2. Count the stars with no partner.", "3. Write 2."], "Frame: “B has ___ more.”",
          "Put a counter on each star.", "Writing 6. Response: “Count only the extra ones.”", tell="“Look for stars with no partner.”", tools=[CMP(2, "A", 4, "B")]),
        N("In this problem we find how many fewer balls row B has.", "A has 2 balls with no partner, so B has 2 fewer.",
          ["1. Match the balls.", "2. Count the extra balls in A: 2.", "3. Write 2."], "Frame: “B has ___ fewer.”",
          "Cubes: 5 and 3.", "Writing 3. Response: “How many does B NOT have?”", tell="“The extra ones are in row A.”", tools=[CMP(5, "A", 3, "B")]),
        N("In this problem we compare 2 towers.", "The tall tower has 3 extra cubes: the difference is 3.",
          ["1. Count each tower: 3 and 6.", "2. Count the cubes above the short one.", "3. Write 3."], "Frame: “The difference between 6 and 3 is 3.”",
          "Build the towers.", "Writing 9. Response: “Not all of them. The extra ones.”", tell="“Look above the short tower.”", tools=[CMP(3, "A", 6, "B")]),
        N("In this problem we find the difference between 10 and 7.", "★★ 3 counters have no partner: 10 − 7 = 3.",
          ["1. Match the 7 to 7 of the 10.", "2. Count the extra: 3.", "3. Write 3 twice."], "Frame: “The difference between 10 and 7 is 3.”",
          "Count on from 7 to 10: 3 jumps.", "Writing 17. Response: “Are we adding?”", tell="“The difference is a subtraction.”", tools=[NT(7, 10)]),
        N("In this problem we circle the difference.", "★★ 9 and 5: 4 have no partner (an assessment format: circle 1 answer).",
          ["1. Match the 5 to 5 of the 9.", "2. Count the extra: 4.", "3. Circle a) 4."], "Read the choices aloud.",
          "Count on from 5 to 9.", "Circling 14 (adds). Response: “Difference means the extra ones.”", tell="“Only 1 answer is right.”", tools=[NT(5, 9)]),
        N("In this problem Tariq and Majid have crayons.", "★★ 12 have a partner, 3 of Majid's do not: the difference is 3.",
          ["1. Match Tariq's crayons to Majid's.", "2. Count Majid's crayons with no partner.", "3. Write 3."], "Frame: “The difference between 15 and 12 is 3.”",
          "Count on from 12 to 15 on a number track.", "Writing 27. Response: “Count the extra crayons.”", tell="“The rows are lined up. Look at the end.”",
          tools=[CMP(12, "Tariq", 15, "Majid")]),
        N("In this problem Hamad has 4 more than Khawla.", "★★★ Hamad has more, so Khawla has 4 fewer: 12 − 4 = 8.",
          ["1. Hamad has 12.", "2. Khawla has 4 fewer.", "3. Cross out 4 marbles: 8 left. Write 8."], "Frame: “Khawla has ___ marbles.”",
          "12 cubes; snap off 4.", "Writing 16. Response: “Who has more?”", tell="“Hamad has more than Khawla.”",
          reveals="Finds a missing amount from the difference. Skip if overloaded.", tools=[CMP(12, "Hamad", "?", "Khawla")]),
        N("In this problem we check a difference.", "★★★ 10 and 6: 4 cubes are extra, not 16. 16 is 6 + 10.",
          ["1. Look above the short tower.", "2. Count the extra cubes: 4.", "3. Circle False. Write 4."], "Frame: “It is false. The difference is 4.”",
          "Build 6 and 10 with cubes.", "Circling True. Response: “Is 16 the extra cubes?”", tell="“Difference is not adding.”",
          reveals="Knows the difference is not the total. Skip if overloaded.", tools=[CMP(6, "A", 10, "B")]),
    ],
    "exit": [
        N("In this problem we find how many more cars Ali has.", "Line them up: 4 cars have no partner.", ["Match the cars.", "Count the extra ones: 4."],
          "Read the problem aloud.", "Allow cubes; no prompting.", "Writing 14. Note it for tomorrow.", reveals="4. Lines up and counts the extra ones."),
        N("In this problem we check a difference.", "8 and 3: 5 have no partner, so it is true.", ["Match 3 to 3.", "Count the extra: 5.", "Circle True."],
          "Read the sentence aloud.", "No prompting.", "Circling False. Note it for tomorrow.", reveals="True. Judges a difference statement (8 − 3 = 5)."),
    ],
})
wide3(L)
# the first ★★ stays on the main sheet: the compact multiple-choice item goes first (test format practised on the sheet)
L["youdo"][3], L["youdo"][4] = L["youdo"][4], L["youdo"][3]

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
import html as _html, json as _json
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def KAY(tiny, more):
    """Hamad has `more` more than Khawla: the difference is known, Khawla is the unknown."""
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": tiny}, {"label": "Khawla", "value": "?"}], "diff": more, "answer": tiny - more}


# Hamad / Khawla: the tool had the difference as the unknown; Khawla's amount is the unknown
for i, (t, m) in [(L["wedo"][3], (6, 2)), (L["youdo"][6], (12, 4))]:
    old = _html.escape(_json.dumps([CMP(t, "Hamad", "?", "Khawla")]))
    assert old in str(i["guide"]), t
    i["guide"] = str(i["guide"]).replace(old, _html.escape(_json.dumps([KAY(t, m)])))
# exit: no tools yet
L["exit"][0]["guide"] = _gd(tools=[CMP(5, "Mo", 9, "Ali")]) + str(L["exit"][0]["guide"])
L["exit"][1]["guide"] = _gd(tools=[CMP(8, "A", 3, "B")]) + str(L["exit"][1]["guide"])

TW = lambda a, b: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "A", "len": a, "color": "red"}, {"name": "B", "len": b, "color": "blue"}]}
TRK = lambda a, b: {"k": "numbertrack", "from": a, "to": b, "marker": a}


def D(a, b, la, lb, say, thing="cubes", extra=()):
    """line up a and b one to one; the extra ones are the difference."""
    big_, small = max(a, b), min(a, b)
    return S(["Build a tower of " + str(a) + " " + thing + " and a tower of " + str(b) + ".", "Stand them side by side.", "Snap off the extra cubes on the tall tower. Count: " + str(big_ - small) + "."],
             ["Draw " + str(a) + " dots in a row and " + str(b) + " dots under them.", "Join each dot to a partner.", "Ring the dots with no partner: " + str(big_ - small) + "."],
             say, [CMP(a, la, b, lb), TRK(small, big_), *extra])


add_support(L, {
    "prereq": [
        S(["Put 6 counters in a row.", "Take 2 away. Count the rest: 4."], ["Draw 6 dots.", "Cross out 2. Count the rest: 4."], "“6 take away 2 leaves 4.”", [CNT(6), {"k": "numbertrack", "from": 6, "to": 0, "marker": 6}]),
        S(["Make a row of 3 cubes and a row of 5 under it.", "Match them. Row B has 2 with no partner."], ["Draw 3 dots over 5 dots.", "Join partners. Ring the longer row."], "“The row with extra ones has more.”",
          [CMP(3, "A", 5, "B")]),
        S(["Hold 5 in your head. Put out 3 more cubes.", "Touch each one: 6, 7, 8."], ["Draw the track 5, 6, 7, ___.", "Jump on 1 box: 8."], "“Start at 5. Count on.”", [{"k": "numbertrack", "from": 5, "to": 10, "marker": 7, "hide": [8]}]),
    ],
    "ido": [
        D(3, 5, "Mo", "Fatima", "“3 apples have a partner. 2 do not. Fatima has 2 more.”"),
    ],
    "wedo": [
        D(4, 8, "Bilal", "Joud", "“Joud's 4 extra cookies are the difference: Bilal has 4 fewer.”"),
        D(4, 7, "A", "B", "“Look above the short tower: 3 extra cubes. 7 − 4 = 3.”", extra=[TW(4, 7)]),
        D(11, 4, "11", "4", "“7 have no partner, so the sentence is true.”"),
        S(["Build Hamad's tower of 6 cubes.", "Hamad has 2 more, so snap off 2.", "Khawla's tower is what is left: 4."], ["Draw 6 dots for Hamad.", "Cross out 2 extra dots. Count: 4."],
          "“Hamad has more. Take the 2 extra away to find Khawla: 4.”", [KAY(6, 2), {"k": "numbertrack", "from": 6, "to": 0, "marker": 6}]),
    ],
    "youdo": [
        D(2, 4, "A", "B", "“2 stars in row B have no partner: 2 more.”"),
        D(5, 3, "A", "B", "“2 balls in row A have no partner, so B has 2 fewer.”"),
        D(3, 6, "A", "B", "“3 extra cubes above the short tower: the difference is 3.”", extra=[TW(3, 6)]),
        D(9, 5, "9", "5", "“4 have no partner. The difference is 4, not 14.”"),
        D(10, 7, "10", "7", "“3 have no partner: 10 − 7 = 3.”"),
        D(12, 15, "Tariq", "Majid", "“12 crayons have partners. Majid's 3 extra are the difference.”", thing="cubes (crayons)"),
        S(["Build Hamad's tower of 12 cubes.", "Hamad has 4 more, so snap off 4.", "Khawla's tower is what is left: 8."], ["Draw 12 dots for Hamad.", "Cross out 4 extra dots. Count: 8."],
          "“Hamad has more. Take the 4 extra away to find Khawla: 8.”", [KAY(12, 4), {"k": "numbertrack", "from": 12, "to": 0, "marker": 12}]),
        D(6, 10, "A", "B", "“4 extra cubes, not 16. 16 is both towers added.”", extra=[TW(6, 10)]),
    ],
    "exit": [
        D(5, 9, "Mo", "Ali", "“4 cars have no partner: Ali has 4 more.”"),
        D(8, 3, "8", "3", "“5 have no partner, so it is true: 8 − 3 = 5.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count cubes.", steps=["Touch each cube.", "Say one number for each cube.", "Write 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 cubes.”", tier2="Build the tower with real cubes.",
        watch="Counting a cube twice. Response: “Touch each cube once.”", tools=[{"k": "objects", "kind": "cube", "n": 6, "color": "red"}],
        support=S(["Build a tower of 6 cubes.", "Take each cube off as you count: 1 to 6."], ["Draw 6 squares in a tower.", "Check off each as you count."], "“The last number tells how many.”",
                  [{"k": "objects", "kind": "cube", "n": 6, "color": "red"}])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"], "hideNames": True}],
        support=S(["Hold a square, a triangle and a circle tile.", "Feel for corners. The circle has none."], ["Draw the 3 shapes.", "Dot the corners. Ring the one with none."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Find 17 and 12 on a track.", "12 comes first.", "Circle 12."],
        point="Both have 1 ten. 12 has 2 ones, 17 has 7 ones, so 12 is smaller.", ell="Frame: “12 is smaller than 17.”", tier2="Build 12 and 17 with cubes.",
        watch="Circling 17. Response: “Which has fewer ones?”", tools=[{"k": "compare", "a": 17, "b": 12}, {"k": "numbertrack", "from": 10, "to": 20}],
        support=S(["Build 12: a full ten frame and 2. Build 17: a full ten frame and 7.", "Compare the ones: 2 is fewer."], ["Draw 2 cube towers: 12 and 17.", "Ring the shorter: 12."],
                  "“Same tens. Fewer ones makes 12 smaller.”", [{"k": "tenframe", "frames": 2, "count": 10, "count2": 2}, {"k": "compare", "a": 17, "b": 12}])),
    _gd(intro="In this box we find the number after 59.", steps=["Read 57, 58, 59.", "After 59 comes a new ten: 60.", "Write 60."],
        point="After 9 ones we make a new ten: 5 tens and 9, then 6 tens.", ell="Frame: “After 59 comes 60.”", tier2="Count on along a hundred square from 57.",
        watch="Writing 50 or 510. Response: “5 tens and 9 ones, 1 more makes 6 tens.”", tools=[{"k": "numbertrack", "from": 56, "to": 61, "hide": [60], "marker": 59}],
        support=S(["Show 5 tens and 9 ones.", "Add 1 one: 10 ones make a new ten. 6 tens: 60."], ["Draw the track 57, 58, 59, ___.", "Jump on 1: 60."], "“1 more than 59 is 60.”",
                  [{"k": "bundles", "tens": 5, "ones": 9}, {"k": "hundred", "window": [51, 70], "shade": [59]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The difference is a COMPARISON: line the 2 groups up 1 to 1 and count the ones with no partner (planned matchline,
# the lesson's "line up 2 groups") first; the two cube towers side by side (snap off the extra cubes; built) second;
# the bar model compare (the same extra as a "?" bar, the bridge to 5 - 3 = 2) third. "Hamad has 2 more than Khawla":
# the bar model with Khawla's bar as the "?" first.
from lessons import set_best, set_support_tools  # noqa: E402
ML = lambda a, b, ka="counter", kb=None: {"k": "matchline", "a": a, "b": b, "kind_a": ka, "kind_b": kb or ka, "spread": "even"}
TW = lambda a, b: {"k": "cube", "towers": [a, b]}
BC = lambda la, a, lb, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?", "answer": abs(a - b)}
DIF = lambda la, a, lb, b, kind="counter": [ML(a, b, kind), TW(a, b), BC(la, a, lb, b)]
MORE = lambda big, d: [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": big}, {"label": "Khawla", "value": "?"}], "diff": d, "answer": big - d}, TW(big, big - d), {"k": "numberline", "from": 0, "to": max(10, big + 1), "jumps": [[big - i, big - i - 1, ""] for i in range(d)], "marks": [big, {"at": big - d, "show": "?", "answer": big - d}]}]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "compare", "a": 17, "b": 12}, {"k": "tenframe", "frames": 2, "count": 10, "count2": 2}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}],
        [{"k": "numbertrack", "from": 56, "to": 61, "hide": [60], "marker": 59}, {"k": "bundles", "tens": 5, "ones": 9}, {"k": "hundred", "window": [51, 70], "shade": [59], "hide": [60]}],
    ],
    "prereq": [
        [{"k": "counters", "n": 6, "rows": 6}, {"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[6, 5, ""], [5, 4, ""]]}],
        [ML(3, 5, "cube"), TW(3, 5), {"k": "compare", "a": 3, "b": 5}],
        [{"k": "numbertrack", "from": 5, "to": 10, "marker": 7, "hide": [8]}, {"k": "cube", "towers": [5, 3]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[5, 6, "+1"], [6, 7, "+1"], [7, 8, "+1"]]}],
    ],
    "ido": [DIF("Mo", 3, "Fatima", 5, "apple")],
    "wedo": [DIF("Bilal", 4, "Joud", 8, "cookie"), DIF("A", 4, "B", 7), DIF("11", 11, "4", 4), MORE(6, 2)],
    "youdo": [DIF("A", 2, "B", 4, "star"), DIF("A", 5, "B", 3, "ball"), DIF("A", 3, "B", 6), DIF("9", 9, "5", 5), DIF("10", 10, "7", 7),
              [BC("Tariq", 12, "Majid", 15), TW(12, 15), {"k": "numberline", "from": 10, "to": 16, "labels": "all", "jumps": [[12, 13, ""], [13, 14, ""], [14, 15, ""]]}],
              MORE(12, 4), DIF("A", 6, "B", 10)],
    "exit": [DIF("Mo", 5, "Ali", 9, "car"), DIF("8", 8, "3", 3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 6}, {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 2}, TW(12, 17)),
        ({"k": "bundles", "tens": 5, "ones": 9}, {"k": "numbertrack", "from": 57, "to": 60, "hide": [60]}),
    ],
    "prereq": [({"k": "counters", "n": 6, "rows": 6}, {"k": "numbertrack", "from": 6, "to": 0, "marker": 6}), (TW(3, 5), ML(3, 5, "cube")), ({"k": "cube", "towers": [5, 3]}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 7})],
    "ido": [(TW(3, 5), ML(3, 5, "apple"))],
    "wedo": [(TW(4, 8), ML(4, 8, "cookie")), (TW(4, 7), ML(4, 7)), (TW(11, 4), ML(11, 4)), (TW(6, 4), {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 5, ""], [5, 4, ""]], "marks": [6, 4]})],
    "youdo": [(TW(2, 4), ML(2, 4, "star")), (TW(5, 3), ML(5, 3, "ball")), (TW(3, 6), ML(3, 6)), (TW(9, 5), ML(9, 5)), (TW(10, 7), ML(10, 7)),
              (TW(12, 15), ML(12, 15)), (TW(12, 8), {"k": "numberline", "from": 0, "to": 13, "jumps": [[12, 11, ""], [11, 10, ""], [10, 9, ""], [9, 8, ""]], "marks": [12, 8]}), (TW(6, 10), ML(6, 10))],
    "exit": [(TW(5, 9), ML(5, 9, "car")), (TW(8, 3), ML(8, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the circle.', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 12], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'compare', 'a': 17, 'b': 12}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[59, 60, 61], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numbertrack', 'from': 56, 'to': 61, 'hide': [60], 'marker': 59}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 6, 'rows': 6}),
        dict(mode='point', prompt='Point to the row that has more.', at=2, correct_when='Points to B', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'cube', 'kind_b': 'cube', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'marker': 7, 'hide': [8]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Fatima has 2 more than Mo. The difference between 5 and 3 is 2.', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'apple', 'kind_b': 'apple', 'spread': 'even'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Bilal has 4 fewer than Joud.', tool={'k': 'matchline', 'a': 4, 'b': 8, 'kind_a': 'cookie', 'kind_b': 'cookie', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 7 − 4 = 3.', tool={'k': 'matchline', 'a': 4, 'b': 7, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 11 − 4 = 7.', tool={'k': 'matchline', 'a': 11, 'b': 4, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many marbles with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 6 − 2 = 4.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Hamad', 'value': 6}, {'label': 'Khawla', 'value': '?'}], 'diff': 2, 'answer': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): B has 2 more.', tool={'k': 'matchline', 'a': 2, 'b': 4, 'kind_a': 'star', 'kind_b': 'star', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): B has 2 fewer.', tool={'k': 'matchline', 'a': 5, 'b': 3, 'kind_a': 'ball', 'kind_b': 'ball', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'matchline', 'a': 3, 'b': 6, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): a) 4', tool={'k': 'matchline', 'a': 9, 'b': 5, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 10 − 7 = 3.', tool={'k': 'matchline', 'a': 10, 'b': 7, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Tariq', 'value': 12}, {'label': 'Majid', 'value': 15}], 'diff': '?', 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many marbles with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 12 − 4 = 8.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Hamad', 'value': 12}, {'label': 'Khawla', 'value': '?'}], 'diff': 4, 'answer': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The difference is 4.', tool={'k': 'matchline', 'a': 6, 'b': 10, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'matchline', 'a': 5, 'b': 9, 'kind_a': 'car', 'kind_b': 'car', 'spread': 'even'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 8 − 3 = 5.', tool={'k': 'matchline', 'a': 8, 'b': 3, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
    ],
})
