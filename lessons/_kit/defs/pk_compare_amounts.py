"""PK4 · Compare amounts (Block 1, W02).
Sources: WRM Reception Autumn Block 1 Step 7: the teaching slides (compare two sets split by a dashed line: 6 red socks
and 2 yellow socks, "There are more red socks. There are fewer yellow socks."; 4 footballs and 6 beanbags; 3 oranges and
5 cherries; 4 conkers and 4 pine cones, "These sets have the same amount"; compare sets in two hoops), the step page (key
questions, sentence stems, adult-led activities: grab a handful, line objects up one under the other, ball hunt, towers;
start with big differences such as 5 and 2) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, grid_of, two_sets, lined, drawbox, choose_grid, _w, V, RED, BLU, YEL, GRN, ORG)


def sets(a, b, s=60, per=3):
    return two_sets(a, b, s=s, per=per)


def rows2(a, b, s=72, gap=22):
    """two sets as 2 boxed rows, one above the other (left-aligned)."""
    from defs._pk_b1 import _place, _size
    A = frame(row([(a[0], a[2] if len(a) > 2 else None)] * a[1], s=s, gap=gap), pad=10)
    B_ = frame(row([(b[0], b[2] if len(b) > 2 else None)] * b[1], s=s, gap=gap), pad=10)
    (wa, ha), (wb, hb) = _size(A), _size(B_)
    import svg
    return svg._svg(max(wa, wb), ha + hb + 24, _place(A, 0, 0) + _place(B_, 0, ha + 24))


L = dict(
    id="PK_Compare_amounts", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "compare"],
    grade="PK4",
    title="Compare amounts",
    ican="I can find the set with more.",
    ccss="K.CC.C.6",
    wrm="WRM Reception · Autumn Block 1 · Step 7",
    warm_domains=["Sorting", "Sets"],
    warm=[
        dict(low=dict(q=f'Circle the odd one out.{V(choose_grid(["cat", "cat", "cat", "fish"], s=60, write=False))}', a="the fish", slide="Circle the odd one out."),
             high=dict(q=f'Circle the odd one out.{V(choose_grid(["cat", "cat", "cat", "fish"], s=60, write=False))}', a="the fish", slide="Circle the odd one out.")),
        dict(low=dict(q=f'Circle all the leaves.{V(_w(row(["leaf", "stone", "leaf", "acorn"], s=66, gap=26)))}', a="the 2 leaves", slide="Circle all the leaves."),
             high=dict(q=f'Circle all the leaves.{V(_w(row(["leaf", "stone", "leaf", "acorn"], s=66, gap=26)))}', a="the 2 leaves", slide="Circle all the leaves.")),
    ],
    prereq=[
        dict(q=f'How many? Touch and count.{V(row(["ball", "ball", "ball"], s=90, gap=30))}', a="3", slide="How many? Touch and count."),
        dict(q=f'Circle the <b>red</b> socks.{V(row([("sock", RED), ("sock", YEL), ("sock", RED), ("sock", YEL)], s=86, gap=26))}', a="the 2 red socks (1st and 3rd)", slide="Circle the red socks."),
    ],
    intro=dict(
        vocab=[("more", "the set with some left over"), ("fewer", "the set with not as many"), ("the same", "no more, no fewer")],
        svg=sets(("sock", 5, RED), ("sock", 2, YEL), s=56),
        rule="Match the 2 sets, one to one. The set with some left over has more.",
        stem="This set has ___.",
    ),
    ido=[
        dict(prompt="Compare the socks.", svg=sets(("sock", 6, RED), ("sock", 2, YEL), s=70),
             a="more red socks; fewer yellow socks",
             notes="Point to each set. SAY: 'There are lots of red socks. There are not many yellow socks.' SAY: 'There are more red socks. There are fewer yellow socks.' "
                   "All say it. Do not count yet; look at the sets."),
        dict(prompt="Line them up. Which set has more?", svg=lined(("ball", 4), ("beanbag", 6), s=76),
             a="more beanbags; fewer balls",
             notes="Line the balls up in one row and the beanbags under them, one under one. SAY: 'Look: 2 beanbags have no ball.' "
                   "SAY: 'There are more beanbags. There are fewer balls.'"),
    ],
    wedo=[
        dict(prompt="Which set has more?", svg=sets(("orange", 3), ("strawberry", 5), s=72),
             a="more strawberries; fewer oranges",
             notes="ASK: 'Which set has more?' Children point. ASK: 'How do you know?' A child lines them up. All say: 'There are more strawberries. There are fewer oranges.' "
                   "Point out: the oranges are big, but there are fewer of them."),
        dict(prompt="Which set has more, or are they the same?", svg=sets(("acorn", 4), ("leaf", 4), s=72, per=2),
             a="the same amount",
             notes="ASK: 'Which set has more?' Line them up: each acorn has a leaf. SAY: 'No more, no fewer. These sets have the same amount.'"),
        dict(prompt="Grab a handful. Who has more?", svg=side(frame(grid_of("cube", 5, per=3, s=60, gap=12, col=BLU), pad=12), frame(grid_of("cube", 2, per=3, s=60, gap=12, col=RED), pad=12), gap=50),
             a="the blue set has more",
             notes="Two children each grab a handful of cubes. They line their cubes up, one under the other. ASK: 'Who has more? Who has fewer?' "
                   "Then: 'Make 2 sets that are the same.'"),
        dict(prompt="Make the sets the same.", svg=lined(("mug", 4, BLU), ("spoon", 3), s=76),
             a="1 more spoon makes them the same",
             notes="Line the mugs up, a spoon under each. ASK: 'Does every mug have a spoon?' (no) 'How do we make them the same?' A child adds 1 spoon."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the set with more.", svg=_w(rows2(("apple", 3), ("apple", 6))),
             a="the set of 6 apples (bottom)"),
        dict(stars=1, prompt="Circle the set with fewer.", svg=_w(rows2(("fish", 1), ("fish", 4))),
             a="the set with 1 fish (top)"),
        dict(stars=2, prompt="Match each mug to a spoon. Circle the set with more.", svg=_w(lined(("mug", 4, RED), ("spoon", 2), s=80, gap=34)),
             a="lines from 2 spoons to 2 mugs; 2 mugs have no spoon; circle the mugs (more)"),
        dict(stars=3, prompt="Draw the same amount of balls.", svg=_w(stack(frame(row(["ball", "ball", "ball"], s=76, gap=24), pad=12), drawbox(340, 130, write=False), gap=26)),
             a="3 balls drawn"),
    ],
    exit=[
        dict(wide=True, prompt="Show the set with more. Show the set with fewer.", svg=rows2(("duck", 5), ("duck", 2, BLU), s=86), work="",
             a="the 5 yellow ducks: more; the 2 blue ducks: fewer. “This set has more.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Sorting", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last week")]
L["student_intro"] = "In this lesson we will find the set with more and the set with fewer."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 7 · Compare amounts"
L["guide_url"] = "https://drive.google.com/file/d/1nm99358e4gZsZgKUwonhIN9b3S_isBfU/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare two sets: one has more, one has fewer, or they have the same amount. Children say: “This set has more.”</p>
<div class="dnm"><b>Do not miss:</b> line the sets up one under the other to check. Big objects do not mean more.</div>
<h4>Key model</h4><p>Two sets with a dashed line between, then lined up one to one.</p>
<h4>Avoid</h4><p>Sets close in size (5 and 6). Use “more” and “fewer” for things we count, not “less”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: odd one out, sort leaves. Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 3 balls.</li><li>Put socks into 2 groups.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count to 5 reliably, compare 5 and 1 by looking, then lining up.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>more</b> = the set with some left over</li><li><b>fewer</b> = the set with not as many</li><li><b>the same</b> = no more, no fewer</li></ul>
<h4>Teacher words</h4><ul><li>“Which set has more?”</li><li>“Which set has fewer?”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Look at both sets, line them up, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 red socks and 2 yellow socks: more and fewer.</li><li>Line up balls and beanbags, one under one.</li><li>Say: “There are more beanbags.”</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the bigger objects are more:</b> “Line them up. Which line is longer?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Oranges and strawberries, the same amount, grab a handful, make two sets the same.</p>
<h4>Watch for</h4><ul><li><b>Says “more” for the same amount:</b> “Line them up. Any left over?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Counters on the tables to build each set.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the set with more. Leave the ★★ lines and the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, point and say)</h4><ul><li>Child points to the set with more, then fewer: “This set has more.” “This set has fewer.”</li><li>If time: “Make a set with the same amount as mine.”</li></ul>
<h4>Show call</h4><p>Show 3 big balls and 5 small balls. “Which set has more? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“This set has more.” “This set has fewer.” “These sets have the same amount.”</p><h4>Support</h4><p>Counters to build each set and line up.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 7 slides and adult-led ideas (grab a handful, line up, ball hunt, towers). Materials: socks, balls and beanbags, cubes, mugs and spoons, two hoops.</p>""",
}
L["warm_guide"] = _gd(intro="We start with sorting from last week.", point="Warm-up is review: odd one out, sort leaves.",
                      ell="Say “odd one out” and “leaf”, children repeat.", tier2="Give a real leaf to compare.",
                      watch="Circling the stone as a leaf. Response: “Is it a leaf?”")
