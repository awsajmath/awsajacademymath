"""PK4 · Subitise 4 and 5 (title as the site spells it; the text uses US "subitize").
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 2: the teaching slides (dot plates: How many dots? Show the
number on your fingers; match the numerals 4 and 5 to the plates; find a partner with the same plate), the step page
(notes and guidance, key questions, sentence stems, adult-led activities: buttons on a five frame, dot plates and
fingers, bean-bag swat on numeral cards 1 to 5, the missing picture card game) and its Guide D teaching guide.
Sheet ideas: MW4K Counting and Cardinality, Count the Pictures and Counting on a Ten Frame sheets. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _w
from defs._pk_a import (pkpic, one, caption, numcards, line_of, plate, PLATES, hand, drawbox)
from defs._pk_b2 import V, side, stack, match, boxshapes, row, frame, WARM_GUIDE, attach

P = lambda k, s=170: plate(PLATES[k] if isinstance(k, str) else k, s=s).replace('fill="white"', 'fill="#fffdf7"', 1)
PALE = "#fffdf7"
# new arrangements used only on the sheet (not in the I Do / We Do)
P4_PAIRS = [(-0.75, -0.45), (-0.75, 0.45), (0.75, -0.45), (0.75, 0.45)]        # 2 and 2, far apart
P4_SLANT = [(-0.75, -0.75), (-0.25, -0.25), (0.25, 0.25), (0.75, 0.75)]
P5_RING = [(0, -0.9), (0.86, -0.28), (0.53, 0.73), (-0.53, 0.73), (-0.86, -0.28)]
P5_2AND3 = [(-0.8, -0.5), (-0.8, 0.5), (0.5, -0.8), (0.5, 0), (0.5, 0.8)]

L = dict(
    id="PK_Subitise_4_and_5", warm_h=30, check_h=46,
    tools=["dots", "tenframe", "counters", "timer"],
    grade="PK4",
    title="Subitize 4 and 5",
    slug="pk-subitise-4-and-5",  # keep the live URL (old title "Subitise 4 and 5", UK spelling)
    ican="I can see 4 and 5 without counting.",
    ccss="K.CC.B.5",
    wrm="WRM Reception · Autumn Block 5 · Step 2",
    student_intro="In this lesson we will see 4 and 5 without counting.",
    warm4=[
        dict(q=f'<p>Color the circles.</p>{V(boxshapes([("circle", PALE, 0), ("triangle", PALE, 0), ("circle", PALE, 0)], s=90))}',
             a="the 1st and 3rd shapes", slide="Color the circles.", strand="Shapes", when="last month"),
        dict(q=f'<p>Circle what comes next.</p>{V(stack(row(["apple", "banana", "apple", "banana", "apple"], s=60, blanks=1), side(*[frame(one(k, 56), pad=6) for k in ("apple", "banana")], gap=20), gap=16))}',
             a="the banana", slide="Circle what comes next.", strand="Patterns", when="last month"),
    ],
    prereq=[
        # picture fixes (4 Dec): number cards to circle, so the paper check can be marked; the fingers stay in the teacher note
        dict(q=f'Look at the dots. Circle how many.{V(stack(P("3tri", 150), numcards([3, 4, 5], w=70, h=84, fs=56, gap=30, write=False), gap=20))}', a="3 (the first card). Then shows 3 fingers", slide="Look at the dots. Circle how many."),
        dict(q=f'Touch and count the cars. Circle how many.{V(stack(line_of("car", 4, s=70, gap=24), numcards([3, 4, 5], w=70, h=84, fs=56, gap=30, write=False), gap=20))}', a="4 (in the middle)", slide="Touch and count the cars. Circle how many."),
    ],
    intro=dict(
        vocab=[("subitize", "see how many in a flash"), ("without counting", "no touching, no 1, 2, 3"), ("same", "the same number")],
        svg=side(caption(P("4sq", 150), "4"), caption(P("4line", 150), "4"), caption(P("4T", 150), "4"), gap=50),
        rule="I can see how many without counting. 4 can look different and still be 4.",
        stem="I can see ___ without counting. I can subitize ___.",
    ),
    ido=[
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P("4sq", 240), hand(4, 200), gap=80),
             a="4. “I can see 4 without counting.”",
             notes="DO: Show a real paper plate with 4 dots like a dice for 2 seconds, then hide it. SAY: 'How many dots? Don't count. Show me on your fingers.' "
                   "Show the slide. SAY: 'I saw 2 at the top and 2 at the bottom. That is 4. I did not count. I can subitize 4.' Children show 4 fingers. All say: 'I can see 4 without counting.'"),
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P("5line", 260), hand(5, 200), gap=70),
             a="5. A line of 5 dots.",
             notes="Flash a plate with 5 dots in a line, then hide it. SAY: 'A line is harder. I saw 3 and 2 more. That is 5.' Show the slide. "
                   "Point to 3 dots, then 2 dots: '3 and 2. 5.' Count once to check: 1, 2, 3, 4, 5. Children show 5 fingers (a whole hand)."),
    ],
    wedo=[
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=P("4T", 280),
             a="4", notes="Flash the slide for 2 seconds (cover it with paper, then lift and drop). ASK: 'How many? Show me on your fingers.' "
                          "Children hold up fingers. ASK: 'How did you see it?' A child says: '3 on top and 1 below.' Count once together to check: 4."),
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=P("5pyr", 280),
             a="5", notes="Flash, then hide. Children show fingers. ASK: 'What did you see?' Take 2 ways: '1, 2 and 2' or '3 at the bottom and 2 on top.' "
                          "SAY: 'Different ways of seeing, same number: 5.' All say: 'I can see 5 without counting.'"),
        dict(prompt="Match the number to the plate.", svg=match([P("5W", 200), P("4zig", 200)], [4, 5], gap=70),
             a="The zigzag of 4 goes to 4. The W of 5 goes to 5.",
             notes="Put numeral cards 4 and 5 on the board. Flash one plate, then show it. A child draws a line to its numeral. "
                   "ASK: 'How did you know it was 5?' Accept: 'I saw 3 and 2.' Then partners: each child gets a plate and finds a partner with the same number."),
        dict(prompt="Throw the beanbag on the number you see.", svg=stack(P("4L", 190), numcards([1, 2, 3, 4, 5], w=70, h=80, fs=52, gap=20, write=False), gap=26),
             a="the beanbag lands on 4",
             notes="Lay numeral cards 1 to 5 on the floor. Flash a dot plate. A child throws a bean bag (or swats with a fly swat) at the numeral that matches. "
                   "The class checks: 'Is it 4? Show me on your fingers.' Use plates of 1 to 5 in new arrangements; repeat with 4 or 5 children."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Color the plate with 4 dots.", svg=_w(side(P("4diam", 150), P("5dice", 150), P("5line", 150), gap=50)),
             a="the first plate (4 dots)"),
        dict(stars=1, prompt="Match each plate to a hand.", svg=match([P("5cross", 160), P("3line", 160)], [hand(3, 140), hand(5, 140)], gap=40),
             a="the cross of 5 to 5 fingers, the line of 3 to 3 fingers"),
        dict(stars=2, wide=True, prompt="Circle the 2 plates with 5 dots.",
             svg=side(P(P5_RING, 140), P(P4_PAIRS, 140), P(P5_2AND3, 140), gap=50),
             a="the ring of 5 and the 2 and 3 plate (both 5)"),
        dict(stars=3, prompt="Draw 5 dots on the plate.", svg=_w(plate([], s=260)),
             a="5 dots in any arrangement; a partner sees 5 without counting"),
    ],
    exit=[
        # picture fixes (4 Dec): number cards under each plate to circle; showing it on fingers stays in the teacher note
        dict(wide=True, prompt="Look at the dots. Circle how many.",
             svg=side(stack(P(P4_SLANT, 170), numcards([3, 4, 5], w=60, h=72, fs=48, gap=18, write=False), gap=16),
                      stack(P("5scat", 170), numcards([3, 4, 5], w=60, h=72, fs=48, gap=18, write=False), gap=16), gap=70), work="",
             a="4 (the slant plate), then 5 (the scattered plate), seen without counting. Then shown on fingers"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 2 · Subitize 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1ESzQpZlIBppj2dcRA_A_eEqjKck6LXDg/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children see 4 and 5 in a flash, without counting, and show them on their fingers: “I can see ___ without counting.”</p>
<div class="dnm"><b>Do not miss:</b> 4 is not always the dice square. 4 in a line, an L or a T is still 4; 5 in a line or a pyramid is still 5.</div>
<h4>Key model</h4><p>Paper dot plates flashed for 2 seconds, then hidden. Fingers show the number.</p>
<h4>Avoid</h4><p>Leaving the plate up so children count one by one. Numbers past 5. Writing numerals.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, easy then harder. 3 minutes. Read each question aloud; children point first, then color or circle. Rotate: shapes, patterns.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>See 3 dots in a flash, circle 3 and show 3 fingers.</li><li>Touch and count 4 cars, circle 4.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot subitize 3, pause. Flash plates of 1, 2 and 3 only, then build to 4 with the dice pattern.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subitize</b> = see how many in a flash</li><li><b>without counting</b> = no touching, no 1, 2, 3</li><li><b>same</b> = the same number</li></ul>
<h4>Teacher words</h4><ul><li>“How many? Show me on your fingers.”</li><li>“How did you see it?”</li><li>“Where are the 2? Where are the 3?”</li></ul>
<h4>Routine</h4><p>Flash, hide, fingers up, say how you saw it, then count once to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Flash 4 like a dice: 2 and 2.</li><li>Flash 5 in a line: 3 and 2.</li><li>Show the hand with the same number.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts each dot:</b> flash faster. “What groups did you see?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flash plates of 4 and 5 in new arrangements, match numerals to plates, find a partner with the same plate, then bean-bag swat on numeral cards 1 to 5.</p>
<h4>Watch for</h4><ul><li><b>Thinks a new arrangement is a new number:</b> “Different place, same number.” Count once to check.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Check every child's first ★ problem within 2 minutes. Counters and a five frame on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: see 4, see 5. Leave the plates with 5 (★★) and drawing 5 dots (★★★) until 4 and 5 are seen in a flash.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>On paper: circle 4 under the slant plate and 5 under the scattered plate.</li><li>Then cover both plates. Show the 4 plate for 2 seconds: child shows 4 fingers. Then the 5 plate: 5 fingers.</li><li>If time: “How did you see it?”</li></ul>
<h4>Show call</h4><p>Show 2 plates of 5 in different arrangements. “Are they the same number? How do you know?” A child says the groups they see.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___ without counting.” “I can subitize ___.” “I saw ___ and ___.”</p><h4>Support</h4><p>Counters on a five frame to copy the plate, then count once to check.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 2 slides and adult-led ideas (dot plates and fingers, buttons on a five frame, bean-bag swat on numeral cards, the missing picture card game); sheet ideas from the MW4K Counting and Cardinality and Counting on a Ten Frame sheets, redrawn. Materials: paper plates with 1 to 5 dots in different arrangements, numeral cards 1 to 5, bean bags, a five frame, buttons or counters.</p>""",
}
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will see 4 and 5 without counting.",
                       point="We can see small numbers without counting. 4 can look different and still be 4.",
                       ell="Pre-teach 3 words: subitize (point to your eyes: see it), without counting (finger on lips), same (2 hands together).",
                       student="“I can see ___ without counting.” Rehearse: choral, partner, on your own.",
                       tier2="Copy a plate with counters on a five frame, then say the number.")
