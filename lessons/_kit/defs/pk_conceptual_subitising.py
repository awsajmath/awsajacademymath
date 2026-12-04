"""PK4 · Conceptual subitising (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 10: the teaching slides (what do you see? how do you see it? dots in
two boxed groups: 4 and 2 make 6, then 3 and 3; 2 and 6 make 8, then 5 and 3; 5 and 2 make 7, then 4 and 3; "___ is a
part and ___ is a part. The whole is ___."; your turn: arrangements of dots up to 8, make your own with 8 counters),
the step page and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, numcard, numcards, grid_of
from defs._w07_k import _w, _place, _size
from defs._pk_b4 import V, W, F, die, attach, parts, rings, tenframe, shape, INK


def _nums(*ns):
    return stack(*[numcard(n, w=56, h=62, fs=44) for n in ns], gap=10)


def _less(n=6, s=40):
    """a ten frame of n with the last counter crossed out (1 less)."""
    t = tenframe(n, s=s)
    i = n - 1
    c, r = i % 5, i // 5
    x, y = 4 + c * s, 4 + r * s
    w, h = _size(t)
    x_ = f'<line x1="{x+6}" y1="{y+6}" x2="{x+s-6}" y2="{y+s-6}" stroke="{INK}" stroke-width="4"/><line x1="{x+s-6}" y1="{y+6}" x2="{x+6}" y2="{y+s-6}" stroke="{INK}" stroke-width="4"/>'
    return svg._svg(w, h, _place(t, 0, 0) + x_)


L = dict(
    id="PK_Conceptual_subitising", warm_h=30, check_h=46,
    tools=["partwhole", "tenframe", "counters"],
    grade="PK4",
    title="Conceptual subitizing",
    slug="pk-conceptual-subitising",  # old title "Conceptual subitising" (UK spelling): the slug keeps the live URL
    ican="I can see the parts in 6, 7 and 8.",
    ccss="K.CC.B.5, K.OA.A.3",
    wrm="WRM Reception · Spring Block 3 · Step 10",
    warm_domains=["Number", "Number", "Number", "Shape"],
    warm=[],
    prereq=[
        dict(q=f'How many dots? Do not count.{V(die(5, s=90))}', a="5", slide="How many dots? Do not count."),
        dict(q=f'2 here and 3 here. How many in all?{V(parts(2, 3, step=34, r=13))}', a="5", slide="2 here and 3 here. How many in all?"),
    ],
    intro=dict(
        vocab=[("part", "a small group you can see"), ("whole", "all the dots"), ("how many", "count them: the last number we say")],
        svg=parts(4, 2, step=46, r=17, gap=34),
        rule="See the small groups. Put them together: the whole.",
        stem="___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="What do you see? How do you see it?", svg=parts(4, 2, step=56, r=21, gap=40), a="“4 is a part and 2 is a part. The whole is 6.”",
             notes="Show the dots for 2 seconds, then hide. ASK: 'What did you see?' Show again. SAY: 'I see 4 here, like a dice. I see 2 there.' "
                   "Point to each part, then sweep both: 'The whole is 6.' All say the stem."),
        dict(prompt="Can you see it in a different way?", svg=parts("3row", "3row", step=56, r=21, gap=40), a="“3 is a part and 3 is a part. The whole is 6.”",
             notes="SAY: 'The same 6. New parts.' Point: 3 here, 3 there. All say the stem. ASK: 'Is it still 6?'"),
    ],
    wedo=[
        dict(prompt="What do you see? How do you see it?", svg=parts("2col", 6, step=52, r=20, gap=36), a="“2 is a part and 6 is a part. The whole is 8.”",
             notes="Flash, then show. Children say the parts first, then the whole. ASK: 'How did you see 6?' (3 and 3, or 2 rows)"),
        dict(prompt="Can you see it in a different way?", svg=parts(5, "3row", step=52, r=20, gap=36), a="“5 is a part and 3 is a part. The whole is 8.”",
             notes="5 like a dice and 3 in a line. All say the stem. SAY: 'The same 8, new parts.'"),
        dict(prompt="What do you see? How do you see it?", svg=parts(5, "2row", step=52, r=20, gap=36), a="“5 is a part and 2 is a part. The whole is 7.”",
             notes="Flash, then show. A child points to each part. All say the stem."),
        dict(prompt="Can you see it in a different way?", svg=parts(4, "3tri", step=52, r=20, gap=36), a="“4 is a part and 3 is a part. The whole is 7.”",
             notes="Partners say what they see. Then each pair makes their own 7 with counters and asks: 'What do you see?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the parts. Circle the whole.", svg=_w(side(parts(5, 1, step=40, r=15, gap=26), _nums(6, 7, 8), gap=40)), a="6 (5 and 1)"),
        dict(stars=1, prompt="Draw a loop around each part.", svg=_w(parts(4, "2row", step=46, r=18, gap=60, box=False)), a="a loop around the 4 and a loop around the 2"),
        dict(stars=2, prompt="Color 2 parts: one red, one blue. Show 7.", svg=_w(rings(7, per=4, s=60, gap=18)), a="7 colored in 2 parts, for example 4 red and 3 blue"),
        dict(stars=3, prompt="Circle the card that shows 8.", svg=_w(stack(F(parts(4, 3, step=30, r=12, gap=20)), F(parts(4, 4, step=30, r=12, gap=20)), gap=16)),
             a="the bottom card (4 and 4 make 8)"),
    ],
    exit=[
        dict(wide=True, prompt="Say the parts and the whole. Then show 7 a different way.", svg=parts(6, 1, step=60, r=22, gap=50), work="", multistep=False,
             a="“6 is a part and 1 is a part. The whole is 7.” A different way: for example 4 and 3, or 5 and 2"),
    ],
)
L["warm4"] = [
    W("Count the bees.", grid_of("bee", 4, per=2, s=70, gap=20), "4", "Count the bees.", "Number", "fluency"),
    W("Double 3 is ___. Circle.", side(F(side(die(3, s=64), die(3, s=64), gap=10), pad=8), _nums(5, 6, 7), gap=20), "6", "Double 3 is ... Circle the number.", "Number", "last week"),
    W("6 counters. 1 less. Circle how many.", stack(_less(6, s=40), numcards([4, 5, 6], w=50, h=58, fs=40, gap=14, write=False), gap=14),
      "5", "6 counters. 1 less. Circle how many.", "Number", "last month"),
    W("Circle the rectangle.", side(F(shape("triangle", 66)), F(shape("rectangle", 56)), F(shape("circle", 66)), gap=16),
      "the rectangle (in the middle)", "Circle the rectangle.", "Shape", "last term"),
]
L["student_intro"] = "In this lesson we will see the parts in 6, 7 and 8 without counting."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 10), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 10 · Conceptual subitizing"
L["guide_url"] = "https://drive.google.com/file/d/1mUPwFVwNOX9KdUVHFCJviQoZS15Wt7vW/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We see 6, 7 and 8 as small groups we know without counting: “___ is a part and ___ is a part. The whole is ___.”</p>
<div class="dnm"><b>Do not miss:</b> see the parts first, then say the whole. Flash, then show.</div>
<h4>Key model</h4><p>Dots in 2 boxed groups (dice patterns and lines).</p>
<h4>Avoid</h4><p>Counting in ones as the first move. + and = signs.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), doubles (last week), 1 less (last month), shapes (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>See 5 on a dice without counting.</li><li>Combine 2 and 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot subitize up to 5 at a glance, they cannot yet see the parts of 6 to 8. Practice 2, 3, 4, 5 on dice first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = a small group you can see</li><li><b>whole</b> = all the dots</li><li><b>how many</b> = count them: the last number we say</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“Can you see it in a different way?”</li></ul>
<h4>Routine</h4><p>Flash, see the parts, say the parts, say the whole, show again to check.</p>
<h4>Resources</h4><p>Dot cards or plates in 2 colors, counters, dice.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 and 2: the whole is 6.</li><li>The same 6 as 3 and 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every dot:</b> “Look for a group you know. A dice 4?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>8 as 2 and 6, then 5 and 3; 7 as 5 and 2, then 4 and 3. Partners make their own 7.</p>
<h4>Watch for</h4><ul><li><b>Says one part as the whole:</b> “That is a part. What is the whole?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters in 2 colors on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: see the parts, say the whole. Leave coloring 7 (★★) and which shows 8 (★★★) until wholes to 6 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, say it)</h4><ul><li>Show 6 and 1: “___ is a part and ___ is a part. The whole is ___.” (6, 1, 7)</li><li>“Show me 7 a different way.” (for example 4 and 3)</li></ul>
<h4>Show call</h4><p>Flash a dice 4 and 1 more. “What did you see? How did you see it?” (4 and 1, the whole is 5)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___ here and ___ there.” “___ is a part and ___ is a part. The whole is ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 10 slides and the dot arrangement activity, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each bee; show 3 fingers on each hand; take 1 real counter away; trace each shape.")
L["learn_guide"] = _gd(intro="In this lesson we will see the parts in 6, 7 and 8 without counting.",
                       point="See the parts you know, then say the whole.",
                       ell="Pre-teach 3 words: part (cup a hand around a group), whole (sweep both hands around all), how many (open hands).",
                       student="“___ is a part and ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Dot cards in 2 colors, one color for each part. Keep the card in view.")
attach(L,
    prereq=[
        _gd(intro="In this problem we see 5 without counting.", steps=["Look at the dots.", "See the dice pattern.", "Say: “5.”"],
            tools=[{"k": "dotcards", "n": 5, "layout": "dice", "flash": 2}, {"k": "dice", "n": 1, "value": 5}],
            point="We know the dice 5 without counting: 4 corners and 1 in the middle.", say="“How many? Do not count. How did you know?”", ell="Frame: “I see 5.”",
            tier2="Flash real dice for 2 to 5.",
            watch="Counting each dot. Response: “It is a dice pattern: 4 corners and 1 in the middle. You know it.”",
            stuck="Gate: if subitizing to 5 is not instant, practice dice and finger patterns before the lesson."),
        _gd(intro="In this problem we put 2 groups together.", steps=["See 2.", "See 3.", "Say: “5 in all.”"],
            tools=[{"k": "partwhole", "whole": 5, "parts": [2, 3]}],
            point="2 and 3 make 5. “In all” means both groups.", say="“How many in all? How do you know?”", ell="Frame: “There are 2 here and 3 here.”",
            tier2="Push 2 real groups of counters together.",
            watch="Saying 3. Response: “That is one group. “In all” means all of them: 2 and 3.”"),
    ],
    ido=[
        _gd(intro="In this problem we see 4 and 2.", steps=["Flash the dots.", "See 4: a dice pattern.", "See 2.", "Say: “The whole is 6.”"],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}],
            point="See small parts we know, then put them together: 4 and 2 make the whole, 6.", say="“What do you see? How do you see it?”", student="“4 is a part and 2 is a part. The whole is 6.”",
            ell="Cup a hand around each part.", tier2="Show the parts in 2 colors.",
            watch="Counting all 6 in ones. Response: “Find a group you know first: a square of 4. Then 2 more.”"),
        _gd(intro="In this problem we see 6 a different way.", steps=["See 3 on the left.", "See 3 on the right.", "Say: “The whole is 6.”"],
            tools=[{"k": "partwhole", "whole": 6, "parts": [3, 3]}],
            point="The same 6 dots can be seen as new parts: 3 and 3. It is still 6, because no dot changed.", say="“Can you see it in a different way? Is it still 6? Why?”", student="“3 is a part and 3 is a part. The whole is 6.”",
            ell="Frame: “I can see ___ here and ___ there.”", tier2="Cover one part, then the other.",
            watch="Thinking it is a new number. Response: “The dots did not change. Count to check: still 6.”"),
    ],
    wedo=[
        _gd(intro="In this problem we see 2 and 6.", steps=["See 2.", "See 6: 2 rows of 3.", "Say: “The whole is 8.”"],
            tools=[{"k": "partwhole", "whole": 8, "parts": [2, 6]}],
            point="8 is 2 and 6. We see 6 as 3 and 3, then 2 more.", say="“How did you see 6? How many in all?”", student="“2 is a part and 6 is a part. The whole is 8.”",
            ell="Frame: “___ is a part.”", tier2="Build it with counters in 2 colors.",
            watch="Counting the 6 in ones. Response: “Look: 3 and 3. We know that is 6.”"),
        _gd(intro="In this problem we see 8 a different way.", steps=["See 5: a dice.", "See 3: a line.", "Say: “The whole is 8.”"],
            tools=[{"k": "partwhole", "whole": 8, "parts": [5, 3]}],
            point="8 is also 5 and 3. Different parts, the same whole.", say="“Can you see it in a different way? Is it still 8?”", student="“5 is a part and 3 is a part. The whole is 8.”",
            ell="Frame: “The whole is ___.”", tier2="Flash longer; keep the card visible.",
            watch="Saying 5 as the whole. Response: “5 is a part. Both parts together are the whole.”"),
        _gd(intro="In this problem we see 5 and 2.", steps=["See 5.", "See 2.", "Say: “The whole is 7.”"],
            tools=[{"k": "partwhole", "whole": 7, "parts": [5, 2]}],
            point="7 is 5 and 2: a full hand and 2 more.", say="“What do you see? How do you see it?”", student="“5 is a part and 2 is a part. The whole is 7.”",
            ell="Partner rehearsal of the stem.", tier2="Show 5 on one hand and 2 on the other.",
            watch="Saying 8. Response: “Show 5 fingers and 2 more. Count: 7.”"),
        _gd(intro="In this problem we see 7 a different way.", steps=["See 4: a square.", "See 3: a triangle.", "Say: “The whole is 7.”"],
            tools=[{"k": "partwhole", "whole": 7, "parts": [4, 3]}],
            point="7 is also 4 and 3. We see the square of 4 and a line of 3.", say="“Can you see it in a different way? How do you know it is still 7?”", student="“4 is a part and 3 is a part. The whole is 7.”",
            ell="Frame: “I can see ___ here and ___ there.”", tier2="Make it with real counters.",
            watch="Counting in ones. Response: “4 is a square. You know it. Then 3 more.”"),
    ],
    youdo=[
        _gd(intro="In this problem we see the parts and find the whole.", steps=["See 5.", "See 1.", "Circle 6."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [5, 1]}],
            point="See the parts, then the whole: 5 and 1 make 6.", ell="Frame: “The whole is 6.”", tier2="Cover each part, say it, then uncover.",
            tell="“See the parts first.”",
            watch="Circling 5. Response: “5 is a part. Both parts together are the whole?”"),
        _gd(intro="In this problem we draw a loop around each part.", steps=["Find the 4.", "Draw a loop around it.", "Find the 2. Draw a loop."],
            tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}],
            point="A loop shows each part we see: 4 and 2.", ell="Frame: “4 is a part and 2 is a part.”", tier2="Trace each group with a finger first.",
            tell="“One loop for each part.”",
            watch="One loop around all. Response: “That is the whole. Show the small parts you see.”"),
        _gd(intro="In this problem we color 7 in 2 parts.", steps=["Color some red.", "Color the rest blue.", "Say the parts."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [4, 3]}],
            point="★★ Each color is a part; all the dots are the whole, 7.", ell="Frame: “___ is a part and ___ is a part. The whole is 7.”", tier2="Use red and blue counters first.",
            tell="“Two colors. All 7 dots.”",
            watch="Leaving dots white. Response: “Every dot is in the whole. Color every dot, red or blue.”"),
        _gd(intro="In this problem we find the card that shows 8.", steps=["See the parts: 4 and 3, 4 and 4.", "Find the whole 8.", "Circle it."],
            tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}],
            point="★★★ See the parts to find the whole: 4 and 4 make 8.", ell="Frame: “4 and 4. The whole is 8.”", tier2="Count to check after choosing.",
            tell="“See the parts, then the whole.”",
            watch="Circling 4 and 3. Response: “4 and 3: is the whole 8? Count to check: 7.”", reveals="Uses parts to find the whole. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we say the parts and the whole.", steps=["See 6 and 1.", "Say the stem.", "Show 7 a different way."],
            tools=[{"k": "partwhole", "whole": 7, "parts": [6, 1]}],
            point="See the parts to name the whole; see 7 another way, still 7, because the dots do not change.", reveals="Says 6, 1, 7 and shows another way (4 and 3, 5 and 2).",
            ell="Frame: “___ is a part and ___ is a part. The whole is ___.”", tier2="Allow counters to show the new way.",
            watch="Counting in ones before speaking. Note it; do not correct during the exit ticket."),
    ],
)


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


def _see(a, b, how_a, how_b):
    """the whole a + b seen as 2 known groups (how_a, how_b: what each group looks like)."""
    w = a + b
    return _S([f"Make the dots with red and yellow counters: {a} red ({how_a}) and {b} yellow ({how_b}).", "Cover them. Lift your hand for 2 seconds. Say what you saw.",
               f"Push the 2 groups together. Count to check: {w}."],
              [f"Draw a loop around the {a}. Draw a loop around the {b}.", f"Say each part, then the whole: {w}."],
              f"“{a} is a part and {b} is a part. The whole is {w}.” We see groups we know, so we do not count in ones.",
              [{"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b], "flash": 2}, {"k": "partwhole", "whole": w, "parts": [a, b]}])


_add26(L, {
    "prereq": [
        _S(["Make 5 with counters, like the dice: 4 corners and 1 in the middle.", "Cover it. Lift your hand for a second. Say how many."],
           ["Look at the dice: 4 corners and 1 in the middle.", "Say 5 without counting."], "“4 corners and 1 in the middle: 5.”",
           [{"k": "dotcards", "n": 5, "layout": "dice", "flash": 2}, {"k": "dice", "n": 1, "value": 5}]),
        _S(["Put 2 counters on one mat and 3 on another.", "Push the mats together. Count all: 5."], ["Point to the 2, then the 3.", "Count on from 2: 3, 4, 5."],
           "“2 and 3 make 5. There are 5 in all.”", [{"k": "partwhole", "whole": 5, "parts": [2, 3]}, {"k": "dotcards", "n": 5, "layout": "frame", "parts": [2, 3]}]),
    ],
    "ido": [_see(4, 2, "a dice 4", "a pair"), _see(3, 3, "a line", "a line")],
    "wedo": [_see(2, 6, "a pair", "2 rows of 3"), _see(5, 3, "a dice 5", "a line"), _see(5, 2, "a dice 5", "a pair"), _see(4, 3, "a dice 4", "a triangle")],
    "youdo": [_see(5, 1, "a dice 5", "one dot"), _see(4, 2, "a dice 4", "a pair"),
              _S(["Take 7 counters: 4 red and 3 blue.", "Put them on the 7 circles: red first, then blue.", "Count each color, then all: 7."],
                 ["Color 4 circles red and 3 circles blue.", "Say: “4 and 3. The whole is 7.”"],
                 "“4 is a part and 3 is a part. The whole is 7.” Other parts work too: 5 and 2.",
                 [{"k": "dotcards", "n": 7, "layout": "frame", "parts": [4, 3]}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}]),
              _S(["Make both cards with counters: 4 and 3, then 4 and 4.", "Count each card to check: 7, then 8."],
                 ["Look at each card: 4 and 3 is 7. 4 and 4 is 8.", "Circle the card with 4 and 4."],
                 "“4 and 4 make 8. 4 and 3 make 7, not 8.”",
                 [{"k": "dotcards", "n": 8, "layout": "frame", "parts": [4, 4], "flash": 2}, {"k": "dotcards", "n": 7, "layout": "frame", "parts": [4, 3]}])],
    "exit": [_S(["Make 6 red and 1 yellow counter.", "Say the parts and the whole: 6 and 1, 7.", "Move counters to show 7 a new way: 4 and 3."],
                ["Draw a loop around 6 and around 1.", "Draw 7 dots again as 4 and 3."],
                "“6 is a part and 1 is a part. The whole is 7.” “4 and 3 make 7 too.”",
                [{"k": "dotcards", "n": 7, "layout": "frame", "parts": [6, 1], "flash": 2}, {"k": "partwhole", "whole": 7, "parts": [6, 1]}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the bees.", steps=["Touch each bee.", "Say one number for each bee.", "The last number is 4."],
          point="One touch, one number. The last number tells how many.", ell="Frame: “There are 4 bees.”", tier2="Put a counter on each bee.",
          watch="Counting a bee twice. Response: “Put a counter on each bee so we count it once.”", tools=[{"k": "counters", "n": 4, "color": "yellow"}],
          support=_S(["Put a counter on each bee.", "Move each counter into a line and count: 1 to 4."], ["Look: 2 on top and 2 below make a square: 4."],
                     "“The last number tells how many: 4.”", [{"k": "counters", "n": 4, "color": "yellow", "rows": 2}, {"k": "dotcards", "n": 4}])),
    _gd26(intro="In this box we find double 3.", steps=["Look at the 2 dice: 3 and 3.", "Put them together: 6.", "Circle 6."],
          point="A double is 2 groups that are the same. 3 and 3 make 6.", ell="Frame: “Double 3 is 6.”", tier2="Show 3 fingers on each hand.",
          watch="Circling 3. Response: “3 is one dice. Double means both. Count both.”", tools=[{"k": "dice", "n": 2, "values": [3, 3], "doubles": True}],
          support=_S(["Show 3 fingers on each hand.", "Count all the fingers: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."],
                     "“3 and 3 make 6. Double 3 is 6.”", [{"k": "dice", "n": 2, "values": [3, 3], "doubles": True}, {"k": "fingers", "n": 6}])),
    _gd26(intro="In this box we find 1 less than 6.", steps=["Count the ten frame: 6.", "1 counter is crossed out.", "Count what is left: 5. Circle 5."],
          point="1 less is the number before. 1 less than 6 is 5.", ell="Frame: “1 less than 6 is 5.”", tier2="Put 6 counters, take 1 away, count.",
          watch="Circling 6. Response: “1 is taken away. Count the ones left.”", tools=[{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [5]}],
          support=_S(["Put 6 counters in a ten frame.", "Take 1 away.", "Count what is left: 5."], ["Point to 6 on a number track.", "Step back 1 box: 5."],
                     "“1 less than 6 is 5. It is the number before.”", [{"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [5]}])),
    _gd26(intro="In this box we find the rectangle.", steps=["Look at each shape.", "Find the shape with 4 sides and 4 corners.", "Circle it."],
          point="A rectangle has 4 straight sides and 4 corners.", ell="Frame: “It has 4 sides. It is a rectangle.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3. A rectangle has 4.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "rectangle", "circle"], "show": ["sides"]}],
          support=_S(["Hold a real rectangle, triangle and circle.", "Count the sides of each with a finger."], ["Number the sides in the picture: 1, 2, 3, 4.", "4 sides: the rectangle."],
                     "“4 sides, 4 corners: a rectangle.”", [{"k": "shapes2d", "shapes": ["triangle", "rectangle", "circle"], "show": ["sides"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SB = lambda w, a, s=2: [b.FD(w, "random", s, parts=[a, w - a]), b.DC(w, "frame", parts=[a, w - a], flash=s), b.PW(w, [a, w - a])]
_SS = lambda w, a, s=2: (b.DC(w, "frame", parts=[a, w - a], flash=s), b.PW(w, [a, w - a]))
set_best(L, {
    "warm": [
        [b.CM(4, "counter", "array"), b.DC(4, "dice"), b.CN(4, rows=2, color="yellow")],
        [b.DI(3, 3, doubles=True), b.FG(6), b.DC(6, "dice", parts=[3, 3])],
        [b.TF(6), b.NT(1, 10, marker=6, hide=[5]), b.FG(6)],
        [b.S2("triangle", "rectangle", "circle", show=["sides"], hide=True), b.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"])],
    ],
    "prereq": [
        [b.FD(5, "dice", 2), b.DC(5, "dice", flash=2), b.DI(5)],
        [b.MAT(5, [2, 3], start="parts"), b.PW(5, [2, 3]), b.DC(5, "frame", parts=[2, 3])],
    ],
    "ido": [_SB(6, 4), _SB(6, 3)],
    "wedo": [_SB(8, 2), _SB(8, 5), _SB(7, 5), _SB(7, 4)],
    "youdo": [_SB(6, 5), _SB(6, 4), [b.DC(7, "frame", parts=[4, 3]), b.PW(7, [4, 3]), b.TF(4, 3)], [b.FD(8, "random", 2, parts=[4, 4]), b.DC(8, "frame", parts=[4, 4]), b.DC(7, "frame", parts=[4, 3])]],
    "exit": [[b.FD(7, "random", 2, parts=[6, 1]), b.DC(7, "frame", parts=[6, 1], flash=2), b.PW(7, [4, 3])]],
})
set_support_tools(L, {
    "warm": [(b.CN(4, rows=2, color="yellow"), b.DC(4, "dice")), (b.FG(6), b.DC(6, "dice", parts=[3, 3])), (b.TF(6), b.NT(1, 10, marker=6, hide=[5])),
             (b.PB(["square", "triangle"]), b.S2("triangle", "rectangle", "circle", show=["sides"]))],
    "prereq": [(b.DC(5, "dice", flash=2), b.DI(5)), (b.MAT(5, [2, 3], start="parts"), b.DC(5, "frame", parts=[2, 3]))],
    "ido": [_SS(6, 4), _SS(6, 3)],
    "wedo": [_SS(8, 2), _SS(8, 5), _SS(7, 5), _SS(7, 4)],
    "youdo": [_SS(6, 5), _SS(6, 4), (b.TF(4, 3), b.PW(7, [4, 3])), (b.DC(8, "frame", parts=[4, 4], flash=2), b.DC(7, "frame", parts=[4, 3]))],
    "exit": [(b.DC(7, "frame", parts=[6, 1], flash=2), [b.PW(7, [6, 1]), b.PW(7, [4, 3])])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bees on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'counter', 'layout': 'array'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'dice', 'n': 2, 'values': [3, 3], 'doubles': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='point', prompt='Point to the rectangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'rectangle', 'circle'], 'show': ['sides'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'flash': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'parts'}),
    ],
    "ido": [
        dict(mode='say', prompt='How do you see it?', frame='4 is a part and 2 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “4 is a part and 2 is a part. The whole is 6.”', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [4, 2], 'flash': 2}),
        dict(mode='say', prompt='Can you see it in a different way?', frame='3 is a part and 3 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “3 is a part and 3 is a part. The whole is 6.”', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [3, 3], 'flash': 2}),
    ],
    "wedo": [
        dict(mode='say', prompt='How do you see it?', frame='2 is a part and 6 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “2 is a part and 6 is a part. The whole is 8.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [2, 6], 'flash': 2}),
        dict(mode='say', prompt='Can you see it in a different way?', frame='5 is a part and 3 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “5 is a part and 3 is a part. The whole is 8.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [5, 3], 'flash': 2}),
        dict(mode='say', prompt='How do you see it?', frame='5 is a part and 2 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “5 is a part and 2 is a part. The whole is 7.”', tool={'k': 'dotcards', 'n': 7, 'layout': 'frame', 'parts': [5, 2], 'flash': 2}),
        dict(mode='say', prompt='Can you see it in a different way?', frame='4 is a part and 3 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “4 is a part and 3 is a part. The whole is 7.”', tool={'k': 'dotcards', 'n': 7, 'layout': 'frame', 'parts': [4, 3], 'flash': 2}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the whole.', correct_when='Points to 6 (5 and 1)', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [5, 1], 'flash': 2}),
        dict(mode='point', prompt='Point to each part.', correct_when='Points to or traces a loop around the 4 and a loop around the 2', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [4, 2], 'flash': 2}),
        dict(mode='build', prompt='Put a counter on 2 parts: one red, one blue.', correct_when='Builds it: 7 colored in 2 parts, for example 4 red and 3 blue', tool={'k': 'dotcards', 'n': 7, 'layout': 'frame', 'parts': [4, 3]}),
        dict(mode='point', prompt='Point to the card that shows 8.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom card (4 and 4 make 8)', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [4, 4]}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the parts and the whole.', frame='6 is a part and 1 is a part. The whole is ___.', correct_when='Says it (or points while the adult says it): “6 is a part and 1 is a part. The whole is 7.” A different way: for example 4 and 3, or 5 ...', tool={'k': 'dotcards', 'n': 7, 'layout': 'frame', 'parts': [6, 1], 'flash': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the first part is seen and said (4); students say the other part and the whole
add_problem(L, "wedo", dict(prompt="What do you see? How do you see it?", svg=parts(4, 4, step=56, r=21, gap=40),
                            work=_fr("4 is a part.") + _fr("___ is a part. The whole is ___."), a="“4 is a part and 4 is a part. The whole is 8.”",
                            notes="Partly worked: the first part is already seen and said: 4, like a dice. Students see the other part (4), say the whole (8) and the stem."),
            dict(intro="In this problem we finish the last step.", point="8 is 4 and 4. One part is said: 4. The other part is 4 too. The whole is 8.",
                 steps=["Read the first line: 4 is a part.", "Look at the other box: 4, like a dice.", "Say the stem with the whole: 8."],
                 say="“This part is 4. What is the other part? What is the whole?”", student="“4 is a part and 4 is a part. The whole is 8.”",
                 ell="Cover one part: “a part”. Sweep both: “the whole”.", tier2="Make 4 and 4 with counters in 2 colors.",
                 watch="Saying 4 for the whole. Response: “4 is one part. Put both parts together: the whole.”",
                 stuck="Reteach the prerequisite: see 4 without counting. Flash a dice of 4: a square, 4.", tools=[{"k": "partwhole", "whole": 8, "parts": [4, 4]}]),
            _see(4, 4, "a dice 4", "a dice 4"), best=_SB(8, 4), tools=_SS(8, 4),
            nopencil=dict(mode='say', prompt='How do you see it?', frame='4 is a part and ___ is a part. The whole is ___.',
                          correct_when='Says it (or points while the adult says it): “4 is a part and 4 is a part. The whole is 8.”',
                          tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [4, 4], 'flash': 2}), at=0)
# decision 7: 3 ★ problems of one type in a row (find the parts, circle the whole): 5 and 1, a new 5 and 2, a new 2 and 6
for _k1, _k2, _a, _c, _h1, _h2, _at in ((5, "2row", 5, 2, "a dice 5", "a pair", 1), ("2col", 6, 2, 6, "a pair", "a dice 6", 2)):
    _wh = _a + _c
    add_problem(L, "youdo", dict(stars=1, prompt="Find the parts. Circle the whole.", svg=_w(side(parts(_k1, _k2, step=40, r=15, gap=26), _nums(6, 7, 8), gap=40)), a=f"{_wh} ({_a} and {_c})"),
                dict(intro="In this problem we find the parts and the whole.", steps=[f"See the parts: {_a} and {_c}.", f"Put them together: {_wh}.", f"Circle {_wh}."],
                     tools=[{"k": "partwhole", "whole": _wh, "parts": [_a, _c]}],
                     point=f"★ See each part without counting: {_a} and {_c}. Together they make {_wh}.", ell=f"Frame: “{_a} is a part and {_c} is a part. The whole is {_wh}.”",
                     tier2="Copy the dots with counters.", tell="“Find the parts first.”", watch=f"Circling {_a} (one part). Response: “That is a part. Put both parts together.”",
                     stuck=f"Reteach the prerequisite: see small groups without counting. Flash {_h1} and {_h2}. Say each one."),
                _see(_a, _c, _h1, _h2), best=_SB(_wh, _a), tools=_SS(_wh, _a),
                nopencil=dict(mode='point', prompt='Point to the whole.', correct_when=f'Points to {_wh} ({_a} and {_c})',
                              tool={'k': 'dotcards', 'n': _wh, 'layout': 'frame', 'parts': [_a, _c], 'flash': 2}), at=_at)
set_stars(L["youdo"][3], 2)     # "Draw a loop around each part." follows as ★★
_S5 = "Reteach the prerequisite: see small groups to 5 without counting. Flash dice faces 1 to 5. Say each one."
_P2 = "Reteach the prerequisite: part and whole. Cover one group with your hand: a part. Lift your hand: the whole."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: put 2 groups together. Make 2 and 3 with counters. Push them together and count: 5.")],
    "ido": [(None, _S5), (None, _P2)],
    "wedo": [(None, None), (None, _S5), (None, _P2), (None, _S5), (None, _P2)],
    "youdo": [(None, _S5), (None, _S5), (None, _S5), (None, _P2), (None, "Reteach the prerequisite: 2 colors show 2 parts. Make 7 with 4 red and 3 blue counters."),
              (None, "Reteach the prerequisite: 4 and 4 make 8. Show 4 fingers on each hand.")],
    "exit": [("“What do you see? Say the parts, then the whole.”", _S5)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the ★ "Find the parts. Circle the whole." problems