for p, g in zip(L["prereq"], [
    _gd(intro="How many balls? Touch and count.", steps=["Touch each ball once.", "Say one number for each.", "Say how many: 3."],
        tools=[{"k": "counters", "n": 3}], point="Count up to 5. One number for each ball. The last number tells how many.", say="“How many are in this set? How do you know?”", ell="Frame: “There are 3.”",
        tier2="Put a counter on each ball as you count.", watch="Touching one twice. Response: “One number for each. Put a counter on it as you count.”",
        stuck="Gate: if counting is not secure, compare by looking and lining up only."),
    _gd(intro="Find the red socks. (With real socks: put them into 2 groups.)", steps=["Look at the colors.", "Find each red sock.", "Circle the red socks: 2."],
        point="Sort into two sets: things that are the same go together.", say="“Put these into two groups. Why do these go together?”", ell="Frame: “These are red. These are yellow.”",
        tier2="Use real socks.", watch="Making pairs instead. Response: “What is the same about the red ones? Put all the red ones together.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the set with more and the set with fewer.", point="Match the 2 sets, one to one. The set with some left over has more, because some have no partner.",
                       ell="Pre-teach 3 words: more (arms wide), fewer (hands close), the same (hands level).",
                       student="“This set has more.” “This set has fewer.” Rehearse: choral, partner, on your own.",
                       tier2="Line up real objects one under the other.",
                       watch="Saying “less” for things we count. Response: “We say fewer socks.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the red socks and the yellow socks.", steps=["Look at the red set: a lot.", "Look at the yellow set: not many.", "Say: “There are more red socks.”"],
        tools=[{"k": "counters", "n": 6, "color": "red"}], point="When sets are very different, we can see which has more: the red pile is much bigger.", say="“Which set has more? How do you know?”", student="“There are more red socks. There are fewer yellow socks.”",
        ell="Gesture: arms wide for more.", tier2="Use real socks in 2 piles.", watch="Pointing to the yellow socks (bright). Response: “Bright is not more. Which pile has a lot of socks?”"),
    _gd(intro="We line up the balls and the beanbags.", steps=["Put the balls in a line.", "Put a beanbag under each ball.", "Look: 2 beanbags have no ball.", "Say: “There are more beanbags.”"],
        tools=[{"k": "counters", "n": 6, "rows": 6}], point="Line up one to one to compare. The set with some left over, with no partner, has more.", say="“Look. Who has no partner? So which set has more?”", student="“There are more beanbags. There are fewer balls.”",
        ell="Frame: “There are more ___.”", tier2="Line up real objects on a strip.", watch="Saying more balls (they are bigger). Response: “Big is not more. Line them up. Which line has some left over?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look at the oranges and the strawberries.", steps=["Look at both sets.", "Line them up.", "Say: “There are more strawberries.”"],
        tools=[{"k": "counters", "n": 5}], point="Big objects do not mean more. We match one to one: the set with some left over has more.", say="“How do you know?”", student="“There are more strawberries. There are fewer oranges.”",
        ell="Frame: “There are fewer ___.”", tier2="Use counters for each fruit and line them up.", watch="Choosing the oranges because they are big. Response: “Big, but more? Line them up, one with one.”"),
    _gd(intro="Look at the acorns and the leaves.", steps=["Line them up.", "Each acorn has a leaf.", "Say: “These sets have the same amount.”"],
        tools=[{"k": "counters", "n": 4}], point="The same amount: every acorn has a leaf. None are left over.", say="“Which set has more? How do you know?”", student="“These sets have the same amount.”",
        ell="Gesture: hands level for “the same”.", tier2="Pair real acorns and leaves.", watch="Choosing one set anyway. Response: “Any left over? No. Each one has a partner, so they are the same.”"),
    _gd(intro="Grab a handful of cubes. Who has more?", steps=["Grab a handful.", "Line up your cubes under your partner's.", "Say who has more."],
        tools=[{"k": "counters", "n": 5}], point="Compare by lining up one to one. The line with some left over has more.", say="“Who has more? How can we check?”", student="“I have more.” “I have fewer.”",
        ell="Frame: “I have ___.”", tier2="Use big cubes and a line strip.", watch="Comparing the piles by height. Response: “A tall pile can have fewer. Line them up, one under one.”"),
    _gd(intro="Each mug needs a spoon. Make them the same.", steps=["Put a spoon under each mug.", "Find the mug with no spoon.", "Add 1 spoon."],
        tools=[{"k": "counters", "n": 4}], point="Two sets are the same when each one has a partner. Add 1 spoon so every mug has a spoon.", say="“How do we make them the same? Why does that work?”", student="“Now they are the same.”",
        ell="Frame: “This mug has no spoon.”", tier2="Use real mugs and spoons.", watch="Taking a mug away. Response: “Yes, that works too. Now every mug has a spoon, so they are the same.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 2 sets of apples.", steps=["Look at both sets.", "Match them, one with one.", "Circle it."],
        tools=[{"k": "counters", "n": 6, "color": "red"}], point="★ The set with more has some left over when we match them.", ell="Frame: “This set has more.”", tier2="Build both sets with counters.",
        tell="“More: it has some left over when we match.”", watch="Circling the set of 3. Response: “Match them, one with one. Which set has some left over?”"),
    _gd(intro="Look at the 2 sets of fish.", steps=["Look at both sets.", "Find the set with not many.", "Circle it."],
        tools=[{"k": "counters", "n": 4}], point="★ Fewer means not as many. The set with fewer runs out first when we match.", ell="Frame: “This set has fewer.”", tier2="Build both sets with counters.",
        tell="“Fewer means not as many.”", watch="Circling the set with more. Response: “Match them. Which set runs out first? That set has fewer.”"),
    _gd(intro="Match each spoon to a mug.", steps=["Draw a line from a spoon to a mug.", "Do each spoon.", "Find the mugs with no spoon.", "Circle the set with more."],
        tools=[{"k": "counters", "n": 4}], point="★★ Match one to one, then compare: the mugs with no spoon show there are more mugs.", ell="Frame: “There are more mugs.”", tier2="Use real mugs and spoons first.",
        tell="“One line for each spoon.”", watch="Two lines from one spoon. Response: “Each spoon goes to one mug. Then we can see who has no partner.”"),
    _gd(intro="There are 3 balls. Draw the same amount.", steps=["Touch each ball.", "Draw 1 ball for each.", "Check: none left over."],
        tools=[{"k": "counters", "n": 3}], point="★★★ The same amount: one ball for each ball, none left over.", ell="Frame: “These sets have the same amount.”", tier2="Put counters in the box first.",
        tell="“Draw one for each ball.”", watch="Drawing many balls. Response: “Touch one, draw one. Then each ball has a partner.”",
        reveals="Makes an equal set one to one. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the 2 sets of ducks.", steps=["Show the set with more.", "Show the set with fewer.", "Say: “This set has more.”"],
        tools=[{"k": "counters", "n": 5}], point="Name more and fewer and say how you know, by matching or counting.", reveals="Points to more and fewer and says the stem.",
        ell="Frame: “This set has ___.”", tier2="Allow the child to line up counters.",
        watch="Mixing up more and fewer. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("ball", "red", ["blue", "yellow"], 2), w.dots(2), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
OB = lambda *its: {"k": "objects", "items": [dict(kind=k, n=n, **({"color": c} if c else {})) for k, n, c in its]}


_add26(L, {
    "prereq": [
        (None, None, _S(["Put 3 real balls in a line.", "Touch each one and count: 1, 2, 3."], ["Point to each ball in the picture.", "The last number is how many: 3."],
                        "“One number for each ball. The last number tells how many.”", [OB(("ball", 3, None)), {"k": "fingers", "n": 3}])),
        ("In this problem we sort socks into 2 groups.", [OB(("sock", 2, "red"), ("sock", 2, "yellow"))],
         _S(["Put 2 red and 2 yellow socks in a pile.", "Put the red socks in one hoop, the yellow socks in the other."], ["Color a circle around each red sock.", "Color a different circle around each yellow sock."],
            "“Things that are the same go together: red with red, yellow with yellow.”", [OB(("sock", 2, "red"), ("sock", 2, "yellow"))])),
    ],
    "ido": [
        (None, None, _S(["Put 6 red socks in one pile and 2 yellow socks in another.", "Look: one pile is big, one is small."], ["Line them up: 6 red dots, 2 yellow dots under them.", "4 red dots have no partner."],
                        "“There are more red socks. There are fewer yellow socks.”", [OB(("sock", 6, "red"), ("sock", 2, "yellow")), CMP(6, 2)])),
        (None, None, _S(["Put 4 balls in a line.", "Put 6 beanbags (or cubes) under them, one under one.", "2 beanbags have no ball."], ["Draw 4 dots, then 6 dots under them.", "Join them. Ring the 2 with no partner."],
                        "“The beanbags have some left over, so there are more beanbags.”", [OB(("ball", 4, None), ("cube", 6, "green")), CMP(4, 6)])),
    ],
    "wedo": [
        (None, None, _S(["Put 3 big oranges (or big counters) in a line.", "Put 5 strawberries (small counters) under them, one under one.", "2 strawberries have no partner."],
                        ["Draw 3 big circles and 5 small circles under them.", "Join them. Ring the ones with no partner."], "“Big does not mean more. The strawberries have some left over: more.”",
                        [OB(("apple", 3, "orange"), ("apple", 5, "red")), CMP(3, 5)])),
        (None, None, _S(["Put 4 acorns in a line and 4 leaves under them.", "Each acorn has a leaf. None left over."], ["Draw 4 dots and 4 dots under them.", "Join each pair. No dot is left."],
                        "“No more, no fewer: the same amount.”", [OB(("leaf", 4, "green"), ("cube", 4, "brown")), CMP(4, 4)])),
        (None, None, _S(["Line up 5 blue cubes.", "Line up 2 red cubes under them.", "3 blue cubes have no partner."], ["Draw 5 dots and 2 dots under them.", "Join them. Ring the 3 left over."],
                        "“The blue set has some left over, so it has more.”", [OB(("cube", 5, "blue"), ("cube", 2, "red")), CMP(5, 2)])),
        (None, None, _S(["Put 4 cups in a line.", "Put a spoon under each: 3 spoons.", "1 cup has no spoon. Add 1 spoon."], ["Draw 4 cups and 3 spoons.", "Join them. Draw 1 more spoon."],
                        "“Now every cup has a spoon. The sets are the same.”", [OB(("cup", 4, "blue"), ("spoon", 3, None)), CMP(4, 3)])),
    ],
    "youdo": [
        (None, None, _S(["Build the 2 sets with counters: 3 and 6.", "Line them up, one under one.", "3 counters have no partner."], ["Join each top apple to an apple below.", "Ring the set with some left over."],
                        "“6 apples have some left over: more.”", [OB(("apple", 3, "red"), ("apple", 6, "red")), CMP(3, 6)])),
        (None, None, _S(["Build the 2 sets with counters: 1 and 4.", "Line them up, one under one.", "The set of 1 runs out first."], ["Join the fish to a fish below.", "Circle the set that runs out first."],
                        "“1 fish is fewer than 4 fish.”", [OB(("fish", 1, "blue"), ("fish", 4, "orange")), CMP(1, 4)])),
        (None, None, _S(["Put 4 cups in a line and 2 spoons under them.", "Put each spoon by a cup.", "2 cups have no spoon."], ["Draw a line from each spoon to a cup.", "Circle the mugs."],
                        "“2 mugs have no spoon, so there are more mugs.”", [OB(("cup", 4, "red"), ("spoon", 2, None)), CMP(4, 2)])),
        (None, None, _S(["Put 3 balls in a line.", "Put 1 counter under each ball.", "Draw 1 ball for each counter."], ["Touch a ball, draw a ball.", "Join them: none left over."],
                        "“One for each: the same amount.”", [OB(("ball", 3, None)), CMP(3, "?")])),
    ],
    "exit": [
        (None, None, _S(["Build 5 and 2 with counters.", "Line them up, one under one.", "Point to the set with more, then fewer."], ["Join each blue duck to a yellow duck.", "3 yellow ducks have no partner."],
                        "“5 ducks: more. 2 ducks: fewer.”", [OB(("cube", 5, "yellow"), ("cube", 2, "blue")), CMP(5, 2)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the red ball.", steps=["Look at the 3 balls.", "Say each color.", "Circle the red ball."],
          point="We look at the color to find the red one.", ell="Point and say each color: blue, yellow, red.", tier2="Hold up red, blue and yellow cubes.",
          watch="Circling the yellow ball. Response: “Is it red?”", tools=[OB(("ball", 1, "blue"), ("ball", 1, "yellow"), ("ball", 1, "red"))],
          support=_S(["Put a red, a blue and a yellow ball on the table.", "Pick up the red one."], ["Point to each ball and say its color.", "Circle the red one."],
                     "“This ball is red.”", [OB(("ball", 1, "blue"), ("ball", 1, "yellow"), ("ball", 1, "red"))])),
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2.", "There are 2."],
          point="One number for each dot. The last number tells how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Saying 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
          support=_S(["Put 2 counters on the dots.", "Count them: 1, 2."], ["Draw 2 dots.", "Check off each one as you count."], "“The last number tells how many: 2.”",
                     [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the odd one out.", steps=["Look at the 4 pictures.", "3 are cats. 1 is not.", "Circle the fish."],
          point="The odd one out is not the same as the others: 3 cats and 1 fish.", ell="Frame: “The fish is the odd one out.”", tier2="Put 3 toy cats and 1 toy fish on the table.",
          watch="Circling a cat. Response: “Is it the same as the others?”", tools=[OB(("teddy", 3, "brown"), ("fish", 1, "blue"))],
          support=_S(["Put 3 teddies and 1 fish on the table.", "Move the ones that are the same together.", "The one left is the odd one out."], ["Ring the 3 cats.", "Circle the one not in the ring."],
                     "“3 are the same. The fish is different.”", [OB(("teddy", 3, "brown"), ("fish", 1, "blue"))])),
    _gd26(intro="In this box we find all the leaves.", steps=["Look at each picture.", "Find each leaf.", "Circle both leaves."],
          point="We sort: leaves go together. There are 2 leaves.", ell="Frame: “This is a leaf.”", tier2="Hold a real leaf to compare.",
          watch="Circling the stone or acorn. Response: “Is it a leaf?”", tools=[OB(("leaf", 2, "green"), ("ball", 1, "brown"))],
          support=_S(["Put 2 leaves, a stone and an acorn on the table.", "Put the leaves in a hoop."], ["Point to each picture: leaf or not?", "Circle the 2 leaves."],
                     "“Leaves go together. There are 2 leaves.”", [OB(("leaf", 2, "green"), ("ball", 1, "brown"))])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.OBI(("ball", 1, "blue"), ("ball", 1, "yellow"), ("ball", 1, "red")), b.SORT(["blue ball", "yellow ball", "red ball"], ["red", "not red"], answers=["not red", "not red", "red"])],
        [b.DI(2), b.DC(2, "dice"), b.FD(2, "dice")],
        [b.OBI(("teddy", 3, "brown"), ("fish", 1, "blue")), b.SORT(["teddy", "teddy", "fish", "teddy"], ["the same", "odd one out"], answers=["the same", "the same", "odd one out", "the same"])],
        [b.OBI(("leaf", 2, "green"), ("ball", 1, "brown")), b.SORT(["leaf", "stone", "leaf", "acorn"], ["leaves", "not leaves"], answers=["leaves", "not leaves", "leaves", "not leaves"])],
    ],
    "prereq": [
        [b.CM(3, "ball", "line"), b.OB("ball", 3), b.FG(3)],
        [b.OBI(("sock", 2, "red"), ("sock", 2, "yellow")), b.SORT(["red sock", "yellow sock", "red sock", "yellow sock"], ["red", "yellow"], answers=["red", "yellow", "red", "yellow"])],
    ],
    "ido": [
        [b.ML(6, 2, "sock", "sock"), b.OBI(("sock", 6, "red"), ("sock", 2, "yellow")), b.CT(6, 2)],
        [b.ML(4, 6, "ball", "cube"), b.OBI(("ball", 4), ("cube", 6, "green")), b.CMP(4, 6)],
    ],
    "wedo": [
        [b.ML(3, 5, "orange", "strawberry", spread="tricky"), b.OBI(("apple", 3, "orange"), ("apple", 5, "red")), b.CT(3, 5)],
        [b.ML(4, 4, "acorn", "leaf"), b.OBI(("leaf", 4, "green"), ("cube", 4, "brown")), b.CT(4, 4)],
        [b.ML(5, 2, "cube", "cube"), b.CT(5, 2), b.OBI(("cube", 5, "blue"), ("cube", 2, "red"))],
        [b.ML(4, 3, "cup", "spoon"), b.OBI(("cup", 4, "blue"), ("spoon", 3)), b.CMP(4, 3)],
    ],
    "youdo": [
        [b.ML(3, 6, "apple", "apple", spread="tricky"), b.CT(3, 6), b.OBI(("apple", 3, "red"), ("apple", 6, "red"))],
        [b.ML(1, 4, "fish", "fish"), b.OBI(("fish", 1, "blue"), ("fish", 4, "orange")), b.CT(1, 4)],
        [b.ML(4, 2, "cup", "spoon"), b.OBI(("cup", 4, "red"), ("spoon", 2)), b.CMP(4, 2)],
        [b.ML(3, 3, "ball", "ball"), b.OB("ball", 3), b.CN(3)],
    ],
    "exit": [
        [b.ML(5, 2, "duck", "duck"), b.CT(5, 2), b.OBI(("cube", 5, "yellow"), ("cube", 2, "blue"))],
    ],
})
set_support_tools(L, {
    "warm": [(b.OBI(("ball", 1, "blue"), ("ball", 1, "yellow"), ("ball", 1, "red")), b.SORT(["blue ball", "yellow ball", "red ball"], ["red", "not red"], answers=["not red", "not red", "red"])),
             (b.CN(2, color="red"), b.DC(2, "dice")),
             (b.OBI(("teddy", 3, "brown"), ("fish", 1, "blue")), b.SORT(["teddy", "teddy", "fish", "teddy"], ["the same", "odd one out"], answers=["the same", "the same", "odd one out", "the same"])),
             (b.OBI(("leaf", 2, "green"), ("ball", 1, "brown")), b.SORT(["leaf", "stone", "leaf", "acorn"], ["leaves", "not leaves"], answers=["leaves", "not leaves", "leaves", "not leaves"]))],
    "prereq": [(b.CM(3, "ball", "line"), b.OB("ball", 3)), (b.OBI(("sock", 2, "red"), ("sock", 2, "yellow")), b.SORT(["red sock", "yellow sock", "red sock", "yellow sock"], ["red", "yellow"], answers=["red", "yellow", "red", "yellow"]))],
    "ido": [(b.OBI(("sock", 6, "red"), ("sock", 2, "yellow")), b.ML(6, 2, "dot", "dot")), (b.OBI(("ball", 4), ("cube", 6, "green")), b.ML(4, 6, "dot", "dot"))],
    "wedo": [(b.OBI(("apple", 3, "orange"), ("apple", 5, "red")), b.ML(3, 5, "dot", "dot")), (b.OBI(("leaf", 4, "green"), ("cube", 4, "brown")), b.ML(4, 4, "dot", "dot")),
             (b.CT(5, 2), b.ML(5, 2, "dot", "dot")), (b.OBI(("cup", 4, "blue"), ("spoon", 3)), b.ML(4, 3, "cup", "spoon"))],
    "youdo": [(b.ML(3, 6, "counter", "counter"), b.ML(3, 6, "apple", "apple")), (b.ML(1, 4, "counter", "counter"), b.ML(1, 4, "fish", "fish")),
              (b.OBI(("cup", 4, "red"), ("spoon", 2)), b.ML(4, 2, "cup", "spoon")), (b.ML(3, 3, "ball", "counter"), b.ML(3, 3, "ball", "ball"))],
    "exit": [(b.ML(5, 2, "counter", "counter"), b.ML(5, 2, "duck", "duck"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the red ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the red ball (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'red'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 2}),
        dict(mode='point', prompt='Point to the odd one out.', correct_when='Points to the fish', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 3, 'color': 'brown'}, {'kind': 'fish', 'n': 1, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to all the leaves.', correct_when='Points to the 2 leaves', tool={'k': 'objects', 'items': [{'kind': 'leaf', 'n': 2, 'color': 'green'}, {'kind': 'ball', 'n': 1, 'color': 'brown'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the red socks.', choices=[1, 2, 3, 4], answers=[1, 3], at=[1, 3], correct_when='Points to the 2 red socks (1st and 3rd)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 2, 'color': 'red'}, {'kind': 'sock', 'n': 2, 'color': 'yellow'}]}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me what you see.', frame='The ___ is ___.', correct_when='Says it (or points while the adult says it): more red socks; fewer yellow socks', tool={'k': 'matchline', 'a': 6, 'b': 2, 'kind_a': 'sock', 'kind_b': 'sock'}),
        dict(mode='point', prompt='Point to the set that has more.', correct_when='Points to more beanbags; fewer balls', tool={'k': 'matchline', 'a': 4, 'b': 6, 'kind_a': 'ball', 'kind_b': 'cube'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the set that has more.', correct_when='Points to more strawberries; fewer oranges', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'orange', 'kind_b': 'strawberry', 'spread': 'tricky'}),
        dict(mode='tap', card='word', prompt='Which set has more, or are they the same?', choices=['acorns', 'leaves', 'the same'], answer='the same', correct_when='Taps “the same”: 4 acorns and 4 leaves, the same amount', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'acorn', 'kind_b': 'leaf'}),
        dict(mode='say', prompt='Who has more?', frame='It is ___.', correct_when='Says it (or points while the adult says it): the blue set has more', tool={'k': 'matchline', 'a': 5, 'b': 2, 'kind_a': 'cube', 'kind_b': 'cube'}),
        dict(mode='build', prompt='Make the sets the same.', correct_when='Builds it: 1 more spoon makes them the same', tool={'k': 'matchline', 'a': 4, 'b': 3, 'kind_a': 'cup', 'kind_b': 'spoon'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the set with more.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the set of 6 apples (bottom)', tool={'k': 'matchline', 'a': 3, 'b': 6, 'kind_a': 'apple', 'kind_b': 'apple', 'spread': 'tricky'}),
        dict(mode='point', prompt='Point to the set with fewer.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the set with 1 fish (top)', tool={'k': 'matchline', 'a': 1, 'b': 4, 'kind_a': 'fish', 'kind_b': 'fish'}),
        dict(mode='point', prompt='Point to the set with more.', correct_when='Points to lines from 2 spoons to 2 mugs; 2 mugs have no spoon; circle the mugs (more)', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'cup', 'kind_b': 'spoon'}),
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 3 balls drawn', tool={'k': 'matchline', 'a': 3, 'b': 0, 'kind_a': 'ball', 'kind_b': 'ball'}),
    ],
    "exit": [
        dict(mode='build', prompt='Show the set with more, then show the set with fewer.', correct_when='Builds it: the 5 yellow ducks: more; the 2 blue ducks: fewer. “This set has more.”', tool={'k': 'matchline', 'a': 5, 'b': 2, 'kind_a': 'duck', 'kind_b': 'duck'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import svg  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _lined_matched(a, b, s=72, gap=24):
    """two sets lined up one under the other, with the matching already done: a dashed line joins each pair."""
    pic = lined(a, b, s=s, gap=gap)
    k = min(a[1], b[1])
    lines = "".join(f'<line x1="{4+s/2+i*(s+gap)}" y1="{4+s}" x2="{4+s/2+i*(s+gap)}" y2="{4+s+30}" stroke="{BLU}" stroke-width="4" stroke-dasharray="6 4"/>'
                    for i in range(k))
    return pic.replace("</svg>", lines + "</svg>")


# decision 7: a partly worked We Do 1 (the I Do 2 type): the cars and teddies are lined up and matched; children say which set has more
add_problem(L, "wedo", dict(prompt="Line them up. Which set has more?", svg=_lined_matched(("car", 3), ("teddy", 5)),
                            a="more teddies; fewer cars",
                            notes="Partly worked: the sets are lined up and each car is matched to a teddy. Children look at the 2 teddies with no car and say which set has more. "
                                  "ASK: 'Does every teddy have a car?' (no) All say: 'There are more teddies. There are fewer cars.'"),
            dict(intro="In this problem we finish the last step.", point="Each car is matched to a teddy. 2 teddies have no car, so there are more teddies.",
                 steps=["The sets are lined up, one under one.", "Each car has a line to a teddy.", "Children point to the teddies with no car and say: more teddies."],
                 say="“Does every teddy have a car? Which set has some left over?”", student="“There are more teddies. There are fewer cars.”",
                 ell="Frame: “There are more ___.” Hands wide for “more”.", tier2="Line up 3 toy cars and 5 teddies (or cubes), one under one.",
                 watch="Choosing the cars (they look bigger). Response: “Look for the ones with no partner. Which set has some left over?”",
                 stuck="Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”",
                 tools=[CMP(3, 5), OB(("car", 3, None), ("teddy", 5, None))]),
            _S(["Put 3 toy cars in a line.", "Put 5 teddies (or cubes) under them, one under one.", "2 teddies have no car."], ["Draw 3 dots, then 5 dots under them.", "Join them. Ring the 2 with no partner."],
               "“The teddies have some left over, so there are more teddies.”", [OB(("car", 3, None), ("teddy", 5, None)), CMP(3, 5)]),
            best=[b.ML(3, 5, "car", "teddy"), b.OBI(("car", 3), ("teddy", 5)), b.CMP(3, 5)], tools=(b.OBI(("car", 3), ("teddy", 5)), b.ML(3, 5, "dot", "dot")),
            nopencil=dict(mode='point', prompt='Point to the set that has more.', choices=['top', 'bottom'], answer='bottom', at='bottom',
                          correct_when='Points to the teddies (bottom): more teddies; fewer cars', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'car', 'kind_b': 'teddy'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: circle the set with more (apples 3 and 6, then balls 5 and 2, cars 2 and 4 new)
def _more(kind, plural, top, bot, col, at):
    big, where = (top, "top") if top > bot else (bot, "bottom")
    small = min(top, bot)
    prob = dict(stars=1, prompt="Circle the set with more.", svg=_w(rows2((kind, top, col), (kind, bot, col))), a=f"the set of {big} {plural} ({where})")
    note = dict(intro=f"In this problem we compare {top} {plural} and {bot} {plural}.", point=f"★ {big} {plural} is more than {small}. Line them up: the set with some left over has more.",
                steps=["Look at the 2 sets.", "Match each one on top to one below.", "Some have no partner: that set has more.", f"Circle the {where} set."],
                tell="“Which set has some left over?”", ell=f"Frame: “This set has more {plural}.”", tier2=f"Build the 2 sets with counters: {top} and {bot}. Line them up.",
                watch="Circling the set with fewer. Response: “More has some left over. Match them. Which set has some left over?”",
                stuck="Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”",
                tools=[CMP(top, bot), OB((kind, top, None), (kind, bot, None))])
    sup = _S([f"Build the 2 sets with counters: {top} and {bot}.", "Line them up, one under one.", f"{big - small} counters have no partner."],
             [f"Join each {kind} on top to a {kind} below.", "Ring the set with some left over."], f"“{big} {plural} have some left over: more.”", [OB((kind, top, None), (kind, bot, None)), CMP(top, bot)])
    add_problem(L, "youdo", prob, note, sup, best=[b.ML(top, bot, kind, kind), b.CT(top, bot), b.OBI((kind, top), (kind, bot))],
                tools=(b.ML(top, bot, "counter", "counter"), b.ML(top, bot, kind, kind)),
                nopencil=dict(mode='point', prompt='Point to the set with more.', choices=['top', 'bottom'], answer=where, at=where,
                              correct_when=f'Points to the set of {big} {plural} ({where})', tool={'k': 'matchline', 'a': top, 'b': bot, 'kind_a': kind, 'kind_b': kind}),
                at=at)


_more("ball", "balls", 5, 2, BLU, 1)
_more("car", "cars", 2, 4, None, 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_M1 = "Reteach the prerequisite: match one to one: give each child a cup. “Does every child have a cup? Who has none?”"
_L1 = "Reteach the prerequisite: lots and not many: show a big pile and 2 cubes. Hands wide for “lots”, close for “not many”."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: the same: hold up a red sock. Find another red sock. “The same color.”")],
    "ido": [(None, _L1), (None, _M1)],
    "wedo": [(None, None), (None, _M1), (None, _M1), (None, _M1), (None, _M1)],
    "youdo": [(None, _M1), (None, None), (None, None), (None, _M1), (None, _M1), (None, _M1)],
    "exit": [("“Show me the set with more. Now show me the set with fewer.”", _L1)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Circle the set with more." (all that fit beside the exit ticket)
