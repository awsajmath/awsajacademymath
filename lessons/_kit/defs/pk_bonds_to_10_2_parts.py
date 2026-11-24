"""PK4 · Bonds to 10 (2 parts) (Spring Block 5, Step 8).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 8: the teaching slides (how many cherries: 10; how many could
each child have: 6 and 4, 8 and 2, 5 and 5, 3 and 7 are a bond to 10), the step page (key questions, sentence stems,
adult-led ideas: 10 fairies on two toadstools or 10 cars in two car parks, hunt for 10 beanbags and fill a chalk ten frame,
number shapes that make 10, pots of beads that total 10, egg boxes with 10 holes) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, tenframe, plates2, eggbox, dotgroups, cards, line_of, numcard, numcards, qbox, heights, side, stack,
                         frame, caption, RED, BLU, GRN, YEL, PNK, PUR, ORG, INK, _w)
from defs._pk_a import match, pkpic
import svg

TF = lambda a, b=0: {"k": "tenframe", "count": a + b}
PW = lambda a, b: {"k": "partwhole", "whole": 10, "parts": [a, b]}
NUMS = lambda ns, k=1: numcards(ns, w=int(60 * k), h=int(70 * k), fs=int(46 * k), gap=22, write=False)
NC = lambda n, k=1: numcard(n, w=int(90 * k), h=int(110 * k), fs=int(72 * k), fill="#fff3c4")


def P(n, r=14, step=32):
    return dotgroups([n], r=r, step=step, plate=True)


def carparks(a, b, s=46):
    """two car parks side by side with a and b cars (10 cars in two parts)."""
    def park(n):
        cols = 3
        W, H = cols * (s + 14) + 20, 4 * (s * 0.7 + 12) + 20
        body = f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="10" fill="#d9dde3" stroke="{INK}" stroke-width="2.6"/>'
        for i in range(n):
            cx, cy = 13 + s / 2 + (i % cols) * (s + 14), 13 + s * 0.35 + (i // cols) * (s * 0.7 + 12)
            body += pkpic("car", cx, cy, s, [RED, BLU, GRN, YEL, PUR][i % 5])
        return svg._svg(W, H, body)
    return side(park(a), park(b), gap=30)


L = dict(
    id="PK_Bonds_to_10_2_parts", warm_h=30, check_h=46,
    tools=["tenframe", "partwhole", "counters", "rekenrek"],
    grade="PK4",
    title="Bonds to 10 (2 parts)",
    ican="I can find 2 parts that make 10.",
    ccss="K.OA.A.3, K.OA.A.4",
    wrm="WRM Reception · Spring Block 5 · Step 8",
    student_intro="In this lesson we will find 2 parts of 10.",
    warm_domains=["Order and sequence", "1 more"],
    warm4=[
        dict(q=f'<p>Circle what happens first.</p>{V(cards(["plant", "sprout"], s=110, gap=30))}',
             a="the sprout (right)", slide="Circle what happens first.", strand="Order and sequence", when="last month"),
        dict(q=f'<p>Count 8 counters and 1 more. Circle the number.</p>{V(stack(tenframe(8, s=44, n2=1, col2=GRN), NUMS([8, 9, 10], .9), gap=14))}',
             a="9", slide="Count 8 counters and 1 more. Circle the number.", strand="1 more", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Find 2 plates that make 6. Circle them.</p>{V(stack(side(P(4, r=11, step=26), P(1, r=11, step=26), P(2, r=11, step=26), gap=12), gap=0))}',
             a="4 and 2", slide="Find 2 plates that make 6. Circle them."),
        dict(q=f'<p>Count the counters. Circle the number.</p>{V(stack(tenframe(10, s=44), NUMS([8, 9, 10], .9), gap=14))}',
             a="10", slide="Count the counters. Circle the number."),
    ],
    intro=dict(
        vocab=[("bond to 10", "two parts that make 10"), ("part", "one piece of the whole"), ("whole", "all of it: 10")],
        svg=tenframe(6, s=60, n2=4, col2=YEL),
        rule="Two parts make 10. A full ten frame shows the bond.",
        stem="___ and ___ are a bond to 10.",
    ),
    ido=[
        dict(prompt="Count the strawberries. Show 2 parts for 2 children.",
             svg=stack(line_of("strawberry", 10, s=56, gap=12), plates2(6, 4, "strawberry", s=200, ps=44), gap=26),
             a="10 strawberries. 6 and 4: “6 and 4 are a bond to 10.”",
             notes="Count the strawberries together: 10. SAY: 'Omar and Huda share them.' Move 6 onto one plate and 4 onto the other. "
                   "'The whole is 10. 6 is a part and 4 is a part. 6 and 4 are a bond to 10.' Count all to check."),
        dict(prompt="Find a different way.", svg=plates2(8, 2, "strawberry", s=200, ps=44),
             a="8 and 2: “8 and 2 are a bond to 10.”",
             notes="ASK: 'Can we share them a different way?' Move strawberries: 8 on one plate, 2 on the other. "
                   "Count all: still 10. SAY: '8 and 2 are a bond to 10.' Show it on a ten frame: 8 red, 2 yellow."),
    ],
    wedo=[
        dict(prompt="Find another way: 5 and ___.", svg=plates2(5, 5, "strawberry", s=200, ps=44),
             a="5 and 5 are a bond to 10",
             notes="A child shares the strawberries so both children have the same. ASK: 'How many each?' (5) "
                   "All say: '5 and 5 are a bond to 10.' Hold up two hands of 5."),
        dict(prompt="Find another way: 3 and ___.", svg=plates2(3, 0, "strawberry", s=200, ps=44),
             a="3 and 7 are a bond to 10",
             notes="10 strawberries to share. Put 3 on one plate. ASK: 'If 3 is a part, then the other part must be ...?' Count on from 3 to 10: 7. "
                   "All say: '3 and 7 are a bond to 10.'"),
        dict(prompt="Count the gaps. Find how many more make 10.", svg=eggbox(6, total=10, per=5, s=66),
             a="4 more: 6 and 4 are a bond to 10",
             notes="SAY: 'This egg box has 10 holes. 6 are full.' ASK: 'How many more to make 10?' Count the empty holes: 4. "
                   "Put them in: 'Now it is full. 6 and 4 are a bond to 10.'"),
        dict(prompt="Show 10 cars in 2 car parks.", svg=carparks(9, 1),
             a="9 and 1 are a bond to 10",
             notes="Children park 10 toy cars in two car parks. ASK: 'How many here? How many there?' (9 and 1) "
                   "Move a car: 'Now?' (8 and 2) Record each way: 'How many different bonds to 10 can you find?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw counters to make 10.", svg=_w(tenframe(6, s=66)),
             a="4 counters drawn; the ten frame is full"),
        dict(stars=1, prompt="Count the gaps. Circle the number.", svg=_w(stack(eggbox(8, total=10, per=5, s=54), NUMS([1, 2, 3]), gap=20)),
             a="2"),
        dict(stars=2, prompt="Match the parts that make 10.", svg=match([P(7), P(4)], [6, 3]),
             a="7 to 3; 4 to 6"),
        dict(stars=3, prompt="Color the ten frame in 2 colors. Explain your 2 parts.", svg=_w(tenframe(0, s=70)),
             a="any two-color split of 10, for example 7 and 3; the child says “7 and 3 are a bond to 10.”"),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="1. Show 2 parts of 10. Say: “___ and ___ make 10.” 2. 8 and ___ make 10. Write the part.",
             svg=side(tenframe(0, s=60), tenframe(8, s=60), qbox(80), gap=40), work="",
             a="any two parts that make 10 (for example 6 and 4); the other part of 8 is 2"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 8 · Bonds to 10 (2 parts)"
L["guide_url"] = "https://drive.google.com/file/d/1GmDGKBTVIaxqAvnVvpi0dE6RvSc2IZxa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children split 10 into two parts in different ways: “___ and ___ are a bond to 10.”</p>
<div class="dnm"><b>Do not miss:</b> the whole stays 10; only the parts change.</div>
<h4>Key model</h4><p>10 real objects shared onto two plates; a ten frame in two colors.</p>
<h4>Avoid</h4><p>The + and = signs. Learning bonds by heart before children have built them.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: order and sequence, 1 more.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The whole is 6: which two plates make 6?</li><li>Count a full ten frame: 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say the whole and the parts, redo Composition to 10 with two dot plates.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bond to 10</b> = two parts that make 10</li><li><b>part</b> = one piece of the whole</li><li><b>whole</b> = all of it: 10</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What are the parts?”</li><li>“How many different bonds to 10 can you find?”</li><li>“How many more to make 10?”</li></ul>
<h4>Routine</h4><p>Start with 10, split into two parts, count all to check, say the bond.</p>
<h4>Resources</h4><p>10 real objects (strawberries or cubes) and two plates, ten frames and two-color counters, egg boxes with 10 holes and pom poms, toy cars and two car parks, a chalk ten frame outside.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>10 strawberries shared: 6 and 4.</li><li>A different way: 8 and 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks the whole changes:</b> “Count all. Is it still 10?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>5 and 5, 3 and 7, how many more to fill the egg box, then 10 cars in two car parks.</p>
<h4>Watch for</h4><ul><li><b>Counts the full holes for “how many more”:</b> “Count the empty holes.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Ten frames, two-color counters and egg boxes on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: fill a ten frame to make 10 and say the bond. Leave joining parts (★★) and making your own bond (★★★) until filling to 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child makes a bond to 10 on a ten frame: “6 is a part and 4 is a part.”</li><li>“One part is 8. What is the other part of 10?” (2)</li></ul>
<h4>Show call</h4><p>Show 7 and 2 on two plates. “Is it a bond to 10? How do you know?” (count all: 9)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The whole is ___. ___ is a part and ___ is a part.” “___ and ___ are a bond to 10.” “If ___ is a part, then the other part must be ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 8 slides and adult-led ideas (share 10, cars in car parks, beanbag hunt, egg boxes, pots of beads), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at first and next, and at 1 more.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Act out a seed growing. Add a real counter to the ten frame.")
for p, g in zip(L["prereq"], [
    _gd(intro="The whole is 6. Find two plates.",
        steps=["Say the whole: 6.", "Try two plates.", "Count all to check.", "Circle 4 and 2."],
        tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}, TF(4, 2)],
        point="Two parts make a whole. 4 and 2 make 6 because all the counters together are 6.", say="“What is the whole? What are the parts?”", ell="Frame: “4 and 2 make 6.”",
        tier2="Put counters on the plates.", watch="Choosing 4 and 1. Response: “Put them together and count all. Is it 6? 5. We need 1 more.”"),
    _gd(intro="Is the ten frame full?",
        steps=["Look for empty boxes: none.", "Count: 10.", "Circle 10."],
        tools=[TF(10)],
        point="A full ten frame is 10, because it has 10 boxes and every box is full.", say="“Show me 10 on the ten frame. How do you know it is 10?”", ell="Frame: “It is full. It is 10.”",
        tier2="Fill a real frame one counter at a time.", watch="Circling 9. Response: “Look: is any box empty? No. Every box is full, so it is 10.”",
        stuck="Gate: if a child cannot say the whole and parts, redo Composition to 10 with two plates."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find 2 parts of 10.",
                       point="Two parts make 10; the whole stays 10.",
                       ell="Pre-teach 3 words: bond to 10 (two hands together make 10 fingers), part (one hand), whole (both hands).",
                       student="“___ and ___ are a bond to 10.” Rehearse: choral, partner, on your own.",
                       tier2="10 real objects and two plates for every pair.")
for p, g in zip(L["ido"], [
    _gd(intro="10 strawberries. Two children share them.",
        steps=["Count all: 10.", "Put 6 on one plate.", "Put 4 on the other.", "Say: “6 and 4 are a bond to 10.”"],
        tools=[PW(6, 4), TF(6, 4)],
        point="6 and 4 make 10. We split the 10 into 2 parts; all together they are still 10.", say="“6 is a part and 4 is a part. Together they are the whole: 10.”", student="“6 and 4 are a bond to 10.”",
        ell="Frame: “___ and ___ are a bond to 10.”", tier2="Share 10 real objects onto two plates.", watch="Counting one plate only. Response: “That is one part. Count both plates: the whole is 10.”"),
    _gd(intro="Can we share them a different way?",
        steps=["Move strawberries: 8 and 2.", "Count all: still 10.", "Say: “8 and 2 are a bond to 10.”", "Show it on a ten frame."],
        tools=[PW(8, 2), TF(8, 2)],
        point="10 has many bonds. Move the strawberries: 8 and 2. The whole is still 10 because none were added or taken.", say="“Is it still 10? How do you know?”", student="“8 and 2 are a bond to 10.”",
        ell="Fingers: 8 and 2.", tier2="Two colors on a ten frame.", watch="Thinking the whole changed. Response: “Did we add any? Did we take any? No. Count all: still 10.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Share 10 so both have the same.",
        steps=["Give one each until all are shared.", "Count each plate: 5 and 5.", "Say: “5 and 5 are a bond to 10.”"],
        tools=[PW(5, 5), TF(5, 5)],
        point="5 and 5 make 10. 2 hands of 5 fingers are 10 fingers.", say="“How many each? Show me with your hands.”", student="“5 and 5 are a bond to 10.”",
        ell="Two hands of 5.", tier2="Share real objects one at a time.", watch="Giving 6 and 4. Response: “6 and 4 is a bond to 10, but is it the same on each plate? Make them the same: 5 and 5.”"),
    _gd(intro="3 on one plate. How many on the other?",
        steps=["Start at 3.", "Count on to 10: 4, 5, 6, 7, 8, 9, 10.", "That is 7.", "Say: “3 and 7 are a bond to 10.”"],
        tools=[PW(3, 7), TF(3, 7)],
        point="If 3 is a part, the other part is 7. On the ten frame, 3 boxes are full and 7 are empty.", say="“If 3 is a part, then the other part must be ...?”", student="“3 and 7 are a bond to 10.”",
        ell="Frame: “If ___ is a part, the other part is ___ because ___.”", tier2="Put 3 counters on a ten frame. Count the empty boxes: 7. The empty boxes are the other part.", watch="Saying 6. Response: “Look at the ten frame. Count the empty boxes, one finger each: 7.”"),
    _gd(intro="How many more pom poms to fill the egg box?",
        steps=["Count the pom poms: 6.", "Count the empty holes: 4.", "Say: “6 and 4 are a bond to 10.”"],
        tools=[TF(6), PW(6, "?")],
        point="The gaps show how many more make 10. 6 eggs and 4 gaps: 4 more fill the box.", say="“How many more to make 10? How do you know?”", student="“4 more. 6 and 4 make 10.”",
        ell="Frame: “___ more to make 10.”", tier2="Fill a real egg box.", watch="Saying 6. Response: “6 is how many are there. The empty holes are how many more. Count them.”"),
    _gd(intro="10 cars in two car parks.",
        steps=["Count each car park: 9 and 1.", "Count all: 10.", "Move a car: 8 and 2.", "Say each bond."],
        tools=[PW(9, 1), TF(9, 1)],
        point="The 10 cars can be split many ways. Each way is a bond to 10 because there are always 10 cars.", say="“How many different bonds to 10 can you find?”", student="“9 and 1 are a bond to 10.”",
        ell="Partner talk with the stem.", tier2="Move real toy cars.", watch="Losing a car when moving. Response: “Count all. Still 10? We only move cars, so it must be 10.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="There are 6. Draw counters to make 10.",
        steps=["Count the counters: 6.", "Draw one in each empty box.", "Count all: 10.", "Say: “6 and 4 make 10.”"],
        tools=[TF(6), PW(6, 4)],
        point="Fill the frame to make 10: every empty box needs a counter. 6 and 4 make 10.", ell="Frame: “6 and 4 are a bond to 10.”", tier2="Use real counters first.",
        tell="“Fill every empty box.”", watch="Leaving a box empty. Response: “Is it full? A full frame is 10.”"),
    _gd(intro="How many more pom poms to make 10?",
        steps=["Look for the empty holes.", "Count them: 2.", "Circle 2."],
        tools=[TF(8), PW(8, 2)],
        point="The empty holes show how many more make 10. 8 eggs and 2 gaps: 2 more.", ell="Frame: “2 more to make 10.”", tier2="Put a finger in each empty hole.",
        tell="“Count the empty holes.”", watch="Circling 8. Response: “8 is how many are there. We want how many more. Count the empty holes.”"),
    _gd(intro="Join each plate to the part that makes 10.",
        steps=["Count the first plate: 7.", "7 and what make 10? 3.", "Join 7 to 3.", "Join 4 to 6."],
        tools=[PW(7, 3), PW(4, 6)],
        point="★★ Two parts make 10 when they fill a ten frame together.", ell="Frame: “7 and 3 are a bond to 10.”", tier2="Use a ten frame to check each pair.",
        tell="“Count on to 10.”", watch="Joining 7 to 6. Response: “Put 7 on a ten frame, then 6. It does not fit: that is more than 10. Try 3.”"),
    _gd(intro="Color the ten frame in 2 colors.",
        steps=["Color some boxes red.", "Color the rest blue.", "Count each color.", "Say your bond to 10."],
        tools=[TF(10), PW(7, 3)],
        point="★★★ Make your own bond to 10. Each color is a part; the full frame is the whole.", ell="Frame: “___ and ___ are a bond to 10.”", tier2="Use two colors of real counters first.",
        tell="“Every box gets a color.”", watch="Leaving boxes white. Response: “Is the whole 10? Every box needs a color.”",
        reveals="Can make and name a bond to 10. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Make a bond to 10. Then find the other part of 8.",
        steps=["Fill the ten frame in 2 colors.", "Say: “___ is a part and ___ is a part.”", "Look at 8: count the empty boxes.", "Say: “The other part is 2.”"],
        tools=[TF(10), PW(8, 2)],
        point="Build 10 from two parts; find a missing part by counting the empty boxes.", reveals="Makes a bond to 10 and finds 2 as the other part of 8. Note who counts the counters instead of the gaps.",
        ell="Frame: “___ is a part and ___ is a part.”", tier2="Allow real counters.",
        watch="Saying 8 for the other part. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], w.shape_pick("square", ["square", "triangle", "circle"], "square", when="last term"), _E[1]])
