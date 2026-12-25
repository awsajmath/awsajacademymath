"""PK4 · Represent 4 and 5.
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 3: the teaching slides (4 shells in a line, then 4 shown
different ways: 1 and 3, 2 and 2, 3 and 1; I know there are ___ because I can see ___ and ___), the step page (notes
and guidance, key questions, sentence stems, adult-led activities: Kipper's birthday dough cakes with candles matched to
birthday cards 1 to 5, shells in patterns, fingers on one or two hands, 4 or 5 tiles) and its Guide D teaching guide.
Sheet ideas: MW4K Count and Color, Matching Objects and Numbers and Coloring the Candies sheets. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (pkpic, one, choose, frame, side, stack, caption, numcards, line_of, grid_of, pos, fiveframe, hand,
                        cake, loop_around, drawbox, dice_of, numcard)

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)


def _sizes(kind, sizes, gap=30, col=None):
    """the same picture in different sizes, standing on one line."""
    H = max(sizes)
    body, x = "", 4
    for s in sizes:
        body += pkpic(kind, x + s / 2, 4 + H - s / 2, s, col)
        x += s + gap
    return svg._svg(x - gap + 4, H + 8, body)


L = dict(
    id="PK_Represent_4_and_5", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "dots", "cube"],
    grade="PK4",
    title="Represent 4 and 5",
    ican="I can show 4 and 5 in different ways.",
    ccss="K.CC.A.3, K.CC.B.5",
    wrm="WRM Reception · Autumn Block 5 · Step 3",
    warm_domains=["Position", "Size"],
    warm=[
        dict(low=dict(q=f'Circle the ball <b>in</b> the box.{V(side(F(pos("ball", "next", "box", W=180, H=130)), F(pos("ball", "in", "box", W=180, H=130)), gap=24))}',
                      a="the picture on the right", slide="Circle the ball in the box."),
             high=dict(q=f'Circle the dog <b>between</b> the trees.{V(side(F(pos("dog", "next", "trees", W=170, H=130)), F(pos("dog", "between", "trees", W=170, H=130)), gap=24))}',
                       a="the picture on the right", slide="Circle the dog between the trees.")),
        dict(low=dict(q=f'Circle the <b>small</b> apple.{V(_sizes("apple", [110, 54], gap=60))}', a="the small apple (on the right)", slide="Circle the small apple."),
             high=dict(q=f'Circle the <b>biggest</b> fish.{V(_sizes("fish", [60, 100, 80], gap=30))}', a="the middle fish", slide="Circle the biggest fish.")),
    ],
    prereq=[
        dict(q=f'How many shells? Touch and count.{V(line_of("shell", 5, s=64, gap=22))}', a="5", slide="How many shells? Touch and count."),
        dict(q=f'Circle the number <b>4</b>.{V(numcards([2, 4, 5], w=70, h=84, fs=56, gap=40, write=False))}', a="4 (in the middle)", slide="Circle the number 4."),
    ],
    intro=dict(
        vocab=[("in all", "all of them"), ("the same", "the same how many"), ("full", "no gaps left")],
        svg=side(caption(loop_around(grid_of("shell", 5, per=3, s=54, gap=12)), "in all"),
                 caption(side(line_of("shell", 4, s=44, gap=8), grid_of("shell", 4, per=2, s=44, gap=8), gap=24), "the same"),
                 caption(fiveframe(5, s=52), "full"), gap=46),
        rule="4 and 5 can look different ways. Count to check: it is still the same number.",
        stem="There are ___ in all. I can see ___ and ___.",
    ),
    ido=[
        dict(prompt="How many shells?", svg=line_of("shell", 4, s=120, gap=40),
             a="4 shells. “There are 4 shells in all.”",
             notes="SAY: 'I found shells on the beach.' DO: Touch and count: 1, 2, 3, 4. SAY: 'There are 4 shells in all.' Children show 4 fingers. "
                   "Put 4 real shells in a line on the visualizer."),
        dict(prompt="I move the shells. How many now?", svg=grid_of("shell", 4, per=2, s=120, gap=50),
             a="Still 4. “I can see 2 and 2.”",
             notes="DO: Move the 4 real shells into 2 rows of 2. ASK: 'How many now? Did I add any? Did I take any away?' "
                   "SAY: 'I can see 2 and 2. There are still 4 shells.' Count to check: 1, 2, 3, 4. SAY: 'Different way, same number.'"),
    ],
    wedo=[
        dict(prompt="How many dates? What can you see?", svg=side(loop_around(line_of("date", 1, s=100)), loop_around(line_of("date", 3, s=100, gap=30)), gap=50),
             a="4 dates. “I can see 1 and 3.”",
             notes="ASK: 'How many dates in all?' Count together: 4. ASK: 'What groups can you see?' Point to each loop. "
                   "All say: 'I know there are 4 because I can see 1 and 3.' Then a child moves real dates (or counters) to show 2 and 2: still 4."),
        dict(prompt="Show 5 on your fingers. Can you show it another way?", svg=side(hand(5, 170), stack(side(hand(3, 150), hand(2, 150), gap=24), gap=0), gap=90),
             a="5 on one hand, or 3 and 2 on two hands",
             notes="SAY: 'Show me 5 on your fingers.' Most show one whole hand. ASK: 'Can you show 5 with two hands?' Look for 3 and 2, or 4 and 1. "
                   "Count each child's fingers to check. SAY: 'One hand or two hands: it is still 5.'"),
        dict(prompt="How many counters? How many gaps?", svg=fiveframe(4, s=110),
             a="4 counters, 1 gap. Full would be 5.",
             notes="ASK: 'How many counters?' Count: 4. ASK: 'Is the five frame full?' No: 1 gap. SAY: 'Full is 5. 1 gap is 4.' "
                   "A child puts 1 more counter in: now it is full: 5. Take it out again: 4."),
        dict(prompt="Joud is 4. Which cake has the right candles?", svg=side(numcard(4, w=100, h=120, fs=80, fill="#fff3c4"), cake(5, s=210), cake(4, s=210), gap=44),
             a="the cake on the right (4 candles)",
             notes="SAY: 'Kipper is 4 today. The birthday card says 4.' ASK: 'Which cake has 4 candles?' Count each cake together: 4, then 5. "
                   "A child points to the cake with 4. Then children make dough cakes with 4 or 5 straws for candles and match them to birthday cards 4 and 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 5 candles on the cake.", svg=_w(cake(0, s=300)),
             a="5 candles drawn on the cake"),
        dict(stars=1, prompt="Color 4 boxes. Leave 1 gap.", svg=_w(fiveframe(0, s=86)),
             a="4 boxes colored, 1 box left white"),
        dict(stars=2, prompt="How many camels? Circle the number.", svg=_w(stack(grid_of("camel", 4, per=2, s=96, gap=34), numcards([3, 4, 5], w=74, h=86, fs=58, gap=40, write=False), gap=26)),
             a="4 (the 4 circled)"),
        dict(stars=3, prompt="Draw 4 dots a different way.", svg=_w(stack(line_of("dot", 4, s=44, gap=26), drawbox(260, 200, write=False), gap=26)),
             a="4 dots in a new arrangement (not a line)"),
    ],
    exit=[
        # picture fixes (4 Dec): number cards to circle on paper; showing it on fingers stays in the teacher note
        dict(wide=True, prompt="How many counters? Circle the number.", svg=stack(fiveframe(5, s=110), numcards([4, 5, 6], w=80, h=96, fs=60, gap=50, write=False), gap=24), work="",
             a="5 (the five frame is full). Then: shows 5 fingers"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 3), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 3 · Represent 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1oM9jFDR2J2nGZ9zijjVV609zGdPsAmi8/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children show 4 and 5 in different ways (objects, fingers, five frames, drawings) and say: “There are ___ in all. I can see ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> moving objects does not change how many. A full five frame is 5; one gap is 4.</div>
<h4>Key model</h4><p>The five frame and real shells moved into new arrangements, then counted to check.</p>
<h4>Avoid</h4><p>The + sign and number sentences. Writing or tracing numerals: numerals are only matched. Numbers past 5.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. Read every box aloud; children point first, then circle. Rotate: position, size.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 5 shells.</li><li>Find the numeral 4.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects one to one, pause. Count real shells into a five frame, one in each box.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>in all</b> = all of them</li><li><b>the same</b> = the same how many</li><li><b>full</b> = no gaps left</li></ul>
<h4>Teacher words</h4><ul><li>“How many in all?”</li><li>“What can you see?”</li><li>“Can you show it a different way?”</li></ul>
<h4>Routine</h4><p>Make it, move it, count to check, say it: “I can see ___ and ___.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 shells in a line: count, 4.</li><li>Move them to 2 and 2: still 4.</li><li>Say: different way, same number.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the new shape has more:</b> “Did I add any? Count to check.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>See 1 and 3 dates, show 5 on one or two hands, a five frame with a gap, Kipper's birthday cakes matched to the card, then dough cakes with candles.</p>
<h4>Watch for</h4><ul><li><b>Counts the gap on the five frame:</b> “Count only the counters.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: make 5, make 4. Leave the camels (★★) and the new arrangement (★★★) until children can make 4 and 5 with objects.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>On paper: circle 5 (the five frame is full). Then, one child at a time: “Show me 5 on your fingers. Can you show it a different way?” (one hand, or 3 and 2)</li><li>If time: move 4 shells into a new shape. “How many now?” (still 4)</li></ul>
<h4>Show call</h4><p>Show 5 on one hand and 5 on two hands (3 and 2). “Is it the same number? How do you know?” A child counts to prove it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ in all.” “I can see ___ and ___.” “It is still ___.”</p><h4>Support</h4><p>Counters to place on the pictures; a five frame to check 4 or 5.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 3 slides and adult-led ideas (Kipper's birthday dough cakes and cards, shells in patterns, fingers, tiles); sheet ideas from the MW4K Count and Color, Matching Objects and Numbers, and Coloring the Candies sheets, redrawn. Materials: shells or dates, five frames, counters, play dough, straws for candles, birthday cards 1 to 5, square tiles.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: put a real ball in a box and next to it; hold a big and a small apple side by side.")
TF5 = lambda n: {"k": "tenframe", "count": n, "frames": 1}
FG = lambda n: {"k": "fingers", "n": n}
OB = lambda kind, n, col=None: {"k": "objects", "kind": kind, "n": n, **({"color": col} if col else {})}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count shells.", steps=["Touch each shell once.", "Say one number for each shell.", "Say the last number: 5."],
        tools=[TF5(5), FG(5)],
        point="Touch each shell once and say one number. The last number tells how many: 5.", say="“How many shells?”", ell="Frame: “There are 5 shells.”",
        tier2="Move 5 real shells into a five frame as you count.",
        watch="Stopping at 4 or counting one twice. Response: “Touch each shell once. One number for each.”"),
    _gd(intro="In this problem we find the number 4.", steps=["Show 4 fingers.", "Say each number on the cards.", "Circle the 4."],
        tools=[{"k": "numcards", "from": 1, "to": 5}, FG(4)],
        point="The numeral 4 tells how many: as many as 4 fingers.", say="“Which one is 4?”", ell="Say “four” and show 4 fingers.",
        tier2="Trace a big 4 with a finger.",
        watch="Circling 5. Response: “Show me 4 fingers. Now find the number that says 4.”",
        stuck="Gate: if a child cannot count 5 objects one to one, count real shells into a five frame first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: in all, the same, full.",
                       point="4 and 5 can look different ways. Count to check: it is still the same number.",
                       ell="Pre-teach 3 words: in all (arms around the group), the same (two hands level), full (pat every box).",
                       student="“There are ___ in all. I can see ___ and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Make 4 with real shells, move them, count again.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count 4 shells in a line.", steps=["Touch each shell: 1, 2, 3, 4.", "Sweep over all.", "Say: “There are 4 shells in all.”"],
        tools=[TF5(4), FG(4)],
        point="Touch and count. The last number we say, 4, tells how many in all.", say="“Touch and count. How many in all?”", student="“There are 4 shells in all.”",
        ell="Show 4 fingers as you count.", tier2="Count real shells moved one by one.",
        watch="Counting again when asked how many. Response: “You said 4. So there are 4.”"),
    _gd(intro="In this problem we move the shells and count again.", steps=["Move the 4 shells to 2 and 2.", "Ask: did I add any? Take any away?", "Count to check: 4.", "Say: “I can see 2 and 2.”"],
        tools=[{"k": "dotcards", "n": 4, "layout": "dice", "parts": [2, 2]}, TF5(4)],
        point="Moving objects does not change how many. We did not add any or take any away.", say="“Did I add any? Did I take any away?”", student="“I can see 2 and 2. Still 4.”",
        ell="Two hands level: “the same”.", tier2="Let the child move the shells and count again.",
        watch="Saying “more” because it looks bigger. Response: “Count to check. 4 and 4. The same.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we see 4 dates as 2 groups.", steps=["Count all the dates: 4.", "Point to each loop: 1, then 3.", "Say: “I can see 1 and 3.”"],
        tools=[{"k": "dotcards", "n": 4, "layout": "line", "parts": [1, 3]}, TF5(4)],
        point="See 4 as 1 and 3: 2 small groups that make 4 in all.", say="“What groups can you see?”", student="“I can see 1 and 3. There are 4.”",
        ell="Frame: “I can see ___ and ___.”", tier2="Move real dates into the 2 groups.",
        watch="Saying “1 and 3 is 13”. Response: “How many in all? Count them: 4.”"),
    _gd(intro="In this problem we show 5 on our fingers 2 ways.", steps=["Show 5 on one hand.", "Show 3 on one hand and 2 on the other.", "Count both: 5."],
        tools=[FG(5), {"k": "dotcards", "n": 5, "parts": [3, 2]}],
        point="Show 5 on one hand or two hands: count, and both are 5.", say="“Can you show 5 another way?”", student="“3 and 2. It is still 5.”",
        ell="Show 5 with one hand, then 3 and 2, and say “five” each time.", tier2="Show 5 with fingers on a table, folding and unfolding.",
        watch="Showing 3 and 3. Response: “Count your fingers. Is it 5?”"),
    _gd(intro="In this problem we count counters and gaps.", steps=["Count the counters: 4.", "Count the gaps: 1.", "Say: “1 gap. Full is 5.”"],
        tools=[TF5(4)],
        point="A five frame has 5 boxes. 1 gap means 1 less than 5: 4. Full is 5.", say="“Is it full? How many gaps?”", student="“There are 4. 1 gap.”",
        ell="Pat each box and say “full” or “gap”.", tier2="Fill a real five frame with counters.",
        watch="Counting the empty box. Response: “Count only the counters.”"),
    _gd(intro="In this problem we find the cake with 4 candles.", steps=["Read the card: 4.", "Count the candles on each cake.", "Point to the cake with 4."],
        tools=[{"k": "numcards", "from": 1, "to": 5}, TF5(4)],
        point="Count the candles, not the size of the cake. The card says how many.", say="“Which cake has 4 candles?”", student="“This cake has 4 candles.”",
        ell="Say “candle” and point to each one.", tier2="Put a counter on each candle as you count.",
        watch="Choosing the cake with 5. Response: “Count the candles. Is it 4?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw 5 candles.", point="Draw one candle at a time and count. Stop when you say 5.", ell="Frame: “I drew 5 candles.”", tier2="Put 5 straws or counters on the cake first, then draw.",
        steps=["Draw one candle and say 1.", "Draw 2, 3, 4, 5.", "Stop at 5.", "Count to check."], tell="“Stop when you say 5.”", tools=[TF5(5), FG(5)],
        watch="Drawing more than 5. Response: “Count your candles. Cross out the extra.”"),
    _gd(intro="In this problem we color 4 boxes and leave 1 gap.", point="A five frame holds 5. 4 fills all but one box, so 1 gap is left.", ell="Say “color 4” and show 4 fingers.", tier2="Put 4 counters on the five frame first.",
        steps=["Color one box and say 1.", "Color 2, 3, 4.", "Stop.", "One box stays white."], tell="“The frame holds 5. 4 leaves one gap.”", tools=[TF5(4)],
        watch="Coloring all 5. Response: “How many did you color? We need 4.”"),
    _gd(intro="In this problem we count camels and find the number.", point="★★ Count 4 in a new arrangement and match it to the numeral 4.", ell="Frame: “There are 4 camels.”", tier2="Put a counter on each camel, then line the counters up to count.",
        steps=["Touch and count the camels.", "Say 4.", "Find the card that says 4.", "Circle it."], tell="“The last number tells how many.”",
        tools=[{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "numcards", "from": 3, "to": 5}],
        watch="Circling 5 (counted a camel twice). Response: “Touch each camel once. How many? Find that number.”"),
    _gd(intro="In this problem we draw 4 dots a new way.", point="★★★ Show 4 a different way. Count to check: a new shape, still 4.", ell="Frame: “I see 2 and 2. Still 4.”", tier2="Move 4 counters into a new shape first.",
        steps=["Look at the 4 dots in a line.", "Draw 4 dots in a new shape.", "Count to check: 4."], tell="“Different way, same number.”",
        tools=[{"k": "dotcards", "n": 4, "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "dice"}],
        watch="Copying the line. Response: “Can you make a square? A tower?”", reveals="Can show 4 in a new arrangement. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we say how many counters and show it on our fingers.", steps=["Look at the five frame: full.", "Say how many: 5.", "Circle 5.", "Show 5 fingers."],
        tools=[TF5(5), FG(5)],
        point="A full five frame is 5; show 5 on fingers.", reveals="Says 5 (by sight or by counting) and shows 5 fingers. Note who counts one by one.",
        ell="Frame: “There are 5.”", tier2="Allow the child to touch each counter.",
        watch="Saying 4 or 6. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.old(L, 1, "last month"), w.shape_pick("triangle", ["circle", "triangle", "square"], "triangle", when="last month"), w.old(L, 0, "last week")])

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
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


_add26(L, {
    "prereq": [
        _S(["Put 5 real shells in a line.", "Move each shell into a five frame box as you count.", "The frame is full: 5."], ["Point to each shell.", "Check off each one as you count."],
           "“One number for each shell. The last number is how many: 5.”", [TF5(5), FG(5)]),
        _S(["Show 4 fingers.", "Put 4 counters next to each card.", "Which card matches?"], ["Point to each card and say it.", "Find the card that says four."],
           "“This numeral says 4: as many as 4 fingers.”", [{"k": "numcards", "from": 1, "to": 5}, FG(4)]),
    ],
    "ido": [
        _S(["Put 4 shells in a line.", "Touch each one: 1, 2, 3, 4.", "Sweep over all: 4 in all."], ["Point to each shell in the picture.", "Draw a ring around all 4."],
           "“The last number tells how many: 4.”", [OB("cube", 4, "orange"), TF5(4)]),
        _S(["Put 4 shells in a line.", "Move them into 2 rows of 2.", "Count again: still 4."], ["Point to 2 and 2.", "Count all: 4."],
           "“I moved them. I did not add or take away. Still 4.”", [{"k": "dotcards", "n": 4, "layout": "dice", "parts": [2, 2]}, TF5(4)]),
    ],
    "wedo": [
        _S(["Put 1 date on one plate and 3 on another.", "Count all: 4.", "Move them to 2 and 2: still 4."], ["Point to the loop of 1, then the loop of 3.", "Count all: 4."],
           "“1 and 3 make 4 in all.”", [{"k": "dotcards", "n": 4, "layout": "line", "parts": [1, 3]}, TF5(4)]),
        _S(["Show 5 on one hand.", "Fold some down: show 3 on one hand, 2 on the other.", "Count all: 5."], ["Point to each finger in the picture.", "Count each way: 5."],
           "“One hand or two hands: still 5.”", [FG(5), {"k": "dotcards", "n": 5, "parts": [3, 2]}]),
        _S(["Put 4 counters on a five frame.", "Point to the empty box: 1 gap.", "Put 1 more in: full, 5."], ["Point to each counter: 4.", "Point to the gap: 1."],
           "“4 and 1 gap. Full is 5.”", [TF5(4)]),
        _S(["Make 2 dough cakes: 5 straws and 4 straws.", "Count the straws on each.", "Match the cake with 4 to the card 4."], ["Point to each candle and count.", "Ring the cake with 4."],
           "“Joud is 4, so 4 candles.”", [{"k": "numcards", "from": 1, "to": 5}, TF5(4)]),
    ],
    "youdo": [
        _S(["Push 5 straws into a dough cake.", "Count: 1 to 5. Stop."], ["Draw 1 candle at a time.", "Count as you draw. Stop at 5."],
           "“Stop when you say 5.”", [TF5(5), FG(5)]),
        _S(["Put 4 counters on a five frame.", "Count: 1, 2, 3, 4. Stop.", "1 box is empty."], ["Color 1 box at a time.", "Stop at 4. 1 box stays white."],
           "“The frame holds 5. 4 leaves 1 gap.”", [TF5(4)]),
        _S(["Put a counter on each camel.", "Line up the counters. Count: 4.", "Find the 4 card."], ["Point to each camel.", "Circle 4."],
           "“4 camels. The last number is 4.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "numcards", "from": 3, "to": 5}]),
        _S(["Put 4 counters in a line.", "Move them into a square or a tower.", "Count again: 4."], ["Draw 4 dots in a square.", "Count: 4."],
           "“Different way, same number: 4.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "counters", "n": 4, "color": "red"}]),
    ],
    "exit": [
        _S(["Put 5 counters on a five frame: full.", "Show 5 fingers. Match 1 finger to each counter."], ["Point to each counter.", "No gaps: 5."],
           "“Full is 5. 5 fingers show 5.”", [TF5(5), FG(5)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Say the last number: 3."],
          point="The last number we say tells how many: 3.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 3}],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1, 2, 3."], ["Point to each dot.", "Check off each dot as you count."],
                     "“The last number is how many: 3.”", [{"k": "dotcards", "n": 3}, FG(3)])),
    _gd26(intro="In this box we find the small apple.", steps=["Look at the 2 apples.", "Find the small one.", "Circle it."],
          point="Small means less big. We compare the 2 apples.", ell="Frame: “This apple is small.”", tier2="Hold a big and a small real apple side by side.",
          watch="Circling the big apple. Response: “Which one is small?”", tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "red", "size": "small"}]}],
          support=_S(["Hold a big and a small apple.", "Put them side by side."], ["Point to each apple.", "Show small with 2 fingers close."],
                     "“This apple is small. That apple is big.”", [{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "red", "size": "small"}]}])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Find 3 straight sides.", "Circle the triangle."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.”", tier2="Trace each shape with a finger. Count the sides.",
          watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
          support=_S(["Hold a circle, a triangle and a square block.", "Touch each corner and count."], ["Point to each side of the triangle.", "Count: 3."],
                     "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the ball in the box.", steps=["Look at the 2 pictures.", "Find the ball inside the box.", "Circle that picture."],
          point="In means inside. Next to means beside.", ell="Frame: “The ball is in the box.”", tier2="Put a real ball in a box, then next to it.",
          watch="Circling the ball next to the box. Response: “Is it inside?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball in a box. Say “in”.", "Put it next to the box. Say “next to”."], ["Point to the box in each picture.", "Is the ball inside it?"],
                     "“In means inside.”", [{"k": "position", "obj": "ball"}])),
]

L["student_intro"] = "In this lesson we will show 4 and 5 in different ways."


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Represent 4 and 5: the five frame (4 has 1 gap, 5 is full), dot cards in two colors
# ("I can see 2 and 2"), fingers, countmat (planned) and numeralwrite (planned).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F5, FG, NW, CM, DC = bt.TF5, bt.FG, bt.NW, bt.CM, bt.DC
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(3, "dice"), CM(3, "counter", "line")], [o("warm", 1), bt.OBS(("ball", 1), ("ball", 1, None, "small"))],
             [o("warm", 2), bt.PB(["triangle", "square"])], [o("warm", 3), bt.TV([[1, 1, "box"], [1, 1, "ball"]], cols=3, rows=2, view="side", words=True)]],
    "prereq": [[CM(5, "shell", "scatter"), F5(5), FG(5)], [bt.NC(1, 5), NW(4), FG(4)]],
    "ido": [[CM(4, "shell", "line"), F5(4), FG(4)], [DC(4, "dice", parts=[2, 2]), CM(4, "shell", "scatter"), F5(4)]],
    "wedo": [[DC(4, "line", parts=[1, 3]), bt.FD(4, "random", parts=[1, 3]), F5(4)], [FG(5), DC(5, "dice", parts=[3, 2]), F5(5)],
             [F5(4), bt.ML(4, 5, "counter", "box"), DC(4)], [bt.ML(4, 4, "candle", "year"), bt.NC(1, 5), F5(4)]],
    "youdo": [[F5(5), FG(5), NW(5)], [F5(4), bt.CT(4)], [CM(4, "camel", "line"), bt.NC(3, 5), DC(4)], [DC(4, "dice"), DC(4, "line"), DC(4, "scatter")]],
    "exit": [[F5(5), FG(5), NW(5)]],
})
_sst(L, {
    "warm": [(bt.CT(3), o("warm", 0)), (o("warm", 1), o("warm", 1)), (bt.PB(["triangle", "square"]), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(F5(5), FG(5)), (NW(4), bt.NC(1, 5))],
    "ido": [(CM(4, "shell", "line"), F5(4)), (CM(4, "shell", "scatter"), DC(4, "dice", parts=[2, 2]))],
    "wedo": [(bt.CT(4), DC(4, "line", parts=[1, 3])), (FG(5), DC(5, "dice", parts=[3, 2])), (F5(4), F5(5)), (bt.CT(4), bt.NC(1, 5))],
    "youdo": [(FG(5), F5(5)), (bt.CT(4), F5(4)), (CM(4, "camel", "line"), bt.NC(3, 5)), (bt.CT(4), DC(4, "dice"))],
    "exit": [(F5(5), FG(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dotcards', 'n': 3}),
        dict(mode='point', prompt='Point to the small apple.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the small apple (on the right)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'red', 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the ball in the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many shells on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'shell', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the number 4.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 (in the middle)', tool={'k': 'numcards', 'from': 1, 'to': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many shells on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 shells. “There are 4 shells in all.”', tool={'k': 'countmat', 'n': 4, 'kind': 'shell', 'layout': 'line'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to Still 4. “I can see 2 and 2.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'parts': [2, 2]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dates on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 dates. “I can see 1 and 3.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'line', 'parts': [1, 3]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to 5 on one hand, or 3 and 2 on two hands', tool={'k': 'fingers', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many gaps on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 counters, 1 gap. Full would be 5.', tool={'k': 'tenframe', 'count': 4, 'five': True}),
        dict(mode='point', prompt='Point to the cake that has the right candles.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cake on the right (4 candles)', tool={'k': 'matchline', 'a': 4, 'b': 4, 'kind_a': 'candle', 'kind_b': 'year'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 5 counters on the cake.', correct_when='Builds it: 5 candles drawn on the cake', tool={'k': 'tenframe', 'count': 5, 'five': True}),
        dict(mode='build', prompt='Put a counter on 4 boxes.', correct_when='Builds it: 4 boxes colored, 1 box left white', tool={'k': 'tenframe', 'count': 4, 'five': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many camels.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 (the 4 circled)', tool={'k': 'countmat', 'n': 4, 'kind': 'camel', 'layout': 'line'}),
        dict(mode='build', prompt='Put 4 counters a different way.', correct_when='Builds it: 4 dots in a new arrangement (not a line)', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the number card for how many counters.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (the five frame is full); shows 5 fingers', tool={'k': 'tenframe', 'count': 5, 'five': True}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs import _pk_a as _A  # noqa: E402


def _counted(kind, n, k, s=110, gap=40):
    """n pictures in a line; the first k are already counted (1, 2 ... under them); the children count the rest."""
    pts = [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)]
    body = _A._pics(kind, pts, s)
    body += "".join(f'<text x="{x}" y="{s + 50}" {_A._F} font-size="36" font-weight="700" fill="{_A.BLU}" text-anchor="middle">{i + 1}</text>'
                    for i, (x, _) in enumerate(pts[:k]))
    return svg._svg(12 + n * (s + gap) - gap, s + 62, body)


# decision 7: a partly worked We Do 1 (the I Do 1 type): 3 shells are counted; children count on to 5 and say how many
add_problem(L, "wedo", dict(prompt="How many shells?", svg=_counted("shell", 5, 3), a="5 shells. “There are 5 shells in all.”",
                            notes="Partly worked: shells 1, 2 and 3 are counted (the numbers are under them). Children touch the last 2 shells: 4, 5, and say the stem."),
            dict(intro="In this problem we finish the last step.", point="1, 2, 3 are done. Count on: 4, 5. The last number we say is how many: 5 shells.",
                 steps=["Point to 1, 2, 3 under the shells.", "A child touches the next shells: 4, 5.", "All say: “There are 5 shells in all.”"],
                 say="“1, 2, 3 are counted. Touch the next shells. What numbers?”", student="“4, 5. There are 5 shells in all.”",
                 ell="Show 5 fingers as you say 4, 5.", tier2="5 real shells; the child moves the last 2 as they count.",
                 watch="Starting again at 1. Response: “1, 2, 3 are done. What comes after 3?”",
                 stuck="Reteach the prerequisite: say the numbers to 5 in order. Count 5 fingers, then 5 cubes, one at a time.", tools=[TF5(5), FG(5)]),
            dict(concrete=["Put 5 shells in a line.", "Touch 1, 2, 3 with the child.", "The child touches the last 2: 4, 5."], visual=["Point to 1, 2, 3 under the shells.", "Point to the next shells: 4, 5."],
                 say="“1, 2, 3 ... 4, 5. The last number is how many.”", tools=[TF5(5), FG(5)]),
            best=[CM(5, "shell", "line"), F5(5), FG(5)], tools=(CM(5, "shell", "line"), F5(5)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many shells on your fingers.', choices=[4, 5, 6], answer=5,
                          correct_when='Shows 5 (fingers or the 5 card): 5 shells', tool={'k': 'countmat', 'n': 5, 'kind': 'shell', 'layout': 'line'}),
            at=0)

# decision 7: 3 ★ problems of one type in a row (how many? circle the number): the 4 camels, then a new 4 dates and a new 5 shells
move(L, "youdo", 2, 0)
set_stars(L["youdo"][0], 1)


def _count_circle(kind, n, pic, at, wide=False):
    cards_ = numcards([3, 4, 5], w=56, h=64, fs=46, gap=22, write=False)
    add_problem(L, "youdo", dict(stars=1, wide=wide, prompt=f"How many {kind}s? Circle the number.",
                                 svg=side(pic, cards_, gap=70) if wide else stack(pic, cards_, gap=18), a=f"{n} (the {n} circled)"),
                dict(intro=f"In this problem we count {kind}s and find the number.", point=f"★ Touch each {kind} once. The last number tells how many: {n}. Find that numeral.",
                     steps=[f"Touch and count the {kind}s.", f"Say {n}.", f"Find the card that says {n}.", "Circle it."], tell="“The last number tells how many.”",
                     ell=f"Frame: “There are {n} {kind}s.”", tier2=f"Put a counter on each {kind}, then count the counters.",
                     watch=f"Circling the wrong card (a {kind} counted twice). Response: “Touch each {kind} once. How many?”",
                     stuck="Reteach the prerequisite: touch and count to 5. Move each object into a five frame box as you count.",
                     tools=[{"k": "dotcards", "n": n, "layout": "dice"}, {"k": "numcards", "from": 3, "to": 5}]),
                dict(concrete=[f"Put a counter on each {kind}.", f"Count the counters: {n}.", f"Find the {n} card."], visual=[f"Point to each {kind}.", f"Circle {n}."],
                     say=f"“{n} {kind}s. The last number is {n}.”", tools=[TF5(n), {"k": "numcards", "from": 3, "to": 5}]),
                best=[CM(n, kind, "line"), bt.NC(3, 5), F5(n)], tools=(CM(n, kind, "line"), bt.NC(3, 5)),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that shows how many {kind}s.', choices=[3, 4, 5], answer=n,
                              correct_when=f'Points to or taps {n}', tool={'k': 'countmat', 'n': n, 'kind': kind, 'layout': 'line'}),
                at=at)


_count_circle("date", 4, line_of("date", 4, s=52, gap=16), 1)
_count_circle("shell", 5, dice_of("shell", 5, s=120, ps=38), 2, wide=True)
_ST = "Reteach the prerequisite: touch and count to 5. Move each object into a five frame box as you count it."
_FF = "Reteach the prerequisite: the five frame. Fill a real five frame with counters, one in each box: full is 5."
fill_teacher(L, {
    "prereq": [(None, _ST), (None, None)],
    "ido": [(None, _ST), (None, "Reteach the prerequisite: count to check. Count 3 cubes, move them, count again: still 3.")],
    "wedo": [(None, None), (None, "Reteach the prerequisite: count 4 in a line, one touch for each. Then see 1 and 3 with 2 plates."),
             (None, "Reteach the prerequisite: show 1 to 5 on one hand, one finger at a time."), (None, _FF), (None, _ST)],
    "youdo": [(None, _ST), (None, None), (None, None), (None, "Reteach the prerequisite: count out 5. Push 5 straws into dough, one for each number."),
              (None, _FF), (None, "Reteach the prerequisite: 4 in a line, then move the same 4 counters into a square. Count both.")],
    "exit": [("“How many counters? Circle the number. Then show me on your fingers.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many? Circle the number" problems
