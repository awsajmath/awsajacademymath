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
        vocab=[("altogether", "all of them"), ("the same", "the same how many"), ("full", "no gaps left")],
        svg=side(caption(loop_around(grid_of("shell", 5, per=3, s=54, gap=12)), "altogether"),
                 caption(side(line_of("shell", 4, s=44, gap=8), grid_of("shell", 4, per=2, s=44, gap=8), gap=24), "the same"),
                 caption(fiveframe(5, s=52), "full"), gap=46),
        rule="4 and 5 can look different ways. Count to check: it is still the same number.",
        stem="There are ___ altogether. I can see ___ and ___.",
    ),
    ido=[
        dict(prompt="How many shells?", svg=line_of("shell", 4, s=120, gap=40),
             a="4 shells. “There are 4 shells altogether.”",
             notes="SAY: 'I found shells on the beach.' DO: Touch and count: 1, 2, 3, 4. SAY: 'There are 4 shells altogether.' Children show 4 fingers. "
                   "Put 4 real shells in a line on the visualizer."),
        dict(prompt="I moved the shells. How many now?", svg=grid_of("shell", 4, per=2, s=120, gap=50),
             a="Still 4. “I can see 2 and 2.”",
             notes="DO: Move the 4 real shells into 2 rows of 2. ASK: 'How many now? Did I add any? Did I take any away?' "
                   "SAY: 'I can see 2 and 2. There are still 4 shells.' Count to check: 1, 2, 3, 4. SAY: 'Different way, same number.'"),
    ],
    wedo=[
        dict(prompt="How many dates? What can you see?", svg=side(loop_around(line_of("date", 1, s=100)), loop_around(line_of("date", 3, s=100, gap=30)), gap=50),
             a="4 dates. “I can see 1 and 3.”",
             notes="ASK: 'How many dates altogether?' Count together: 4. ASK: 'What groups can you see?' Point to each loop. "
                   "All say: 'I know there are 4 because I can see 1 and 3.' Then a child moves real dates (or counters) to show 2 and 2: still 4."),
        dict(prompt="Show 5 on your fingers. Can you show it another way?", svg=side(hand(5, 170), stack(side(hand(3, 150), hand(2, 150), gap=24), gap=0), gap=90),
             a="5 on one hand, or 3 and 2 on two hands",
             notes="SAY: 'Show me 5 on your fingers.' Most show one whole hand. ASK: 'Can you show 5 with two hands?' Look for 3 and 2, or 4 and 1. "
                   "Count each child's fingers to check. SAY: 'One hand or two hands: it is still 5.'"),
        dict(prompt="How many counters? How many gaps?", svg=fiveframe(4, s=110),
             a="4 counters, 1 gap. Full would be 5.",
             notes="ASK: 'How many counters?' Count: 4. ASK: 'Is the five frame full?' No: 1 gap. SAY: 'Full is 5. 1 gap is 4.' "
                   "A child puts 1 more counter in: now it is full: 5. Take it out again: 4."),
        dict(prompt="Kipper is 4. Which cake has the right candles?", svg=side(numcard(4, w=100, h=120, fs=80, fill="#fff3c4"), cake(5, s=210), cake(4, s=210), gap=44),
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
        dict(wide=True, prompt="How many counters? Show me the same number on your fingers.", svg=fiveframe(5, s=110), work="",
             a="5 (the five frame is full); shows 5 fingers"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 3), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 3 · Represent 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1oM9jFDR2J2nGZ9zijjVV609zGdPsAmi8/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children show 4 and 5 in different ways (objects, fingers, five frames, drawings) and say: “There are ___ altogether. I can see ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> moving objects does not change how many. A full five frame is 5; one gap is 4.</div>
<h4>Key model</h4><p>The five frame and real shells moved into new arrangements, then counted to check.</p>
<h4>Avoid</h4><p>The + sign and number sentences. Writing or tracing numerals: numerals are only matched. Numbers past 5.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. Read every box aloud; children point first, then circle. Rotate: position, size.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 5 shells.</li><li>Find the numeral 4.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects one to one, pause. Count real shells into a five frame, one in each box.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>altogether</b> = all of them</li><li><b>the same</b> = the same how many</li><li><b>full</b> = no gaps left</li></ul>
<h4>Teacher words</h4><ul><li>“How many altogether?”</li><li>“What can you see?”</li><li>“Can you show it a different way?”</li></ul>
<h4>Routine</h4><p>Make it, move it, count to check, say it: “I can see ___ and ___.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 shells in a line: count, 4.</li><li>Move them to 2 and 2: still 4.</li><li>Say: different way, same number.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the new shape has more:</b> “Did I add any? Count to check.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>See 1 and 3 dates, show 5 on one or two hands, a five frame with a gap, Kipper's birthday cakes matched to the card, then dough cakes with candles.</p>
<h4>Watch for</h4><ul><li><b>Counts the gap on the five frame:</b> “Count only the counters.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: make 5, make 4. Leave the camels (★★) and the new arrangement (★★★) until children can make 4 and 5 with objects.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Point to the full five frame: “How many?” (5) “Show me 5 on your fingers. Can you show it a different way?” (one hand, or 3 and 2)</li><li>If time: move 4 shells into a new shape. “How many now?” (still 4)</li></ul>
<h4>Show call</h4><p>Show 5 on one hand and 5 on two hands (3 and 2). “Is it the same number? How do you know?” A child counts to prove it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ altogether.” “I can see ___ and ___.” “It is still ___.”</p><h4>Support</h4><p>Counters to place on the pictures; a five frame to check 4 or 5.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 3 slides and adult-led ideas (Kipper's birthday dough cakes and cards, shells in patterns, fingers, tiles); sheet ideas from the MW4K Count and Color, Matching Objects and Numbers, and Coloring the Candies sheets, redrawn. Materials: shells or dates, five frames, counters, play dough, straws for candles, birthday cards 1 to 5, square tiles.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: put a real ball in a box and next to it; hold a big and a small apple side by side.")
for p, g in zip(L["prereq"], [
    _gd(point="Touch each shell once and say one number. The last number tells how many: 5.", say="“How many shells?”", ell="Frame: “There are 5 shells.”",
        tier2="Move 5 real shells into a five frame as you count.",
        watch="Stopping at 4 or counting one twice. Response: “Touch each shell once. One number for each.”"),
    _gd(point="The numeral 4 tells how many: as many as 4 fingers.", say="“Which one is 4?”", ell="Say “four” and show 4 fingers.",
        tier2="Trace a big 4 with a finger.",
        watch="Circling 5. Response: “Show me 4 fingers. Now find the number that says 4.”",
        stuck="Gate: if a child cannot count 5 objects one to one, count real shells into a five frame first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="4 and 5 can look different ways. Count to check: it is still the same number.",
                       ell="Pre-teach 3 words: altogether (arms round the group), the same (two hands level), full (pat every box).",
                       student="“There are ___ altogether. I can see ___ and ___.” Rehearse: choral, partner, on your own.",
                       tier2="Make 4 with real shells, move them, count again.")
for p, g in zip(L["ido"], [
    _gd(point="Touch and count. The last number we say, 4, tells how many altogether.", say="“Touch and count. How many altogether?”", student="“There are 4 shells altogether.”",
        ell="Show 4 fingers as you count.", tier2="Count real shells moved one by one.",
        watch="Counting again when asked how many. Response: “You said 4. So there are 4.”"),
    _gd(point="Moving objects does not change how many. We did not add any or take any away.", say="“Did I add any? Did I take any away?”", student="“I can see 2 and 2. Still 4.”",
        ell="Two hands level: “the same”.", tier2="Let the child move the shells and count again.",
        watch="Saying “more” because it looks bigger. Response: “Count to check. 4 and 4. The same.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="See 4 as 1 and 3: 2 small groups that make 4 altogether.", say="“What groups can you see?”", student="“I can see 1 and 3. There are 4.”",
        ell="Frame: “I can see ___ and ___.”", tier2="Move real dates into the 2 groups.",
        watch="Saying “1 and 3 is 13”. Response: “How many altogether? Count them: 4.”"),
    _gd(point="Show 5 on one hand or two hands: count, and both are 5.", say="“Can you show 5 another way?”", student="“3 and 2. It is still 5.”",
        ell="Show 5 with one hand, then 3 and 2, and say “five” each time.", tier2="Show 5 with fingers on a table, folding and unfolding.",
        watch="Showing 3 and 3. Response: “Count your fingers. Is it 5?”"),
    _gd(point="A five frame has 5 boxes. 1 gap means 1 less than 5: 4. Full is 5.", say="“Is it full? How many gaps?”", student="“There are 4. 1 gap.”",
        ell="Pat each box and say “full” or “gap”.", tier2="Fill a real five frame with counters.",
        watch="Counting the empty box. Response: “Count only the counters.”"),
    _gd(point="Count the candles, not the size of the cake. The card says how many.", say="“Which cake has 4 candles?”", student="“This cake has 4 candles.”",
        ell="Say “candle” and point to each one.", tier2="Put a counter on each candle as you count.",
        watch="Choosing the bigger cake. Response: “Count the candles. Is it 4?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Draw one candle at a time and count. Stop when you say 5.", ell="Frame: “I drew 5 candles.”", tier2="Put 5 straws or counters on the cake first, then draw.",
        steps="1. Draw one candle and say 1. 2. Draw 2, 3, 4, 5. 3. Stop at 5. 4. Count to check.", tell="“Stop when you say 5.”",
        watch="Drawing more than 5. Response: “Count your candles. Cross out the extra.”"),
    _gd(point="A five frame holds 5. 4 fills all but one box, so 1 gap is left.", ell="Say “color 4” and show 4 fingers.", tier2="Put 4 counters on the five frame first.",
        steps="1. Color one box, say 1. 2. Then 2, 3, 4. 3. Stop. 4. One box stays white.", tell="“The frame holds 5. 4 leaves one gap.”",
        watch="Coloring all 5. Response: “How many did you color? We need 4.”"),
    _gd(point="★★ Count 4 in a new arrangement and match it to the numeral 4.", ell="Frame: “There are 4 camels.”", tier2="Put a counter on each camel, then line the counters up to count.",
        steps="1. Touch and count the camels. 2. Say 4. 3. Find the card that says 4. 4. Circle it.", tell="“The last number tells how many.”",
        watch="Circling 5 (counted a camel twice). Response: “Touch each camel once. How many? Find that number.”"),
    _gd(point="★★★ Show 4 a different way. Count to check: a new shape, still 4.", ell="Frame: “I see 2 and 2. Still 4.”", tier2="Move 4 counters into a new shape first.",
        steps="1. Look at the 4 in a line. 2. Draw 4 dots in a new shape. 3. Count to check: 4.", tell="“Different way, same number.”",
        watch="Copying the line. Response: “Can you make a square? A tower?”", reveals="Can show 4 in a new arrangement. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="A full five frame is 5; show 5 on fingers.", reveals="Says 5 (by sight or by counting) and shows 5 fingers. Note who counts one by one.",
        ell="Frame: “There are 5.”", tier2="Allow the child to touch each counter.",
        watch="Saying 4 or 6. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.old(L, 1, "last month"), w.shape_pick("triangle", ["circle", "triangle", "square"], "triangle", when="last month"), w.old(L, 0, "last week")])