D = lambda n: [{"k": "dotcards", "n": n}, {"k": "fingers", "n": n}]
attach(L, {
    "prereq": [
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the dots.", "Say how many: 3.", "Circle 3.", "Show 3 fingers."],
            tools=D(3), point="3 dots make a shape we know, a triangle, so we just see 3.", say="“How many? Show me.”", ell="Show 3 fingers and say “three” together.",
            tier2="Flash a real dice on 3 several times.",
            watch="Counting the dots one by one. Response: flash it faster: “What shape did you see? A triangle of 3.”"),
        _gd(intro="Here are some cars. Touch and count.", steps=["Touch each car.", "Count: 1, 2, 3, 4.", "Say: “4.” Circle 4."],
            tools=[{"k": "counters", "n": 4, "color": "red"}], point="Touch each car once and say one number. The last number tells how many: 4.", say="“How many cars?”",
            ell="Frame: “There are 4 cars.”", tier2="Move 4 toy cars into a line as you count.",
            watch="Touching a car twice. Response: “One number for each car.”",
            stuck="Gate: if a child cannot subitize 3, flash plates of 1, 2 and 3 before the lesson."),
    ],
    "ido": [
        _gd(intro="Look at the plate. How many dots?", steps=["Flash the plate. Hide it.", "Children show fingers.", "Show it again: 2 and 2.", "Say: “I can see 4 without counting.”"],
            tools=D(4), point="See 4 as 2 and 2. Small groups we know help us see 4 without counting.", say="“I saw 2 at the top and 2 at the bottom. 4.”", student="“I can see 4 without counting.”",
            ell="Show 2 fingers on each hand, then put them together: 4.", tier2="Copy the plate with 4 counters, then flash it again.",
            watch="Starting to count aloud. Response: “No counting. Look! What did you see?”"),
        _gd(intro="Look at the plate. How many dots now?", steps=["Flash the line. Hide it.", "Children show fingers.", "Show it: 3 and 2.", "Count once to check: 5."],
            tools=D(5), point="See 5 as 3 and 2. Splitting the line into small groups helps us just know.", say="“A line is harder. I saw 3 and 2 more.”", student="“I can see 5 without counting.”",
            ell="Show a whole hand: 5.", tier2="Cover 2 dots, show 3, then show all 5.",
            watch="Saying 4 for the line. Response: “Count once to check: 5.”"),
    ],
    "wedo": [
        _gd(intro="Look at the plate. How many dots?", steps=["Flash the plate. Hide it.", "Show fingers.", "Say how you saw it: 3 and 1.", "Count once to check."],
            tools=D(4), point="The dots moved, but none were added or taken away: still 4.", say="“How did you see it?”", student="“I saw 3 and 1. I can see 4.”",
            ell="Frame: “I saw ___ and ___.”", tier2="Flash it 3 times before asking.",
            watch="Saying a new number because the dots moved. Response: “Different place, same number. Count to check.”"),
        _gd(intro="Look at the plate. How many dots?", steps=["Flash the plate. Hide it.", "Show fingers.", "Say how you saw it.", "Say: “I can see 5.”"],
            tools=D(5), point="5 can be seen as 4 and 1, or 3 and 2. Each way is still 5.", say="“What did you see?”", student="“I saw 3 and 2. 5.”",
            ell="Point to each small group as children say its number.", tier2="Show the plate longer, then shorter.",
            watch="Counting each dot. Response: “Look! Show me fingers first.”"),
        _gd(intro="Match each plate to its number.", steps=["Look at a plate.", "Say how many.", "Draw a line to the number."],
            tools=[{"k": "numcards", "from": 1, "to": 5}, {"k": "dotcards", "n": 5}], point="See how many dots, then find the numeral that tells that many.",
            say="“Which number shows how many?”", student="“This plate shows 5.”",
            ell="Say the number word as you point to the card.", tier2="Forced choice: “4 or 5?”",
            watch="Joining straight across. Response: “How many dots? Find that number.”"),
        _gd(intro="Look at the plate. Throw the beanbag on the number.", steps=["Look at the plate.", "Say how many.", "Throw the beanbag on that number."],
            tools=[{"k": "numcards", "from": 1, "to": 5}, {"k": "dotcards", "n": 4}], point="See how many in the flash, then find the numeral that tells that many.",
            say="“Throw to the number you see.”", student="“It is 4.”",
            ell="Say the numbers 1 to 5 as you point to the floor cards.", tier2="Use only cards 3, 4 and 5 at first.",
            watch="Throwing to 5 for 4 dots. Response: “Show me on your fingers. Now find that number.”"),
    ],
    "youdo": [
        _gd(intro="Look at the plates. Which one has 4 dots?", steps=["Look at a plate.", "Say how many.", "Is it 4?", "Color that plate."],
            tools=D(4), point="Look for 4 as 2 and 2. A plate of 5 has one more.", ell="Frame: “This plate has 4 dots.”", tier2="Cover the other plates; look at one at a time.",
            tell="“Look. Do not count.”", watch="Coloring a 5 plate. Response: “Show me on your fingers. Is it 4 or 5?”"),
        _gd(intro="Look at the plates and the hands.", steps=["Look at the plate.", "Say how many dots.", "Find the hand with that many fingers.", "Draw a line."],
            tools=D(5), point="Dots and fingers match when they show the same number.", ell="Frame: “3 dots, 3 fingers.”", tier2="Hold up your fingers next to each picture.",
            tell="“Same number of dots and fingers.”", watch="Joining straight across. Response: “How many fingers on this hand?”"),
        _gd(intro="Look at the plates. Which ones have 5 dots?", steps=["Look at each plate.", "Say how many.", "Circle the 2 plates with 5."],
            tools=D(5), point="★★ The same number can look different. Look at how many, not where.", ell="Frame: “They both have 5.”", tier2="Copy each plate with counters.",
            tell="“Different place, same number.”", watch="Circling the plate of 4. Response: “How many on it? Count to check.”"),
        _gd(intro="Draw 5 dots on the plate.", steps=["Draw 1 dot.", "Keep going: 2, 3, 4, 5.", "Stop at 5.", "Show a partner: can they see 5?"],
            tools=D(5), point="★★★ Make 5 your way, like 3 and 2, so it is easy to see.", ell="Frame: “I drew 5 dots.”", tier2="Put 5 counters on the plate first.",
            tell="“Make 5 your way.”", watch="Drawing 6 or more. Response: “Count your dots. Cross one out.”",
            reveals="Can make 5 in a new arrangement. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Look at the plate. How many dots?", steps=["Show the 4 plate for 2 seconds.", "Child shows 4 fingers.", "Show the 5 plate.", "Child shows 5 fingers."],
            tools=D(5), point="See 4 and 5 without counting and show them on fingers.",
            reveals="Shows 4 and 5 fingers without counting. Note who counts dot by dot or says the wrong number.",
            ell="Frame: “I can see ___.”", tier2="Allow a second look.",
            watch="Counting aloud while looking. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([1, 2, 3]), _E[0], w.position("ball", "under", "table", "on", when="last week"), _E[1]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_F = lambda n, lay=None, parts=None: dict({"k": "dotcards", "n": n, "flash": 2}, **({"layout": lay} if lay else {}), **({"parts": parts} if parts else {}))
_FG = lambda n: {"k": "fingers", "n": n}
_add26(L, {
    "prereq": [
        _S(["Put 3 counters on a paper plate in a triangle.", "Flash it. Show 3 fingers."], ["Flash the 3 dot card.", "See the triangle: 3."],
           "“3 makes a triangle. I see 3.”", [_F(3), _FG(3)]),
        _S(["Line up 4 toy cars.", "Touch each one and move it: 1, 2, 3, 4."], ["Put a counter on each car.", "Count the counters: 4."],
           "“One touch, one number. The last number is 4.”", [{"k": "counters", "n": 4, "color": "red"}, {"k": "tenframe", "count": 4}]),
    ],
    "ido": [
        _S(["Put 4 counters on a plate: 2 at the top, 2 at the bottom.", "Flash it. Show 4 fingers."], ["Flash the dice 4 card.", "See 2 and 2: 4."],
           "“2 and 2 is 4. I did not count.”", [_F(4, parts=[2, 2]), _FG(4)]),
        _S(["Put 5 counters in a line: 3 red, 2 yellow.", "Flash it. Show a whole hand."], ["Flash 5 in a line in 2 colors.", "See 3 and 2: 5."],
           "“I saw 3 and 2 more. That is 5.”", [_F(5, "line", [3, 2]), _FG(5)]),
    ],
    "wedo": [
        _S(["Put 4 counters: 3 in a row, 1 below.", "Flash it. Show fingers."], ["Flash 4 in 2 colors: 3 and 1.", "Say what you saw."],
           "“3 and 1 is 4.”", [_F(4, parts=[3, 1]), _FG(4)]),
        _S(["Put 5 counters: 3 at the bottom, 2 on top.", "Flash it. Show a whole hand."], ["Flash 5 in 2 colors: 3 and 2.", "Say what you saw."],
           "“Different ways of seeing, same number: 5.”", [_F(5, parts=[3, 2]), _FG(5)]),
        _S(["Make a plate of 4 and a plate of 5 with counters.", "Put the 4 and 5 cards beside the plate that matches."], ["Look at a plate. Say how many.", "Draw a line to that numeral."],
           "“I saw 3 and 2, so it is 5.”", [_F(4, "scatter"), _F(5, "scatter"), {"k": "numcards", "from": 4, "to": 5}]),
        _S(["Lay numeral cards 1 to 5 on the floor.", "Flash a plate of 4 counters. Stand on the number."], ["Flash the 4 card.", "Point to 4 on the number cards."],
           "“I see 4, so I go to 4.”", [_F(4, "scatter"), {"k": "numcards", "from": 1, "to": 5}]),
    ],
    "youdo": [
        _S(["Make 3 plates: 4, 5 like a dice, 5 in a line.", "Look at each: is it 4?"], ["Look at each plate.", "Color the one you see as 4."],
           "“4 in a diamond is still 4.”", [_F(4), _F(5)]),
        _S(["Make a plate of 5 (a cross) and a plate of 3 (a line).", "Show the same on your fingers."], ["Look at a plate. Show fingers.", "Draw a line to the hand that matches."],
           "“The cross is 5, a whole hand. The line is 3.”", [_F(5), _F(3, "line"), _FG(5)]),
        _S(["Make plates: 5 in a ring, 4 in pairs, 5 as 2 and 3.", "Look at each: is it 5?"], ["Look at each plate.", "Circle the 2 you see as 5."],
           "“A ring of 5 and 2 and 3: both are 5.”", [_F(5, "scatter"), _F(5, parts=[2, 3]), _F(4)]),
        _S(["Put 5 counters on a paper plate in a pattern you know.", "Draw a dot where each counter is."], ["Draw dots like the dice 5: 4 corners and 1 in the middle.", "Ask a partner: how many?"],
           "“4 and 1 make 5. My partner can see 5.”", [_F(5), {"k": "counters", "n": 5, "color": "red"}]),
    ],
    "exit": [
        _S(["Flash a plate of 4 on a slant, then a plate of 5 scattered.", "Show fingers each time."], ["Flash the 4 card, then the 5 card.", "Show 4 fingers, then 5."],
           "“I can see 4. I can see 5.”", [_F(4, "scatter"), _F(5, "scatter"), _FG(5)]),
    ],
})

_POS = {"k": "position", "obj": "ball", "hide": True}
L["warm4_guides"] = [
    _gd(intro="In this box we find the next number.", steps=["Say the numbers: 1, 2, 3.", "What comes next?", "Say or write: 4."],
        point="When we count, each number is 1 more. After 3 comes 4.", ell="Frame: “After 3 comes 4.”", tier2="Count along a number track with a finger.",
        watch="Saying 2. Response: “Count with me: 1, 2, 3 ...”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}],
        support=_S(["Build towers of 1, 2, 3 cubes.", "Build the next tower: 1 more cube. It has 4."], ["Point to each number as you say it.", "The next one is 1 more: 4."],
                   "“1 more than 3 is 4.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}])),
    _gd(intro="In this box we color the circles.", steps=["Look at the 3 shapes.", "Find the round ones.", "Color the 2 circles."],
        point="A circle is round all the way with no corners. The triangle has 3 corners.", ell="Frame: “This is a circle.”", tier2="Trace a real circle and a triangle tile.",
        watch="Coloring the triangle. Response: “Count its corners. Is it round?”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "circle"]}],
        support=_S(["Put a hoop and a triangle block on the table.", "Trace each with a finger: round, or corners?"], ["Trace each shape in the picture.", "Color the ones with no corners."],
                   "“Round all the way: a circle.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the ball under the table.", steps=["Look at the 2 pictures.", "Find the ball below the table top.", "Circle it."],
        point="Under means below something: the table is over the ball.", ell="Frame: “The ball is under the table.” Point down.", tier2="Put a real ball on and under a table.",
        watch="Circling the ball on the table. Response: “Is the table on top of the ball?”", tools=[_POS],
        support=_S(["Put a real ball on a table, then under it.", "Say: on, under."], ["Point to each picture.", "Say on or under. Circle under."],
                   "“The table is over it, so the ball is under.”", [_POS])),
    _gd(intro="In this box we find what comes next.", steps=["Read: apple, banana, apple, banana, apple.", "Say what comes next.", "Circle the banana."],
        point="A pattern repeats: apple, banana, again and again. After apple comes banana.", ell="Frame: “Next is banana.”", tier2="Lay out real fruit.",
        watch="Circling the apple. Response: “Read it with me: apple, banana, apple, banana, apple ... ?”", tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 2}],
        support=_S(["Lay out real apples and bananas in the pattern.", "Say it. Add the next fruit."], ["Point and say each fruit.", "Circle the next one: banana."],
                   "“After apple comes banana.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Subitise 4 and 5: flashdots (planned: a quick look, then hide; "I saw 2 and 2"), dot cards
# (built: the same amount in different patterns, two colors) and fingers to show it.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
FD, DC, FG = bt.FD, bt.DC, bt.FG
_sb(L, {
    "warm": [[o("warm", 0), bt.NC(1, 5, hide=[4]), FG(4)], [o("warm", 1, show=["vertices"]), bt.VE(["round"], ["circle", "triangle", "circle"])],
             [o("warm", 2), bt.TV([[1, 1, "table"], [1, 0, "ball"]], cols=3, rows=2, view="side", words=True)], [o("warm", 3), bt.AP("AB", 2, 2), bt.PM("AB", "colors", 2, 2)]],
    "prereq": [[FD(3, "dice"), DC(3), FG(3)], [bt.CM(4, "car", "line"), bt.TF5(4), bt.CT(4)]],
    "ido": [[FD(4, "dice", parts=[2, 2]), DC(4, "dice", parts=[2, 2]), FG(4)], [FD(5, "random"), DC(5, "line"), FG(5)]],
    "wedo": [[FD(4, "random"), DC(4, "scatter"), FG(4)], [FD(5, "domino", parts=[3, 2]), DC(5, "dice", parts=[3, 2]), FG(5)],
             [bt.NC(1, 5), DC(4, "scatter"), DC(5, "scatter")], [FD(4, "random"), bt.NC(1, 5), DC(4)]],
    "youdo": [[DC(4), FD(4, "random"), FG(4)], [DC(5, "dice"), FG(5), DC(3, "line")], [DC(5, "scatter"), DC(5, "dice", parts=[2, 3]), FD(5, "random")], [DC(5, "scatter"), FG(5), bt.TF5(5)]],
    "exit": [[FD(4, "random"), FD(5, "random"), FG(5)]],
})
_sst(L, {
    "warm": [(FG(4), o("warm", 0)), (bt.PB(["triangle", "hexagon"]), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.PM("AB", "objects", 2, 2), o("warm", 3))],
    "prereq": [(FG(3), DC(3)), (bt.CM(4, "car", "line"), bt.TF5(4))],
    "ido": [(FG(4), DC(4, "dice", parts=[2, 2])), (FG(5), DC(5, "line"))],
    "wedo": [(FG(4), DC(4, "scatter")), (FG(5), DC(5, "dice", parts=[3, 2])), (bt.NC(1, 5), DC(5)), (bt.NC(1, 5), DC(4))],
    "youdo": [(bt.CT(4), DC(4)), (FG(5), DC(5)), (bt.CT(5), DC(5, "dice", parts=[2, 3])), (bt.CT(5), DC(5, "scatter"))],
    "exit": [(FG(5), DC(5, "scatter"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'hide': [4], 'marker': 3}),
        dict(mode='point', prompt='Point to the circles.', correct_when='Points to the 1st and 3rd shapes', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'circle'], 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the banana', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (shows 3 fingers)', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to and count the cars.', correct_when='Points to 4', tool={'k': 'countmat', 'n': 4, 'kind': 'car', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “I can see 4 without counting.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'parts': [2, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. A line of 5 dots.', tool={'k': 'dotcards', 'n': 5, 'layout': 'line'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'parts': [3, 2]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['zigzag of 4', '4'], ['W of 5', '5']], correct_when='Moves or points each one to its match: zigzag of 4 to 4; W of 5 to 5', tool={'k': 'numcards', 'from': 1, 'to': 5}),
        dict(mode='build', prompt='Throw the beanbag on the number you see.', correct_when='Builds it: the beanbag lands on 4', tool={'k': 'numcards', 'from': 1, 'to': 5}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use counters to show the plate with 4 dots.', correct_when='Builds it: the first plate (4 dots)', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['cross of 5', '5 fingers'], ['line of 3', '3 fingers']], correct_when='Moves or points each one to its match: cross of 5 to 5 fingers; line of 3 to 3 fingers', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the 2 plates with 5 dots.', correct_when='Points to the ring of 5 and the 2 and 3 plate (both 5)', tool={'k': 'dotcards', 'n': 5, 'layout': 'scatter'}),
        dict(mode='build', prompt='Put 5 counters on the plate.', correct_when='Builds it: 5 dots in any arrangement; a partner sees 5 without counting', tool={'k': 'dotcards', 'n': 5, 'layout': 'scatter'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (the slant), then 5 (the scattered plate), shown on fingers without ...', tool={'k': 'fingers', 'n': 5}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type): the first plate is done (5 dots, 5 fingers); children show the second plate
add_problem(L, "wedo", dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(frame(side(P("5dice", 190), hand(5, 150), gap=24), pad=10), P("4sq", 220), gap=80),
                            a="4. “I can see 4 without counting.”",
                            notes="Partly worked: the first plate is done: 5 dots, 5 fingers. Flash the second plate (4 like a dice) for 2 seconds. Children show 4 fingers and say the stem."),
            dict(intro="In this problem we finish the last step.", point="The first plate is done: 5. We look at the next plate and just know: 2 and 2 is 4.",
                 steps=["Point to the first plate and hand: “5 dots. 5 fingers.”", "Flash the second plate for 2 seconds.", "Children show 4 fingers. All say: “I can see 4 without counting.”"],
                 say="“This one is done: 5. Look at the next plate. Do not count. How many?”", student="“4. I can see 4 without counting.”",
                 ell="Frame: “I can see ___ without counting.”", tier2="Flash a real plate with 4 counters like a dice.",
                 watch="Showing 5 (copies the first plate). Response: “Look again. 2 on top, 2 below.”",
                 stuck="Reteach the prerequisite: see 1, 2 and 3 without counting. Flash dot plates of 2 and 3, then 2 and 2.", tools=[_F(4, "dice", [2, 2]), _FG(4)]),
            _S(["Put 4 counters on a plate like a dice.", "Show it for 2 seconds. Hide it.", "Show 4 fingers."], ["Point to the first plate and hand: 5 and 5.", "Look at the next plate: 2 and 2."],
               "“2 on top and 2 below. I just know: 4.”", [_F(4), _FG(4)]),
            best=[FD(4, "dice", parts=[2, 2]), DC(4, "dice", parts=[2, 2]), FG(4)], tools=(FG(4), DC(4, "dice", parts=[2, 2])),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row (color the plate with n dots): the 4, then a new 5 and a new 4
def _color_plate(n, keys, pos, at):
    add_problem(L, "youdo", dict(stars=1, prompt=f"Color the plate with {n} dots.", svg=side(*[P(k, 120) for k in keys], gap=40),
                                 a=f"the {pos} plate ({n} dots)"),
                dict(intro=f"In this problem we find the plate with {n} dots.", steps=["Look at each plate.", f"Find {n} without counting.", "Color that plate."],
                     point=f"★ Look at the shape of the dots. {'2 and 2 is 4' if n == 4 else '5 can be 3 and 2'}. Then check by counting.",
                     ell=f"Frame: “This plate has {n} dots.”", tier2="Cover all but one plate. Flash each one.", tell="“Look first. Then check.”",
                     watch=f"Coloring the plate with {5 if n == 4 else 4}. Response: “Look again. How many on this plate?”",
                     stuck="Reteach the prerequisite: see 1, 2 and 3 without counting. Then show 4 as 2 and 2, and 5 as 3 and 2.", tools=[_F(n), _FG(n)]),
                _S([f"Put {n} counters on a real plate.", "Flash it. Show the fingers."], ["Point to each plate.", f"Find the one with {n}."], f"“I can see {n} without counting.”", [_F(n), _FG(n)]),
                best=[DC(n), FD(n, "random"), FG(n)], tools=(bt.CT(n), DC(n)),
                nopencil=dict(mode='point', prompt=f'Point to the plate with {n} dots.', choices=['left', 'right'], answer=pos, at=pos,
                              correct_when=f'Points to the {pos} plate ({n} dots)', tool={'k': 'dotcards', 'n': n, 'layout': 'dice'}),
                at=at)


_color_plate(5, ["4sq", "5pyr"], "right", 1)
_color_plate(4, ["4L", "5W"], "left", 2)
_S45 = "Reteach the prerequisite: see 1, 2 and 3 without counting. Then show 4 as 2 and 2, and 5 as 3 and 2."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: see 3 without counting. Flash a plate of 3 in a triangle."), (None, None)],
    "ido": [(None, _S45), (None, _S45)],
    "wedo": [(None, None), (None, _S45), (None, _S45), (None, "Reteach the prerequisite: the numerals 4 and 5. Match each card to that many fingers."),
             (None, "Reteach the prerequisite: the numerals 1 to 5. Lay the cards in order and count along them.")],
    "youdo": [(None, _S45), (None, None), (None, None), (None, "Reteach the prerequisite: show 3 and 5 on fingers. One hand is 5."), (None, _S45),
              (None, "Reteach the prerequisite: make 5 with counters on a plate, then draw the same.")],
    "exit": [("“Look. How many? Show me on your fingers.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Color the plate with ... dots" problems
