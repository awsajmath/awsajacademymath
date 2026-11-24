"""PK4 · Subitise 0 to 5 (WRM Reception Spring Block 1 Step 3).
Sources: the teaching slides (One Birthday Candle rhyme; how many candles? show the number on your fingers: 5, 3, 2, 4,
1; a memory game: turn over 2 cards with the same quantity: “I can subitise ___”), the step page (notes and guidance,
key questions, sentence stems, adult-led learning: dot plates 0 to 5 shown quickly, a 0 to 5 dice and a chalk track,
the 6-card memory game, make your own dot plates with dabbers) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcard, numcards, hand, cake, pattern, one, dice, match, INK
from defs._pk_b3 import V, opts, dplate, fist, blank, dotcard

L = dict(
    id="PK_Subitise_0_to_5", warm_h=30, check_h=46,
    tools=["dots", "tenframe", "counters"],
    grade="PK4",
    title="Subitise 0 to 5",
    ican="I can see how many without counting.",
    ccss="K.CC.B.5",
    wrm="WRM Reception · Spring Block 1 · Step 3",
    warm_domains=["Pattern", "Number"],
    prereq=[
        dict(q=f'Show how many dots. Do not count.{V(dice(2, s=140))}', a="2", slide="Show how many dots. Do not count."),
        dict(q=f'Circle the 3.{V(numcards([1, 3, 5], w=80, h=100, fs=70, gap=36, write=False))}', a="3 (in the middle)", slide="Circle the 3."),
    ],
    intro=dict(
        vocab=[("subitise", "see how many without counting"), ("how many", "the number of things"), ("zero", "none, nothing there")],
        svg=side(dplate(3, s=150), dplate(0, s=150), gap=50),
        rule="When we subitise, we just know how many. We do not count.",
        stem="I can subitise ___.",
    ),
    ido=[
        dict(prompt="Show how many candles on your fingers.", svg=side(cake(3, 240), hand(3, 160), gap=60),
             a="3. “I can subitise 3.”",
             notes="Say the One Birthday Candle rhyme. SHOW the cake for 2 seconds, then hide it. ASK: 'How many candles?' "
                   "SAY: 'I did not count. I just know: 3.' Show 3 fingers. All say: 'I can subitise 3.'"),
        dict(prompt="Show how many candles.", svg=side(cake(0, 240), fist(150), gap=60),
             a="0. A closed hand shows zero.",
             notes="SHOW the cake with no candles. ASK: 'How many candles?' SAY: 'Zero. I can see zero candles.' "
                   "Show a closed hand: 'Zero fingers.' Hold up the 0 card."),
    ],
    wedo=[
        dict(prompt="Show how many candles on your fingers.", svg=cake(5, 260),
             a="5",
             notes="Flash the cake for 2 seconds. Children show the number on their fingers. ASK: 'How do you know?' "
                   "Frame: 'I can subitise 5.' Repeat with 4 and 1 candles."),
        dict(prompt="Show how many dots. Do not count.", svg=side(dplate(4, s=180), dplate(pts=[(-0.7, 0), (0, 0), (0.7, 0), (0, 0.7)], s=180), gap=60),
             a="4 and 4: the same amount in a new pattern",
             notes="Flash a dot plate, then hide it. Children show fingers or find the numeral card. "
                   "Show the 2 plates of 4. ASK: 'Is it the same amount?' SAY: 'Yes. 4 and 4. The dots moved.'"),
        dict(prompt="Find 2 cards with the same amount.", svg=side(dotcard(3, 120), dplate(3, s=130), blank(110, 110), dplate(0, s=130), gap=30),
             a="3 dots and the plate of 3; the blank card and the empty plate (0)",
             notes="Play the memory game: 6 cards face down. A child turns over 2 cards. ASK: 'Same amount?' "
                   "If yes, they keep them. Frame: 'I can subitise ___.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle how many candles.", svg=stack(cake(2, 170), numcards([1, 2, 3], w=56, h=70, fs=50, gap=14, write=False), gap=20),
             a="2"),
        dict(stars=1, prompt="Circle how many dots.", svg=stack(dplate(3, s=130), numcards([2, 3, 4], w=56, h=70, fs=50, gap=14, write=False), gap=20),
             a="3"),
        dict(stars=2, prompt="Match the plates to the numbers.", svg=match([dplate(4, s=96), dplate(1, s=96)], [1, 4], gap=30, vgap=30, write=False),
             a="4 dots to 4; 1 dot to 1"),
        dict(stars=3, prompt="Draw 4 dots on the plate.", svg=frame(dplate(0, s=220), pad=6, write=True),
             a="4 dots (any pattern)"),
    ],
    exit=[
        dict(wide=True, prompt="Show how many dots.", svg=side(dplate(5, s=140), dplate(0, s=140), gap=70, write=True), work="",
             a="5 (fingers or the 5 card), then 0 (a closed hand or the 0 card)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle what comes next.{V(stack(pattern(["apple", "pear", "apple", "pear"], s=56, gap=10), opts(one("apple", 60), one("pear", 60), gap=40), gap=16))}',
         a="the apple", slide="Circle what comes next: apple, pear, apple, pear, ...", strand="Pattern", when="last term", calc=False),
    dict(q=f'Count the ducks.{V(line_of("duck", 4, s=64, gap=18))}', a="4", slide="Count the ducks.", strand="Number", when="last month", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will see how many, from 0 to 5, without counting."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 3 · Subitise 0 to 5"
L["guide_url"] = "https://drive.google.com/file/d/1uZo-CcLY3Sk3v6XhmvoXTJxJM6KE73tu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We can see how many are in a small group (0 to 5) without counting, including zero: “I can subitise ___.”</p>
<div class="dnm"><b>Do not miss:</b> flash the picture for 2 seconds, then hide it, so children see and do not count.</div>
<h4>Key model</h4><p>Dot plates and birthday cakes for 0 to 5; show the answer on fingers, a closed hand for 0.</p>
<h4>Avoid</h4><p>Making children count to “prove” it. Leaving the picture up long enough to count.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: patterns, counting to 4.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Flash 2 dots: “How many? Do not count.”</li><li>Point to the 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot see 1 to 3 at a glance, flash dice faces 1 to 3 first, then add 4 and 5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subitise</b> = see how many without counting</li><li><b>how many</b> = the number of things</li><li><b>zero</b> = none</li></ul>
<h4>Teacher words</h4><ul><li>“How many can you see? How do you know?”</li><li>“Show me on your fingers.”</li><li>“Did you count?”</li></ul>
<h4>Resources</h4><p>Dot plates 0 to 5 (with a blank plate), a 0 to 5 dice, 6 picture cards for the memory game, paper plates and dabbers, One Birthday Candle rhyme.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Flash a cake with 3 candles: show 3 fingers.</li><li>A cake with 0 candles: a closed hand.</li><li>Say “I can subitise ___.”</li></ol>
<h4>Watch for</h4><ul><li><b>Counts one by one:</b> flash it faster: “Just look. How many?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flash cakes of 5, 4 and 1; flash dot plates; the memory game with 0 to 5 cards.</p>
<h4>Watch for</h4><ul><li><b>Thinks a new pattern is a new number:</b> show 2 plates of 4: “Same amount? 4 and 4.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Children look, then circle; no touching the dots. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: how many candles, how many dots. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, fingers or a card)</h4><ul><li>Flash the 5 plate: “I can subitise 5.”</li><li>Show the empty plate: “How many?” 0: a closed hand or the 0 card.</li></ul>
<h4>Show call</h4><p>Flash 3 dots on a line and 3 dots in a triangle. “Same amount? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can subitise ___.” “There are ___.”</p><h4>Support</h4><p>Show fingers first, then circle.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: say the pattern aloud; touch each duck.")
for p, g in zip(L["prereq"], [
    _gd(intro="We see how many dots.", steps=["Look at the dots.", "Show the number on your fingers.", "Say: “2.”"],
        tools=[{"k": "dots", "n": 2}],
        point="See 2 without counting: the dots make a shape we know.", say="“How many? Do not count.”", ell="Show 2 fingers with the class.",
        tier2="Use a real dice.", watch="Counting each dot. Response: “Just look. How many?”",
        stuck="Gate: if a child cannot see 1 to 3 at a glance, flash dice faces 1 to 3 before the lesson."),
    _gd(intro="We find the numeral 3.", steps=["Point to each numeral.", "Say its name.", "Circle the 3."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="Each numeral tells how many. 3 is as many as 3 fingers.", say="“Point to the 3.”", ell="Frame: “This is 3.”",
        tier2="Trace a 3 card with a finger.", watch="Circling 5. Response: “Show me 3 fingers. Which card is 3?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Subitise means we just know how many, because we know the shape of small groups.",
                       ell="Pre-teach 3 words: subitise (point to your eyes: see it), how many (open hands), zero (closed hand).",
                       student="“I can subitise ___.” Rehearse: choral, partner, on your own.",
                       tier2="Flash small amounts (1 to 3) first.")
for p, g in zip(L["ido"], [
    _gd(intro="We see how many candles.",
        steps=["Show the cake for 2 seconds.", "Hide it.", "Show 3 fingers.", "Say: “I can subitise 3.”"],
        tools=[{"k": "dots", "n": 3}],
        point="3 candles make a shape we know, so we can just see 3.", say="“How many candles? Did you count?”", student="“I can subitise 3.”",
        ell="Show fingers before saying the number.", tier2="Start with 1 and 2 candles.",
        watch="Counting the candles. Response: “Just look. You know it.”"),
    _gd(intro="We see zero candles.",
        steps=["Show the cake with no candles.", "Ask: “How many?”", "Show a closed hand.", "Say: “Zero candles.”"],
        tools=[{"k": "tenframe", "count": 0}],
        point="No candles at all is zero. None is an amount too.", say="“How many candles? How do you know?”", student="“Zero.”",
        ell="Closed hand means zero.", tier2="Show the 0 card next to the cake.",
        watch="Saying “no number”. Response: “None is a number: zero.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We see 5 candles.",
        steps=["Flash the cake.", "Show fingers.", "Say: “I can subitise 5.”"],
        tools=[{"k": "dots", "n": 5}],
        point="See 5 as 4 and 1, or like the dice 5. Small groups help us just know.", say="“How do you know?”", student="“I can subitise 5.”",
        ell="Frame: “I can subitise ___.”", tier2="Show 4 and 1 hands.",
        watch="Showing 4 fingers. Response: “Look again. How many?”"),
    _gd(intro="We see dots on plates.",
        steps=["Flash a plate.", "Show fingers.", "Show a new plate of 4.", "Say: “Same amount.”"],
        tools=[{"k": "dots", "n": 4}],
        point="The dots moved, but none were added or taken away. Still the same amount.", say="“Is it the same amount?”", student="“4 and 4. Same.”",
        ell="Forced choice: “same or different?”", tier2="Count once to check, then flash again.",
        watch="Saying a new pattern is a new number. Response: “The dots moved. How many?”"),
    _gd(intro="We find cards with the same amount.",
        steps=["Turn over 2 cards.", "Say how many on each.", "Same? Keep them."],
        tools=[{"k": "dots", "n": 3}],
        point="Match by how many, not by color or look.", say="“Same amount?”", student="“I can subitise 3.”",
        ell="Frame: “It is ___ and ___.”", tier2="Play with 4 cards (0 to 3).",
        watch="Matching by color. Response: “How many on each?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we see how many candles.",
        steps=["Look at the candles.", "Show fingers.", "Circle the number."],
        tools=[{"k": "dots", "n": 2}],
        point="2 dots make a shape we know. Just look: 2.", ell="Frame: “I can subitise 2.”", tier2="Show 2 fingers first.",
        tell="“Look. Do not count.”", watch="Circling 3. Response: “Look again. Show me with fingers.”"),
    _gd(intro="In this problem we see how many dots.",
        steps=["Look at the plate.", "Show fingers.", "Circle the number."],
        tools=[{"k": "dots", "n": 3}],
        point="3 dots make a shape we know. Just look: 3.", ell="Frame: “I can subitise 3.”", tier2="Cover the plate, then show it for 2 seconds.",
        tell="“Look. Do not count.”", watch="Circling 4. Response: “Show me with fingers.”"),
    _gd(intro="In this problem we match plates to numbers.",
        steps=["Look at the first plate: 4.", "Draw a line to 4.", "Look at the next plate: 1.", "Draw a line to 1."],
        tools=[{"k": "dots", "n": 4}],
        point="★★ 4 dots make a square, like the dice 4, so we know it is 4 without counting. 1 dot on its own is 1.", ell="Frame: “There are ___ dots.”", tier2="Do the first line together.",
        tell="“Look. Do not count.”", watch="Matching the plates to the nearest number. Response: “How many dots? Look again.”"),
    _gd(intro="In this problem we draw 4 dots.",
        steps=["Draw 1 dot.", "Draw 3 more dots.", "Look: can you see 4?"],
        tools=[{"k": "dots", "n": 4}],
        point="★★★ Make a pattern of 4, like 2 and 2, so we can just see it.", ell="Frame: “I made 4.”", tier2="Put 4 counters on the plate first.",
        tell="“Make a pattern you can see.”", watch="Drawing 5 dots. Response: “Look. How many?”",
        reveals="Makes a pattern that shows 4."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Show how many dots.",
        steps=["Flash the plate of 5.", "Child shows 5 fingers.", "Show the empty plate.", "Child shows a closed hand: 0."],
        tools=[{"k": "dots", "n": 5}],
        point="Subitise 5 and represent 0.", reveals="Shows 5 without counting and shows zero with a fist or the 0 card.",
        ell="Frame: “I can subitise ___.”", tier2="Allow the 0 to 5 cards to point to.",
        watch="Counting the dots. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([1, 2, 3, 4]), w.night(when="last week"), _E[1], _E[0]])
