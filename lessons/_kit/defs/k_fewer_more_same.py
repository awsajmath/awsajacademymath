"""Kindergarten · Fewer, more, same.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 11 teaching slides, worksheet, instructional assistant pre-teach and its
Guide D teaching guide (Curriculum Hub). Compare 2 groups by matching one to one: line them up from the left; the
row that sticks out has more, the other has fewer; if every one has a partner they are the same. Count to check.
Not by how spread out a group looks. Pictures are our own: named rows of cubes lined up from the left, boxes of
balls and stars, ten frames to draw in. K: at most 2 sentences per problem, words in pick boxes. Year build yb51."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, nc, W, finish,
                        kcompare, kboxes, kbox, krow, tf_blank)
from defs._yb18 import towers

CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
CT = lambda n: {"k": "counters", "n": n}
TF = lambda n: {"k": "tenframe", "count": n}
FMS = choices(["fewer", "more", "same"])

from defs._k_picfix import numcards  # noqa: E402

WARM4 = [
    Wm(wq("Count the stars. Write how many.", kbox("star", 6, w=260, h=110, s=44), "{B}"), "6", "Count the stars.", "Counting", "fluency"),
    Wm(wq("Circle the number 7.", numcards([1, 7, 4])), "7", "Circle the number 7.", "Numbers", "last week"),
    Wm(wq("Count the cubes.", krow("cube", 8, s=40), "{B}"), "8", "Count the cubes.", "Counting", "last month"),
    Wm(wq("4 balls. 1 more comes. How many now?", kbox("ball", 4, w=240, h=100, s=44), "{B}"), "5", "4 balls and 1 more. How many now?", "1 more", "last term"),
]

L = dict(
    id="K_Fewer_more_same", warm_h=30, check_h=46,
    tools=["compare", "counters", "tenframe", "objects"],
    grade="Kindergarten",
    title="Fewer, more, same",
    ican="I can say which group has fewer, more or the same.",
    ccss="K.CC.C.6",
    wrm="WRM Year 1 · Autumn Block 1 · Step 11",
    prereq=[
        dict(q=wq("Count the cubes.", krow("cube", 5, s=48), "{B}"), a="5", slide="Count the cubes."),
        dict(q=wq("Circle the box with 3 balls.", kboxes(("ball", 3), ("ball", 5))), a="A", slide="Which box has 3 balls?"),
        dict(q=f'Which number is bigger? Circle it.{choices([2, 5])}', a="5", slide="Which is bigger: 2 or 5?"),
    ],
    intro=dict(
        vocab=[("more", "the group with extra"), ("fewer", "the group with not as many"), ("same", "each one has a partner")],
        svg=kcompare([("Ali", 5), ("Sara", 7)], s=54),
        rule="Line them up. Match them. The row with extra has more. The other row has fewer.",
        stem="___ has more. ___ has fewer. They have the same.",
    ),
    ido=[
        dict(prompt="Ali has 5 cubes. Sara has 7 cubes. Circle the word.", svg=kcompare([("Ali", 5), ("Sara", 7)], s=50),
             work=fr("Ali has ...") + choices(["fewer", "more"]), a="fewer",
             notes="Match each cube of Ali's with one of Sara's. Sara has 2 with no partner, so Sara has more. Ali has fewer."),
        dict(prompt="Omar has 4 cubes. Huda has 4 cubes. Circle the word.", svg=kcompare([("Omar", 4), ("Huda", 4)], s=50), work=FMS, a="same",
             notes="Every cube has a partner. Nothing sticks out. They have the same."),
        dict(prompt="Mona has 3 cubes. Draw more cubes for Khalid.", svg=kcompare([("Mona", 3), ("Khalid", 0, 6)], s=50), a="4, 5 or 6 cubes",
             notes="More than 3: draw 3 to match, then 1 more (or 2 or 3). Count: 4 is more than 3."),
    ],
    wedo=[
        dict(prompt="Circle the box with more balls.", svg=kboxes(("ball", 5), ("ball", 8)), a="B (8)",
             notes="Count each box: 5 and 8. 8 is more. Spread out is not the same as more: count."),
        dict(prompt="Noor has 3 stars. Rami has 3 stars. Circle the word.", svg=kcompare([("Noor", 3), ("Rami", 3)], kind="star", s=50), work=FMS, a="same",
             notes="Match: every star has a partner. Same."),
        dict(prompt="Yousef has 6 candies. Draw 6 counters.", svg=tf_blank(0, cell=60), a="6 counters in the ten frame",
             notes="Fill the top row with 5, then 1 more. Count: 6."),
        dict(prompt="Who has fewer candies? Circle the name.", svg=kcompare([("Khalid", 9), ("Yousef", 6)], kind="sweet", s=44), work=choices(["Khalid", "Yousef"]), a="Yousef",
             notes="Match them. Khalid has 3 with no partner: Khalid has more. Yousef has fewer."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the box with more stars.", svg=kboxes(("star", 4), ("star", 7)), a="B (7)"),
        dict(stars=1, prompt="Ali has 6 cubes. Sara has 3 cubes. Circle the word.", svg=kcompare([("Ali", 6), ("Sara", 3)], s=48),
             work=fr("Sara has ...") + choices(["fewer", "more"]), a="fewer"),
        dict(stars=1, prompt="Circle the word.", svg=kcompare([("Omar", 5), ("Huda", 5)], kind="ball", s=48), work=FMS, a="same"),
        dict(stars=2, prompt="Circle the box with fewer apples.", svg=kboxes(("apple", 8), ("apple", 6)), a="B (6)"),
        dict(stars=2, prompt="Ali has 4 cubes. Draw more cubes for you.", svg=kcompare([("Ali", 4), ("Me", 0, 7)], s=48), a="5, 6 or 7 cubes"),
        dict(stars=2, prompt="Omar has 7 counters. Draw fewer counters.", svg=tf_blank(0, cell=60), a="0 to 6 counters"),
        dict(stars=3, prompt="Hamad has more than 3 cubes. Hamad has fewer than 6 cubes. How many cubes could Hamad have?", svg=krow("cube", 3, s=48), work=big("{B}"), a="4 or 5"),
        dict(stars=3, wide=True, prompt="Circle all the boxes with fewer than 5 balls.", svg=kboxes(("ball", 3), ("ball", 7), ("ball", 2)), a="A and C"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the box with fewer balls.", svg=kboxes(("ball", 6), ("ball", 9)), a="A (6)"),
        dict(wide=True, prompt="Ali has 5 cubes. Sara has 5 cubes. Circle the word.", svg=kcompare([("Ali", 5), ("Sara", 5)], s=46), work=FMS, a="same"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 groups. We say fewer, more or the same."
finish_warm(L, WARM4, "Point to each star as you count; show 7 on fingers; count the cubes from the bottom; add 1 real ball or counter and count again.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 11 · Fewer, more, same"
L["guide_url"] = "https://drive.google.com/file/d/1mmyUW0amxkEb4OylZWqPc40puo8FXr5B/view"
L["guide"] = guide(
    one="We compare 2 groups by matching them one to one: “Sara has more. Ali has fewer.” If every one has a partner, they have the same.",
    dnm="match or line up from the left; do not judge by how long or spread out a group looks. Count to check.",
    model="2 named rows of cubes lined up from the left, one under the other.",
    avoid="Greater than, less than and the signs (a later step). Comparing more than 2 groups at once (except the ★★★ circle all).",
    strands=["counting (fluency)", "numbers (last week)", "counting (last month)", "1 more (last term)"],
    checks=["Counts 5 cubes.", "Finds the box with 3.", "5 is bigger than 2."],
    gate="if a student cannot count a group to 10, stop: count real cubes in a line, touching each one.",
    vocab=[("more", "the group with extra"), ("fewer", "the group with not as many"), ("same", "each one has a partner")],
    words=["“Line them up. Match them.”", "“Which row has extra?”", "“Does every one have a partner?”", "“Count to check.”"],
    routine="Line up → match one to one → find the extra → say the stem → count to check.",
    route=["2 rows of real cubes: match them; Sara has more.", "Same: every cube has a partner.", "Draw more than 3.",
           "Boxes: count both; spread out is not more.", "Fewer: who has not as many?"],
    ido_watch=["<b>Chooses the longer row with bigger gaps:</b> “Line them up. Match.”", "<b>Says “less” for fewer:</b> “We say fewer cubes.”"],
    talk="Partner A builds a row of cubes; partner B builds a row with more (or fewer). They match and say the stem.",
    wedo_watch=["<b>Draws too many in the ten frame:</b> “Count as you draw: stop at 6.”", "<b>Names the one with more as fewer:</b> “Who has extra?”"],
    stuck="Give real cubes; match the 2 rows with a finger on each.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Cubes on every table.",
    skip="Protect: match 2 rows and say more, fewer or same. Leave the ★★★ “more than 3 and fewer than 6” until the words are secure.",
    exits=["Box with fewer (6 and 9): counts or matches.", "5 and 5: same."],
    show="Show 5 cubes spread out and 7 close together. “Which has more? How do you know?”",
    stems="“___ has more.” “___ has fewer.” “They have the same.”",
    support="Cubes, counters, ten frames, real objects to line up.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: more, fewer, same.",
                      point="Matching one to one shows which group has extra: the extra ones mean more, so the other group has fewer.",
                      ell="Hold up 2 rows of cubes. Point to the extra: “more”. Point to the other row: “fewer”. Students echo with gestures (arms wide, arms close).",
                      student="“Sara has more. Ali has fewer.” Choral, partner, on your own.",
                      tier2="Real cubes on a 2-row mat; match each cube with a finger.",
                      watch="Students who choose the longer-looking row. Response: “Line them up and match.”")

attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "Touch each cube once: 5.", ["Touch and count.", "Write 5."], "Frame: “There are 5.”", "Real cubes.",
          "Counting a cube twice. Response: “Touch each one once.”", tools=[CT(5)]),
        N("In this problem we find 3.", "Count each box; A has 3.", ["Count A: 3.", "Circle A."], "Frame: “A has 3.”", "Point to each ball.",
          "Circling B. Response: “Count again.”", tools=[CT(3)]),
        N("In this problem we find the bigger number.", "5 comes after 2 when we count, so 5 is bigger.", ["Count to 5: 2 comes first.", "Circle 5."],
          "Frame: “5 is bigger.”", "Show 2 and 5 cubes.", "Circling 2. Response: “Which tower is taller?”", stuck="Gate: if counting to 10 is not secure, count real cubes first.", tools=[CMP(2, 5)]),
    ],
    "ido": [
        N("In this problem we match 2 rows.", "When we match, Sara has 2 cubes with no partner, so Sara has more and Ali has fewer.",
          ["Line up.", "Match each cube.", "Sara has extra.", "Ali has fewer."], "Gesture: arms wide = more, close = fewer. Echo.", "Real cubes in 2 rows.",
          "Circling more. Response: “Who has extra?”", say="“Line them up. Match them.”", student="“Ali has fewer.”", tools=[CMP(5, 7)]),
        N("In this problem the rows match.", "Every cube has a partner: same.", ["Match each cube.", "No extra.", "Same."], "Frame: “They have the same.”", "Real cubes.",
          "Circling more. Response: “Does one have extra?”", tools=[CMP(4, 4)]),
        N("In this problem we draw more.", "Match 3, then draw extra: more than 3.", ["Draw 3 to match.", "Draw 1 more.", "Count: 4."], "Frame: “Khalid has more.”",
          "Build with cubes first.", "Drawing 3. Response: “Is that more or the same?”", tools=[CT(4)]),
    ],
    "wedo": [
        N("In this problem we count 2 boxes.", "8 is more than 5. Spread out does not mean more.", ["Count A: 5.", "Count B: 8.", "Circle B."], "Partner A counts A; B counts B.",
          "Move counters into 2 rows.", "Circling the box that looks bigger. Response: “Count to check.”", tools=[CMP(5, 8)]),
        N("In this problem the stars match.", "Every star has a partner: same.", ["Match.", "No extra.", "Same."], "Frame: “They have the same.”", "Real stickers.",
          "Circling more. Response: “Is there an extra star?”", tools=[CMP(3, 3)]),
        N("In this problem we draw 6.", "Top row 5, then 1 more: 6.", ["Draw 5 on top.", "Draw 1 below.", "Count: 6."], "Count aloud as you draw.", "Real counters on a frame.",
          "Drawing 7. Response: “Count as you draw.”", tools=[TF(6)]),
        N("In this problem we find fewer.", "Khalid has 3 extra, so Yousef has fewer.", ["Match.", "Khalid has extra.", "Circle Yousef."], "Frame: “Yousef has fewer.”", "Real counters.",
          "Circling Khalid. Response: “Who has extra? The other has fewer.”", tools=[CMP(9, 6)]),
    ],
    "youdo": [
        N("In this problem we find more.", "7 is more than 4.", ["Count A: 4.", "Count B: 7.", "Circle B."], "Frame: “B has more.”", "Counters in 2 rows.",
          "Circling A. Response: “Count both.”", tell="“Count each box.”", tools=[CMP(4, 7)]),
        N("In this problem we say fewer.", "Ali has 3 extra, so Sara has fewer.", ["Match.", "Ali has extra.", "Sara: fewer."], "Frame: “Sara has fewer.”", "Real cubes.",
          "Circling more. Response: “Who has extra?”", tell="“Line them up.”", tools=[CMP(6, 3)]),
        N("In this problem the rows match.", "5 and 5: same.", ["Match.", "Same."], "Frame: “They have the same.”", "Real balls.",
          "Circling more. Response: “Is there an extra?”", tell="“Does every one have a partner?”", tools=[CMP(5, 5)]),
        N("In this problem we find fewer.", "6 is fewer than 8.", ["Count A: 8.", "Count B: 6.", "Circle B."], "Pre-teach “fewer”.", "Counters in 2 rows.",
          "Circling A (more). Response: “Fewer means not as many.”", tell="“Fewer, not more.”", tools=[CMP(8, 6)]),
        N("In this problem we draw more.", "Match 4, then draw extra.", ["Draw 4.", "Draw 1 more or 2 more.", "Count."], "Frame: “I have more.”", "Build with cubes.",
          "Drawing 4. Response: “Is that more?”", tell="“Draw extra.”", tools=[CT(5)]),
        N("In this problem we draw fewer.", "Fewer than 7: 6 or less.", ["Draw 1 at a time.", "Stop before 7.", "Count."], "Frame: “I drew fewer.”",
          "Real counters.", "Drawing 7 or more. Response: “Is that fewer than 7?”", tell="“Stop before 7.”", tools=[TF(7)]),
        N("In this problem we use 2 clues.", "More than 3 and fewer than 6: 4 or 5.", ["After 3: 4, 5, 6.", "Before 6: 4 or 5."], "Frame: “Hamad could have 4.”",
          "Number track 1 to 10.", "Writing 6. Response: “Is 6 fewer than 6?”", tell="“Both clues must be true.”", reveals="Uses more and fewer together. Skip if overloaded.", tools=[{"k": "numbertrack", "from": 1, "to": 10, "marker": 3}, CT(3)]),
        N("In this problem we circle all.", "3 and 2 are fewer than 5.", ["Count each box.", "Circle A and C."], "Read: “circle ALL”.", "Counters.",
          "Circling only A. Response: “Check every box.”", tell="“There can be more than 1.”", reveals="Compares to a number. Skip if overloaded.", tools=[CMP(3, 5)]),
    ],
    "exit": [
        N("In this problem we find fewer alone.", "A (6).", ["Count both.", "Circle A."], "Read aloud.", "Read aloud; no prompting.", "Circling B. Note it.", reveals="Knows fewer."),
        N("In this problem we find same.", "Same.", ["Match."], "Read aloud.", "Read aloud.", "Circling more. Note it for tomorrow.", reveals="Knows same."),
    ],
})
finish(L)

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _m(a, b, na="A", nb="B", what="cubes"):
    """Support: match 2 groups of a and b one to one."""
    if a == b:
        res, say = "Every one has a partner: same.", f"“{a} and {b}. No extra. They have the same.”"
    else:
        big_, sm = (na, nb) if a > b else (nb, na)
        res, say = f"{big_} has {abs(a - b)} extra: {big_} has more. {sm} has fewer.", f"“{big_} has extra, so {big_} has more. {sm} has fewer.”"
    return dict(concrete=[f"Make a row of {a} cubes for {na} and a row of {b} for {nb}, lined up from the left.", "Match each cube with a cube in the other row.", res],
                visual=[f"Draw {a} dots in one row and {b} dots under them.", "Draw a line from each dot to a partner.", "Ring any dots with no partner."],
                say=say, tools=[CMP(a, b), {"k": "objects", "items": [{"kind": "cube", "n": a, "color": "red"}, {"kind": "cube", "n": b, "color": "blue"}]}])


_SUP = {
    "prereq": [dict(concrete=["Line up 5 real cubes.", "Push each cube as you count it.", "Say the last number: 5."], visual=["Cross out each cube as you count.", "Write 5."],
                    say="“The last number tells how many: 5.”", tools=[CT(5)]),
               dict(concrete=["Make 2 piles: 3 balls and 5 balls.", "Count each pile.", "Point to the pile of 3: box A."], visual=["Put a dot on each ball as you count.", "A has 3 dots."],
                    say="“Count each box. A has 3.”", tools=[{"k": "objects", "kind": "ball", "n": 3}, CT(5)]),
               _m(2, 5, "2", "5")],
    "ido": [_m(5, 7, "Ali", "Sara"), _m(4, 4, "Omar", "Huda"),
            dict(concrete=["Make a row of 3 cubes for Mona.", "Make Khalid's row: match 3, then add 1 more.", "Khalid has 4: more than 3."],
                 visual=["Draw 3 dots under Mona's cubes to match.", "Draw 1 more dot at the end.", "The extra dot shows more."], say="“Match Mona's 3, then add extra. Extra means more.”",
                 tools=[CMP(3, 4), CT(4)])],
    "wedo": [_m(5, 8), _m(3, 3, "Noor", "Rami", "stars"),
             dict(concrete=["Put counters on a ten frame: 5 on top.", "Put 1 more below.", "Count: 6."], visual=["Draw 5 dots on the top row.", "Draw 1 dot below. Count: 6."],
                  say="“5 and 1 more is 6. Stop at 6.”", tools=[TF(6)]),
             _m(9, 6, "Khalid", "Yousef")],
    "youdo": [_m(4, 7), _m(6, 3, "Ali", "Sara"), _m(5, 5, "Omar", "Huda"), _m(8, 6),
              dict(concrete=["Make a row of 4 cubes for Ali.", "Make your row: match 4, then add 1 or 2 more.", "Count: 5 or 6."],
                   visual=["Draw 4 dots to match Ali.", "Draw 1 more dot at the end."], say="“Match 4, then add extra. Extra means more.”", tools=[CMP(4, 5), CT(5)]),
              dict(concrete=["Make a row of 7 counters for Omar.", "Make your row under it: stop before you match all 7.", "Count yours: fewer than 7."],
                   visual=["Draw 7 dots for Omar.", "Draw your dots under them. Leave some with no partner."], say="“Omar has extra, so you have fewer.”", tools=[TF(7), CMP(7, 5)]),
              dict(concrete=["Put a counter on 3 on a number track.", "Move to the numbers after 3 and before 6: 4 and 5."], visual=["Draw a track 1 to 10.", "Ring 3 and 6. Color the boxes between: 4, 5."],
                   say="“More than 3 and fewer than 6: 4 or 5. Both clues are true.”", tools=[{"k": "numbertrack", "from": 1, "to": 10, "marker": 3}]),
              dict(concrete=["Make a row of 5 cubes.", "Match each box's balls to the 5 cubes.", "Boxes with no extra and cubes left over: fewer than 5."],
                   visual=["Draw 5 dots. Draw each box's balls under them.", "Ring the boxes that do not reach 5: A and C."], say="“3 and 2 are fewer than 5. 7 is more.”",
                   tools=[CMP(3, 5), CMP(7, 5), CMP(2, 5)])],
    "exit": [_m(6, 9), _m(5, 5, "Ali", "Sara")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 6 stars.", steps=["Touch each star once.", "Count: 1 to 6.", "Write 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 stars.”", tier2="Put a counter on each star.",
        watch="Counting a star twice. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "star", "n": 6}],
        support=dict(concrete=["Put a counter on each star.", "Move each counter to a ten frame as you count."], visual=["Cross out each star as you count.", "Write 6."],
                     say="“The last number tells how many: 6.”", tools=[TF(6)])),
    _gd(intro="In this box we find the number 7.", steps=["Read each number.", "Find 7.", "Circle 7."],
        point="Each number has its own shape. 7 shows 7 things.", ell="Frame: “This is 7.”", tier2="Show 7 fingers, then find the card.",
        watch="Circling 1 (looks like 7). Say: “7 has a line on top.”", tools=[{"k": "numcards", "from": 1, "to": 7}],
        support=dict(concrete=["Hold up 7 fingers: 5 and 2.", "Trace a big 7 in the air.", "Find the card with 7."], visual=["Trace 7 with a finger: across, then down.", "Draw 7 dots next to it."],
                     say="“This is 7. 5 and 2 more is 7.”", tools=[{"k": "fingers", "n": 7}, {"k": "numcards", "from": 1, "to": 7}])),
    _gd(intro="In this box we count the cubes.", steps=["Start at the left.", "Touch each cube: 1 to 8.", "Write 8."],
        point="Count each cube once, from left to right: 8.", ell="Frame: “There are 8 cubes.”", tier2="Build the same tower with real cubes.",
        watch="Skipping a cube. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "cube", "n": 8}],
        support=dict(concrete=["Build a tower of 8 real cubes.", "Take 1 cube off at a time and count."], visual=["Put a dot on each cube from the bottom.", "Count the dots: 8."],
                     say="“The last number tells how many: 8.”", tools=[TF(8)])),
    _gd(intro="In this box 4 balls and 1 more comes.", steps=["Count the balls: 4.", "1 more comes.", "Say the next number: 5."],
        point="1 more is the next number: 4, then 5.", ell="Frame: “4 and 1 more is 5.”", tier2="Use 4 real balls or counters and add 1.",
        watch="Writing 4. Say: “1 more came. Count again.”", tools=[CT(5)],
        support=dict(concrete=["Put 4 counters on a ten frame.", "Add 1 counter.", "Count: 5."], visual=["Draw 4 dots.", "Draw 1 more dot. Count: 5."],
                     say="“4 and 1 more is 5, the next number.”", tools=[TF(4), {"k": "numbertrack", "from": 1, "to": 6, "marker": 4}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 6}, {"k": "countmat", "n": 6, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 6}],
        [{"k": "numcards", "from": 1, "to": 7}, {"k": "numbertrack", "from": 1, "to": 7}, {"k": "numberline", "from": 1, "to": 7, "labels": "all"}],
        [{"k": "cube", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "counters", "n": 5}, {"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 5}],
    ],
    "prereq": [
        [{"k": "counters", "n": 5}, {"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 5}],
        [{"k": "counters", "n": 3}, {"k": "countmat", "n": 3, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 3}],
        [{"k": "matchline", "a": 2, "b": 5, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [2, 5]}, {"k": "compare", "a": 2, "b": 5}],
    ],
    "ido": [
        [{"k": "matchline", "a": 5, "b": 7, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [5, 7]}, {"k": "compare", "a": 5, "b": 7}],
        [{"k": "matchline", "a": 4, "b": 4, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [4, 4]}, {"k": "compare", "a": 4, "b": 4}],
        [{"k": "cube", "n": 3}, {"k": "matchline", "a": 3, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "tenframe", "count": 3}],
    ],
    "wedo": [
        [{"k": "matchline", "a": 5, "b": 8, "kind_a": "ball", "kind_b": "ball", "mode": "objects"}, {"k": "cube", "towers": [5, 8]}, {"k": "compare", "a": 5, "b": 8}],
        [{"k": "matchline", "a": 3, "b": 3, "kind_a": "star", "kind_b": "star", "mode": "objects"}, {"k": "cube", "towers": [3, 3]}, {"k": "compare", "a": 3, "b": 3}],
        [{"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "matchline", "a": 9, "b": 6, "kind_a": "sweet", "kind_b": "sweet", "mode": "objects"}, {"k": "cube", "towers": [9, 6]}, {"k": "compare", "a": 9, "b": 6}],
    ],
    "youdo": [
        [{"k": "matchline", "a": 4, "b": 7, "kind_a": "star", "kind_b": "star", "mode": "objects"}, {"k": "cube", "towers": [4, 7]}, {"k": "compare", "a": 4, "b": 7}],
        [{"k": "matchline", "a": 6, "b": 3, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [6, 3]}, {"k": "compare", "a": 6, "b": 3}],
        [{"k": "matchline", "a": 5, "b": 5, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [5, 5]}, {"k": "compare", "a": 5, "b": 5}],
        [{"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [8, 6]}, {"k": "compare", "a": 8, "b": 6}],
        [{"k": "cube", "n": 4}, {"k": "matchline", "a": 4, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "tenframe", "count": 4}],
        [{"k": "cube", "n": 7}, {"k": "matchline", "a": 7, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "tenframe", "count": 7}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 3}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [3]}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "matchline", "a": 3, "b": 5, "kind_a": "ball", "kind_b": "ball", "mode": "objects"}, {"k": "cube", "towers": [3, 5]}, {"k": "compare", "a": 3, "b": 5}],
    ],
    "exit": [
        [{"k": "matchline", "a": 6, "b": 9, "kind_a": "ball", "kind_b": "ball", "mode": "objects"}, {"k": "cube", "towers": [6, 9]}, {"k": "compare", "a": 6, "b": 9}],
        [{"k": "matchline", "a": 5, "b": 5, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "towers": [5, 5]}, {"k": "compare", "a": 5, "b": 5}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6}, {"k": "objects", "kind": "star", "n": 6}),
        ({"k": "fingers", "n": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "cube", "n": 8}, {"k": "tenframe", "count": 8}),
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "cube", "n": 5}, {"k": "counters", "n": 5}),
        ({"k": "countmat", "n": 2, "kind": "ball", "layout": "scatter"}, {"k": "counters", "n": 3}),
        ({"k": "cube", "n": 2}, {"k": "numberline", "from": 2, "to": 5, "labels": "all"}),
    ],
    "ido": [
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 5, "to": 7, "labels": "all"}),
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 4, "to": 4, "labels": "all"}),
        ({"k": "cube", "n": 3}, {"k": "matchline", "a": 3, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}),
    ],
    "wedo": [
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 5, "to": 8, "labels": "all"}),
        ({"k": "cube", "n": 3}, {"k": "numberline", "from": 3, "to": 3, "labels": "all"}),
        ({"k": "tenframe", "count": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "cube", "n": 9}, {"k": "numberline", "from": 6, "to": 9, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "cube", "n": 4}, {"k": "numberline", "from": 4, "to": 7, "labels": "all"}),
        ({"k": "cube", "n": 6}, {"k": "numberline", "from": 3, "to": 6, "labels": "all"}),
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 5, "to": 5, "labels": "all"}),
        ({"k": "cube", "n": 8}, {"k": "numberline", "from": 6, "to": 8, "labels": "all"}),
        ({"k": "cube", "n": 4}, {"k": "matchline", "a": 4, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}),
        ({"k": "matchline", "a": 7, "b": "?", "kind_a": "cube", "kind_b": "cube", "mode": "objects"}, {"k": "cube", "n": 7}),
        ({"k": "numbertrack", "from": 1, "to": 10, "marker": 3}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [3]}),
        ({"k": "cube", "n": 5}, {"k": "counters", "n": 5}),
    ],
    "exit": [
        ({"k": "cube", "n": 6}, {"k": "numberline", "from": 6, "to": 9, "labels": "all"}),
        ({"k": "cube", "n": 5}, {"k": "numberline", "from": 5, "to": 5, "labels": "all"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'objects', 'kind': 'star', 'n': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 7, 4], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numcards', 'from': 1, 'to': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'cube', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 5}),
        dict(mode='point', prompt='Point to the box with 3 balls.', at=1, correct_when='Points to A', tool={'k': 'counters', 'n': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[2, 5], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'matchline', 'a': 2, 'b': 5, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='fewer', correct_when='Shows fewer: fewer', tool={'k': 'matchline', 'a': 5, 'b': 7, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='same', correct_when='Shows same: same', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='build', prompt='Use cubes to show more cubes for Khalid.', correct_when='Builds it: 4, 5 or 6 cubes', tool={'k': 'cube', 'n': 3}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the box with more balls.', at=2, correct_when='Points to B (8)', tool={'k': 'matchline', 'a': 5, 'b': 8, 'kind_a': 'ball', 'kind_b': 'ball', 'mode': 'objects'}),
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='same', correct_when='Shows same: same', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'star', 'kind_b': 'star', 'mode': 'objects'}),
        dict(mode='build', prompt='Put 6 counters.', correct_when='Builds it: 6 counters in the ten frame', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Yousef', tool={'k': 'matchline', 'a': 9, 'b': 6, 'kind_a': 'sweet', 'kind_b': 'sweet', 'mode': 'objects'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the box with more stars.', at=2, correct_when='Points to B (7)', tool={'k': 'matchline', 'a': 4, 'b': 7, 'kind_a': 'star', 'kind_b': 'star', 'mode': 'objects'}),
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='fewer', correct_when='Shows fewer: fewer', tool={'k': 'matchline', 'a': 6, 'b': 3, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='same', correct_when='Shows same: same', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
        dict(mode='point', prompt='Point to the box with fewer apples.', at=2, correct_when='Points to B (6)', tool={'k': 'matchline', 'a': 8, 'b': 6, 'kind_a': 'apple', 'kind_b': 'apple', 'mode': 'objects'}),
        dict(mode='build', prompt='Use cubes to show more cubes for you.', correct_when='Builds it: 5, 6 or 7 cubes', tool={'k': 'cube', 'n': 4}),
        dict(mode='build', prompt='Use cubes to show fewer counters.', correct_when='Builds it: 0 to 6 counters', tool={'k': 'cube', 'n': 7}),
        dict(mode='say', prompt='Tell me how many could Hamad have.', frame='4 or ___', correct_when='Says it (or points while the adult says it): 4 or 5', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 3}),
        dict(mode='point', prompt='Point to all the boxes with fewer than 5 balls.', correct_when='Points to A and C', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'ball', 'kind_b': 'ball', 'mode': 'objects'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the box with fewer balls.', at=1, correct_when='Points to A (6)', tool={'k': 'matchline', 'a': 6, 'b': 9, 'kind_a': 'ball', 'kind_b': 'ball', 'mode': 'objects'}),
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='same', correct_when='Shows same: same', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'cube', 'kind_b': 'cube', 'mode': 'objects'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_ML = lambda a, b: {"k": "matchline", "a": a, "b": b, "kind_a": "cube", "kind_b": "cube", "mode": "objects"}
_WORD = lambda ans: dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer=ans,
                         correct_when=f'Shows {ans}: {ans}')
# decision 7: a partly worked We Do 1 (the I Do 1 type): "Noor has more." is done; students finish "Rami has ..." (fewer)
add_problem(L, "wedo", dict(prompt="Noor has 6 cubes. Rami has 4 cubes. Circle the word.", svg=kcompare([("Noor", 6), ("Rami", 4)], s=50),
                            work=fr("Noor has more.") + fr("Rami has ...") + choices(["fewer", "more"]), a="fewer",
                            notes="Partly worked: “Noor has more.” is done (Noor has 2 cubes with no partner). Students circle the word for Rami: fewer."),
            dict(intro="In this problem we finish the last step.", point="Noor has 2 cubes with no partner, so Noor has more. The other row, Rami, has fewer.",
                 steps=["Line up and match the cubes.", "Read: “Noor has more.”", "Rami has not as many.", "Students circle fewer."],
                 say="“Noor has more. So what does Rami have?”", student="“Rami has fewer.”", ell="Gesture: arms wide = more, close = fewer. Frame: “___ has fewer.”",
                 tier2="Real cubes in 2 rows; match each cube with a finger.", watch="Circling more. Response: “Noor has more. Rami is the other one.”",
                 stuck="Reteach the prerequisite: match one to one. Give each child 1 cube: are there cubes left over, or children with none?", tools=[CMP(6, 4)]),
            _m(6, 4, "Noor", "Rami"),
            best=[_ML(6, 4), {"k": "cube", "towers": [6, 4]}, {"k": "compare", "a": 6, "b": 4}],
            tools=({"k": "cube", "n": 6}, _ML(6, 4)), nopencil=dict(_WORD("fewer"), tool=_ML(6, 4)), at=0)
# decision 7: 3 ★ of one type in a row (2 named rows, circle the word, the I Do 1 type): Ali and Sara, a new Mona and Khalid, Omar and Huda
move(L, "youdo", 0, 2)          # "Circle the box with more stars" follows them
add_problem(L, "youdo", dict(stars=1, prompt="Mona has 4 cubes. Khalid has 7 cubes. Circle the word.", svg=kcompare([("Mona", 4), ("Khalid", 7)], s=48),
                             work=fr("Mona has ...") + choices(["fewer", "more"]), a="fewer"),
            dict(intro="In this problem we say fewer.", point="★ Khalid has 3 extra, so Mona has fewer.", steps=["Match.", "Khalid has extra.", "Mona: fewer."],
                 tell="“Line them up. Who has extra?”", ell="Frame: “Mona has fewer.”", tier2="Real cubes.", watch="Circling more. Response: “Who has extra?”",
                 stuck="Reteach the prerequisite: match one to one. Give each child 1 cube: are there cubes left over, or children with none?", tools=[CMP(4, 7)]),
            _m(4, 7, "Mona", "Khalid"),
            best=[_ML(4, 7), {"k": "cube", "towers": [4, 7]}, {"k": "compare", "a": 4, "b": 7}],
            tools=({"k": "cube", "n": 4}, _ML(4, 7)), nopencil=dict(_WORD("fewer"), tool=_ML(4, 7)), at=1)
_M = "Reteach the prerequisite: match one to one. Give each child 1 cube: are there cubes left over, or children with none?"
_C = "Reteach the prerequisite: count a group to 10. Touch and move each cube as you count it."
_D = "Reteach the prerequisite: draw 1 counter for each number you say, and stop at the number."
fill_teacher(L, {
    "prereq": [("“Touch each cube. Say a number.”", _C), ("“Count each box.”", _C), ("“Count to 5. Which comes first?”", None)],
    "ido": [(None, _M), ("“Line them up. Is there any extra?”", _M), ("“Match 3. Then draw extra.”", _D)],
    "wedo": [(None, None), ("“Count each box. Which has more?”", _C), ("“Match the stars. Any extra?”", _M), ("“Count as you draw. Stop at 6.”", _D),
             ("“Who has extra? The other one has fewer.”", _M)],
    "youdo": [(None, _M), (None, None), (None, _M), (None, _C), (None, _C), (None, _D), (None, _D), (None, _C), (None, _C)],
    "exit": [("“Read it yourself. Count both boxes.”", _C), ("“Read it yourself. Match them.”", _M)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ named-row "Circle the word" problems
