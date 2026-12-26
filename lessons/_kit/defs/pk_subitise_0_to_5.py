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
    title="Subitize 0 to 5",
    slug="pk-subitise-0-to-5",  # old title "Subitise 0 to 5" (UK spelling): the slug keeps the live URL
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
        rule="When we subitize, we just know how many. We do not count.",
        stem="I can subitize ___.",
    ),
    ido=[
        dict(prompt="Show how many candles on your fingers.", svg=side(cake(3, 240), hand(3, 160), gap=60),
             a="3. “I can subitize 3.”",
             notes="Say the One Birthday Candle rhyme. SHOW the cake for 2 seconds, then hide it. ASK: 'How many candles?' "
                   "SAY: 'I did not count. I just know: 3.' Show 3 fingers. All say: 'I can subitize 3.'"),
        dict(prompt="Show how many candles.", svg=side(cake(0, 240), fist(150), gap=60),
             a="0. A closed hand shows zero.",
             notes="SHOW the cake with no candles. ASK: 'How many candles?' SAY: 'Zero. I can see zero candles.' "
                   "Show a closed hand: 'Zero fingers.' Hold up the 0 card."),
    ],
    wedo=[
        dict(prompt="Show how many candles on your fingers.", svg=cake(5, 260),
             a="5",
             notes="Flash the cake for 2 seconds. Children show the number on their fingers. ASK: 'How do you know?' "
                   "Frame: 'I can subitize 5.' Repeat with 4 and 1 candles."),
        dict(prompt="Show how many dots. Do not count.", svg=side(dplate(4, s=180), dplate(pts=[(-0.7, 0), (0, 0), (0.7, 0), (0, 0.7)], s=180), gap=60),
             a="4 and 4: the same amount in a new pattern",
             notes="Flash a dot plate, then hide it. Children show fingers or find the numeral card. "
                   "Show the 2 plates of 4. ASK: 'Is it the same amount?' SAY: 'Yes. 4 and 4. The dots moved.'"),
        dict(prompt="Find 2 cards with the same amount.", svg=side(dotcard(3, 120), dplate(3, s=130), blank(110, 110), dplate(0, s=130), gap=30),
             a="3 dots and the plate of 3; the blank card and the empty plate (0)",
             notes="Play the memory game: 6 cards face down. A child turns over 2 cards. ASK: 'Same amount?' "
                   "If yes, they keep them. Frame: 'I can subitize ___.'"),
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
        # picture fixes (4 Dec): number cards under each plate to circle, so the Exit ticket can be marked
        dict(wide=True, prompt="Circle how many dots.",
             svg=side(stack(dplate(5, s=140), numcards([4, 5, 6], w=64, h=76, fs=50, gap=20, write=False), gap=18),
                      stack(dplate(0, s=140), numcards([0, 1, 2], w=64, h=76, fs=50, gap=20, write=False), gap=18), gap=70), work="",
             a="5 (the middle card), then 0 (the first card). Then show it: 5 fingers, then a closed hand"),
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

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 3 · Subitize 0 to 5"
L["guide_url"] = "https://drive.google.com/file/d/1uZo-CcLY3Sk3v6XhmvoXTJxJM6KE73tu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We can see how many are in a small group (0 to 5) without counting, including zero: “I can subitize ___.”</p>
<div class="dnm"><b>Do not miss:</b> flash the picture for 2 seconds, then hide it, so children see and do not count.</div>
<h4>Key model</h4><p>Dot plates and birthday cakes for 0 to 5; show the answer on fingers, a closed hand for 0.</p>
<h4>Avoid</h4><p>Making children count to “prove” it. Leaving the picture up long enough to count.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: patterns, counting to 4.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Flash 2 dots: “How many? Do not count.”</li><li>Point to the 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot see 1 to 3 at a glance, flash dice faces 1 to 3 first, then add 4 and 5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>subitize</b> = see how many without counting</li><li><b>how many</b> = the number of things</li><li><b>zero</b> = none</li></ul>
<h4>Teacher words</h4><ul><li>“How many can you see? How do you know?”</li><li>“Show me on your fingers.”</li><li>“Did you count?”</li></ul>
<h4>Resources</h4><p>Dot plates 0 to 5 (with a blank plate), a 0 to 5 dice, 6 picture cards for the memory game, paper plates and dabbers, One Birthday Candle rhyme.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Flash a cake with 3 candles: show 3 fingers.</li><li>A cake with 0 candles: a closed hand.</li><li>Say “I can subitize ___.”</li></ol>
<h4>Watch for</h4><ul><li><b>Counts one by one:</b> flash it faster: “Just look. How many?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Flash cakes of 5, 4 and 1; flash dot plates; the memory game with 0 to 5 cards.</p>
<h4>Watch for</h4><ul><li><b>Thinks a new pattern is a new number:</b> show 2 plates of 4: “Same amount? 4 and 4.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Children look, then circle; no touching the dots. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: how many candles, how many dots. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, fingers or a card)</h4><ul><li>On paper: circle 5 under the 5 plate and 0 under the empty plate.</li><li>Then flash the 5 plate: “I can subitize 5.” Show the empty plate: “How many?” 0: a closed hand or the 0 card.</li></ul>
<h4>Show call</h4><p>Flash 3 dots on a line and 3 dots in a triangle. “Same amount? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can subitize ___.” “There are ___.”</p><h4>Support</h4><p>Show fingers first, then circle.</p>""",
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
L["learn_guide"] = _gd(point="Subitize means we just know how many, because we know the shape of small groups.",
                       ell="Pre-teach 3 words: subitize (point to your eyes: see it), how many (open hands), zero (closed hand).",
                       student="“I can subitize ___.” Rehearse: choral, partner, on your own.",
                       tier2="Flash small amounts (1 to 3) first.")
for p, g in zip(L["ido"], [
    _gd(intro="We see how many candles.",
        steps=["Show the cake for 2 seconds.", "Hide it.", "Show 3 fingers.", "Say: “I can subitize 3.”"],
        tools=[{"k": "dots", "n": 3}],
        point="3 candles make a shape we know, so we can just see 3.", say="“How many candles? Did you count?”", student="“I can subitize 3.”",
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
        steps=["Flash the cake.", "Show fingers.", "Say: “I can subitize 5.”"],
        tools=[{"k": "dots", "n": 5}],
        point="See 5 as 4 and 1, or like the dice 5. Small groups help us just know.", say="“How do you know?”", student="“I can subitize 5.”",
        ell="Frame: “I can subitize ___.”", tier2="Show 4 and 1 hands.",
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
        point="Match by how many, not by color or look.", say="“Same amount?”", student="“I can subitize 3.”",
        ell="Frame: “It is ___ and ___.”", tier2="Play with 4 cards (0 to 3).",
        watch="Matching by color. Response: “How many on each?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we see how many candles.",
        steps=["Look at the candles.", "Show fingers.", "Circle the number."],
        tools=[{"k": "dots", "n": 2}],
        point="2 dots make a shape we know. Just look: 2.", ell="Frame: “I can subitize 2.”", tier2="Show 2 fingers first.",
        tell="“Look. Do not count.”", watch="Circling 3. Response: “Look again. Show me with fingers.”"),
    _gd(intro="In this problem we see how many dots.",
        steps=["Look at the plate.", "Show fingers.", "Circle the number."],
        tools=[{"k": "dots", "n": 3}],
        point="3 dots make a shape we know. Just look: 3.", ell="Frame: “I can subitize 3.”", tier2="Cover the plate, then show it for 2 seconds.",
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
    _gd(intro="Circle how many dots.",
        steps=["Look at the plate of 5: circle 5.", "Look at the empty plate: circle 0.", "Then flash the plates: 5 fingers, then a closed hand."],
        tools=[{"k": "dots", "n": 5}],
        point="Subitize 5 and represent 0.", reveals="Shows 5 without counting and shows zero with a fist or the 0 card.",
        ell="Frame: “I can subitize ___.”", tier2="Allow the 0 to 5 cards to point to.",
        watch="Counting the dots. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([1, 2, 3, 4]), w.night(when="last week"), _E[1], _E[0]])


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


_F = lambda n: {"k": "dotcards", "n": n, "flash": 2}
_add26(L, {
    "prereq": [
        _S(["Roll a real dice to 2. Cover it, show it for 2 seconds.", "Children show 2 fingers."], ["Flash the 2 dot card.", "Say: “2 dots, one in each corner.”"],
           "“2 makes a shape we know. We just see it.”", [_F(2), {"k": "fingers", "n": 2}]),
        _S(["Lay out number cards 1, 3, 5.", "Hold up 3 fingers. Find the card that says 3."], ["Point to each numeral and say its name.", "Circle 3."],
           "“This numeral is 3. It means 3 things.”", [{"k": "numcards", "from": 1, "to": 5}, {"k": "fingers", "n": 3}]),
    ],
    "ido": [
        _S(["Put 3 real candles in play dough.", "Cover them, show them for 2 seconds.", "Show 3 fingers."], ["Flash the 3 dot card: a line or a triangle.", "Say 3 without counting."],
           "“I did not count. 3 makes a shape I know.”", [_F(3), {"k": "fingers", "n": 3}]),
        _S(["Show a cake (or plate) with no candles.", "Make a closed hand: zero."], ["Show the empty dot card.", "Say: “Zero. None.”"],
           "“No candles at all is zero.”", [{"k": "dotcards", "n": 0}, {"k": "fingers", "n": 0}]),
    ],
    "wedo": [
        _S(["Put 5 candles in dough: 4 and 1.", "Flash them for 2 seconds.", "Show 5 fingers: a full hand."], ["Flash the dice 5 card.", "See 4 corners and 1 in the middle: 5."],
           "“I see 4 and 1. That is 5.”", [_F(5), {"k": "fingers", "n": 5}]),
        _S(["Put 4 counters on a plate in a square.", "Move them into a line: still 4?"], ["Flash the dice 4 card.", "Flash 4 dots in a new pattern."],
           "“The dots moved. None came or went. Still 4.”", [_F(4), {"k": "dotcards", "n": 4, "layout": "scatter"}]),
        _S(["Lay 6 cards face up first: 3 dots, plate of 3, blank, empty plate.", "Find 2 that show the same amount."], ["Point to 2 cards.", "Say how many on each: same?"],
           "“Same amount, so they match. Blank and empty are both 0.”", [{"k": "dotcards", "n": 3, "layout": "line"}, {"k": "dotcards", "n": 3}]),
    ],
    "youdo": [
        _S(["Put 2 real candles in dough.", "Look for 2 seconds. Show 2 fingers."], ["Look at the candles.", "Circle the card that matches your fingers."],
           "“2 candles: I just see 2.”", [_F(2), {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Put 3 counters on a paper plate in a triangle.", "Look for 2 seconds. Show 3 fingers."], ["Look at the plate.", "Circle the card that matches."],
           "“3 dots make a triangle. I see 3.”", [_F(3), {"k": "numcards", "from": 2, "to": 4}]),
        _S(["Put 4 counters on one plate, 1 on another.", "Put the 1 and 4 cards beside them."], ["Look at a plate. Say how many.", "Draw a line to that number."],
           "“4 dots make a square, like the dice: 4. 1 dot is 1.”", [_F(4), _F(1)]),
        _S(["Put 4 counters on a paper plate: 2 and 2.", "Draw a dot where each counter is."], ["Draw 2 dots, then 2 more under them.", "Look: can you see 4?"],
           "“2 and 2 make a square: I can see 4.”", [{"k": "dotcards", "n": 4}, {"k": "counters", "n": 4, "color": "red", "rows": 2}]),
    ],
    "exit": [
        _S(["Put 5 counters on a plate like the dice 5.", "Show an empty plate."], ["Flash the 5 card, then the empty card.", "Show 5 fingers, then a closed hand."],
           "“I can subitize 5. The empty plate is 0.”", [_F(5), {"k": "dotcards", "n": 0}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find the next number.", steps=["Say the numbers: 1, 2, 3, 4.", "What comes next?", "Say or write: 5."],
        point="When we count, each number is 1 more. After 4 comes 5.", ell="Frame: “After 4 comes 5.”", tier2="Count along a number track with a finger.",
        watch="Saying 3. Response: “Count with me from 1: 1, 2, 3, 4 ...”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}],
        support=_S(["Build towers of 1, 2, 3, 4 cubes.", "Build the next tower: 1 more cube. It has 5."], ["Point to each number as you say it.", "The next one is 1 more: 5."],
                   "“1 more than 4 is 5.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}])),
    _gd(intro="In this box we find the night picture.", steps=["Look at the 2 pictures.", "Find the moon and stars.", "Circle the night picture."],
        point="At night the sky is dark and we see the moon and stars.", ell="Frame: “It is night. It is dark.”", tier2="Talk about bedtime: what do you see in the sky?",
        watch="Circling the sun. Response: “Is it dark? Do we see the moon?”", tools=[{"k": "clock", "time": "8:00"}],
        support=_S(["Turn off the lights and close the blinds: dark like night.", "Hold up a sun card and a moon card."], ["Point to the sun picture: day.", "Point to the moon picture: night."],
                   "“Dark sky, moon and stars: night.”", [{"k": "clock", "time": "8:00"}])),
    _gd(intro="In this box we count the ducks.", steps=["Touch each duck.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
        point="Each duck gets one number. The last number is how many: 4.", ell="Count together: “1, 2, 3, 4.”", tier2="Put a counter on each duck.",
        watch="Touching a duck twice. Response: “One touch, one number.”", tools=[{"k": "tenframe", "count": 4}],
        support=_S(["Put a counter on each duck.", "Move them off as you count: 1, 2, 3, 4."], ["Point to each duck from left to right.", "Say the last number: 4."],
                   "“The last number tells how many: 4.”", [{"k": "tenframe", "count": 4}, {"k": "counters", "n": 4, "color": "yellow"}])),
    _gd(intro="In this box we find what comes next.", steps=["Read: apple, pear, apple, pear.", "Say what comes next.", "Circle the apple."],
        point="A pattern repeats: apple, pear, again and again. After pear comes apple.", ell="Frame: “Next is apple.”", tier2="Lay out real fruit.",
        watch="Circling the pear. Response: “Read it with me: apple, pear, apple, pear ... ?”", tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}],
        support=_S(["Lay out real apples and pears: apple, pear, apple, pear.", "Say it. Add the next fruit."], ["Point and say each fruit.", "Circle the next one: apple."],
                   "“After pear comes apple.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Subitise 0 to 5: flashdots (planned: a quick look, then hide: "How many? How did you see
# it?"), dot cards (built: the same amount in a new pattern, flash) and fingers to show it.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
FD, DC, FG = bt.FD, bt.DC, bt.FG
Q = lambda n, style="dice", layout="dice": [FD(n, style), DC(n, layout), FG(n)]
_sb(L, {
    "warm": [[o("warm", 0), bt.NC(1, 5, hide=[5]), FG(5)], [bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), o("warm", 1)],
             [bt.CM(4, "duck", "line"), bt.TF5(4), FG(4)], [o("warm", 3), bt.AP("AB", 2, 1), bt.PM("AB", "colors", 2, 1)]],
    "prereq": [Q(2), [bt.NC(0, 5), o("prereq", 1), bt.NW(3)]],
    "ido": [Q(3, "random", "line"), [bt.TF5(0), FG(0), DC(0)]],
    "wedo": [Q(5, "random", "line"), [FD(4, "dice"), DC(4, "scatter"), DC(4, "dice")], [DC(3), DC(0), bt.ML(3, 3, "dot", "date")]],
    "youdo": [Q(2, "random", "line"), Q(3, "dice"), [DC(4), DC(1), bt.NC(0, 5)], [DC(4, "scatter"), DC(4, "dice"), FG(4)]],
    "exit": [[FD(5, "random"), DC(5), FG(0)]],
})
_sst(L, {
    "warm": [(FG(5), o("warm", 0)), (o("warm", 1), bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"])), (bt.CM(4, "duck", "line"), bt.TF5(4)), (bt.PM("AB", "objects", 2, 1), o("warm", 3))],
    "prereq": [(FG(2), DC(2)), (bt.NW(3), bt.NC(0, 5))],
    "ido": [(FG(3), DC(3, "line")), (FG(0), bt.TF5(0))],
    "wedo": [(FG(5), DC(5, "line")), (bt.CT(4), DC(4, "scatter")), (bt.CT(3), DC(3))],
    "youdo": [(FG(2), DC(2, "line")), (FG(3), DC(3)), (bt.CT(4), DC(4)), (bt.CT(4), DC(4, "scatter"))],
    "exit": [(FG(5), DC(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'hide': [5], 'marker': 4}),
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the moon)', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'duck', 'layout': 'line'}),
        dict(mode='point', prompt='Point to what comes next: apple, pear, apple, pear,.', correct_when='Points to the apple', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the 3.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to 3 (in the middle)', tool={'k': 'numcards', 'from': 0, 'to': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many candles on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “I can subitize 3.”', tool={'k': 'dotcards', 'n': 3, 'layout': 'line'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the 0 card): 0. A closed hand shows zero.', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many candles on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 and 4: the same amount in a new pattern', tool={'k': 'dotcards', 'n': 4, 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to 2 cards with the same amount.', correct_when='Points to 3 dots and the plate of 3; the blank card and the empty plate (0)', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many candles.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'dotcards', 'n': 2, 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['4 dots', '4'], ['1 dot', '1']], correct_when='Moves or points each one to its match: 4 dots to 4; 1 dot to 1', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='build', prompt='Put 4 counters on the plate.', correct_when='Builds it: 4 dots (any pattern)', tool={'k': 'dotcards', 'n': 4, 'layout': 'scatter'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (fingers or the 5 card), then 0 (a closed hand or the 0 card)', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do 1 type): the first cake is done (2 candles, 2 fingers); children show the second cake
add_problem(L, "wedo", dict(prompt="Show how many candles on your fingers.", svg=side(frame(side(cake(2, 190), hand(2, 130), gap=20), pad=10), cake(4, 210), gap=70),
                            a="4. “I can subitize 4.”",
                            notes="Partly worked: the first cake is done: 2 candles, 2 fingers. Flash the second cake (4 candles) for 2 seconds. Children show 4 fingers and say the stem."),
            dict(intro="In this problem we finish the last step.", point="The first cake is done: 2 candles, 2 fingers. Now we just look at the second cake and know: 4.",
                 steps=["Point to the first cake and hand: “2 candles. 2 fingers.”", "Flash the second cake for 2 seconds.", "Children show 4 fingers. All say: “I can subitize 4.”"],
                 say="“This one is done: 2. Look at the next cake. Do not count. How many?”", student="“4. I can subitize 4.”",
                 ell="Frame: “I can subitize ___.”", tier2="Show 4 real candles or sticks in a square, then hide them.",
                 watch="Counting each candle aloud. Response: “Just look. 2 and 2 is 4.”",
                 stuck="Reteach the prerequisite: see 1, 2 and 3 without counting. Flash dot plates of 1, 2 and 3 first.", tools=[_F(4), FG(4)]),
            dict(concrete=["Push 4 sticks into dough: 2 and 2.", "Show it for 2 seconds. Hide it.", "Show 4 fingers."], visual=["Point to the first cake and hand: 2 and 2 fingers.", "Look at the second cake: 2 and 2 candles."],
                 say="“I see 2 and 2. I just know: 4.”", tools=[_F(4), FG(4)]),
            best=Q(4, "random", "line"), tools=(FG(4), DC(4, "line")),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many candles on your fingers.', choices=[3, 4, 5], answer=4,
                          correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'line'}),
            at=0)

# decision 7: 3 ★ problems of one type in a row (circle how many): candles 2, dots 3, and a new empty plate: 0
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Circle how many dots.", svg=side(dplate(0, s=130), numcards([0, 1, 2], w=56, h=70, fs=50, gap=14, write=False), gap=60),
                             a="0"),
            dict(intro="In this problem we see an empty plate.", steps=["Look at the plate.", "No dots: zero.", "Circle 0."],
                 point="★ An empty plate has no dots. None is zero: 0.", ell="Frame: “There are 0 dots.”", tier2="Show a real empty plate and a closed hand.",
                 tell="“No dots is zero.”", watch="Circling 1. Response: “Are there any dots? None is zero.”",
                 stuck="Reteach the prerequisite: zero means none. Show an empty cup and a closed hand: “zero”.", tools=[_F(0), FG(0)]),
            dict(concrete=["Show a real empty plate.", "Show a closed hand: zero."], visual=["Point to the plate: no dots.", "Circle 0."], say="“No dots. Zero.”", tools=[FG(0), DC(0)]),
            best=[DC(0), FG(0), bt.NC(0, 5)], tools=(FG(0), DC(0)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[0, 1, 2], answer=0, correct_when='Points to or taps 0: 0', tool={'k': 'dotcards', 'n': 0}),
            at=2)
_S3 = "Reteach the prerequisite: see 1, 2 and 3 without counting. Flash dot plates of 1, 2 and 3, then show fingers."
_Z = "Reteach the prerequisite: zero means none. Show an empty cup and a closed hand: “zero”."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: the numerals 1 to 5. Match each card to that many fingers.")],
    "ido": [(None, _S3), (None, _Z)],
    "wedo": [(None, None), (None, _S3), (None, _S3), (None, _Z)],
    "youdo": [(None, _S3), (None, _S3), (None, None), (None, _S3), (None, "Reteach the prerequisite: make 4 with counters as 2 and 2, then draw it.")],
    "exit": [("“How many dots? Circle the number. Then show me.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle how many" problems
