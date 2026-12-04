"""PK4 · Subitise 1, 2 and 3 (Block 3 Step 2). Title as the site spells it; the text uses US "subitize".
Sources: WRM Reception Autumn Block 3 (It's me 1, 2, 3!) Step 2: the teaching slides (dot plates of 1, 2 and 3 in
different arrangements: "How many dots? Show the number on your fingers."; "Match the numerals to the dot plates.";
"Each choose a dot plate. Find someone with the same number of dots as you."), the step page (notes and guidance, key
questions, sentence stems, adult-led activities: a track game with a 1 to 3 dice, objects under bowls, How to Count to
One) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, one, choose, container, dplate, numcards, hand, line_of, guide, WARM_GUIDE,
                         attach, A, INK)
import svg

P = lambda k, s=150: dplate(k, s=s)
EMPTY = lambda s=150: A.plate([], s=s)


def _arrow(w=80, h=40):
    return svg._svg(w, h, f'<line x1="4" y1="{h/2}" x2="{w-18}" y2="{h/2}" stroke="{INK}" stroke-width="5"/>'
                          f'<polygon points="{w-22},{h/2-12} {w-2},{h/2} {w-22},{h/2+12}" fill="{INK}"/>')


L = dict(
    id="PK_Subitise_1_2_and_3", warm_h=30, check_h=46,
    tools=["dotcards", "fingers", "counters", "dice"],
    grade="PK4",
    title="Subitize 1, 2 and 3",
    slug="pk-subitise-1-2-and-3",  # old title "Subitise 1, 2 and 3" (UK spelling): the slug keeps the live URL
    ican="I can see 1, 2 and 3 without counting.",
    ccss="K.CC.B.5",
    wrm="WRM Reception · Autumn Block 3 · Step 2",
    student_intro="In this lesson we will see how many dots without counting.",
    warm4=[
        dict(q=f'<p>Circle the 2 that match.</p>{V(choose(["fish", "duck", "fish"], s=90, write=False))}',
             a="the 2 fish (first and last)", slide="Circle the 2 that match.", strand="Matching", when="last month"),
        dict(q=f'<p>Circle the empty cup.</p>{V(side(A.container("cup", 0.9, s=130), A.container("cup", 0, s=130), A.container("cup", 0.5, s=130), gap=40))}',
             a="the middle cup", slide="Circle the empty cup.", strand="Capacity", when="last week"),
    ],
    prereq=[
        # picture fixes (4 Dec): number cards to circle, so the paper check can be marked; the fingers stay in the teacher note
        dict(q=f'Count the stars. Circle how many.{V(stack(line_of("star", 3, s=80, gap=30), numcards([1, 2, 3], w=70, h=84, fs=56, gap=30), gap=20))}', a="3 (the last card). Then shows 3 fingers",
             slide="Count the stars. Circle how many."),
        dict(q=f'Circle 2.{V(numcards([1, 2, 3], w=80, h=96, fs=64, gap=30))}', a="the 2 (middle card)", slide="Circle 2."),
    ],
    intro=dict(
        vocab=[("subitize", "see how many without counting"), ("dot plate", "a plate with dots on it"), ("same", "the same number")],
        svg=side(P(2, 120), P("2up", 120), P("2slant", 120), gap=30),
        rule="I can see how many. I do not need to count.",
        stem="There are ___ dots.",
    ),
    ido=[
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P(2, 200), hand(2, s=170), gap=80),
             a="2. “There are 2 dots.”",
             notes="Flash the plate for 2 seconds, then hide it. ASK: 'How many dots?' Children show fingers. Show the plate again: "
                   "'2 dots. I can see 2. I did not count.' Show 2 fingers. All say: 'There are 2 dots.'"),
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P(3, 200), hand(3, s=170), gap=80),
             a="3. “There are 3 dots.”",
             notes="Flash a plate of 3 (a triangle). Hide it. ASK: 'How many?' Children show 3 fingers. Reveal: 'Yes, 3. I can see 3 without counting.' "
                   "Then flash 1 dot: 'There is 1 dot.'"),
    ],
    wedo=[
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P("3line", 200), P("3diag", 200), gap=60),
             a="3 and 3. Both plates show 3.",
             notes="Flash the first plate (3 in a line), then the second (3 on a slant). ASK: 'How many dots?' for each. "
                   "SAY: '3 can look different. It is still 3.' Children show 3 fingers each time."),
        dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(P("2up", 200), P(1, 200), gap=60),
             a="2, then 1",
             notes="Flash each plate quickly. Children show fingers. If a child counts each dot, flash faster: 'Just look.' "
                   "SAY: 'There are 2 dots.' 'There is 1 dot.'"),
        dict(prompt="Match the numbers to the dot plates.", svg=stack(side(P("2up", 150), P(3, 150), P(1, 150), gap=50), numcards([3, 1, 2], w=80, h=96, fs=64, gap=110), gap=40),
             a="2 dots to 2, 3 dots to 3, 1 dot to 1",
             notes="Children take turns: hold a numeral card next to the plate it matches. ASK: 'How do you know?' "
                   "Student: 'There are 3 dots. I can see 3.'"),
        dict(prompt="Find a partner with the same number of dots.", svg=side(P("3L", 150), P(2, 150), P("3line", 150), P("2slant", 150), gap=30),
             a="3 and 3 are partners; 2 and 2 are partners",
             notes="Give each child a dot plate. Children walk, look and find someone with the same number of dots. "
                   "Partners say: 'We have 3 dots. They look different. It is still 3.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the plates with 2 dots.", svg=side(P(2, 120), P(3, 120), P("2up", 120), P(1, 120), gap=26),
             a="the first and third plates (2 dots)"),
        dict(stars=1, prompt="Look at the dots. Circle the number.", svg=stack(P("3diag", 140), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20), gap=24),
             a="3"),
        dict(stars=2, wide=True, prompt="Circle the plates with 3 dots.", svg=side(P("3line", 120), P(2, 120), P("3L", 120), P("2slant", 120), gap=26),
             a="the first and third plates (3 dots)"),
        dict(stars=3, prompt="Draw the same number of dots.", svg=side(P(3, 140), _arrow(), A.plate([], s=140), gap=30),
             a="3 dots drawn on the empty plate"),
    ],
    exit=[
        # picture fixes (4 Dec): number cards to circle (as in Extra 1); showing it on fingers stays in the teacher note
        dict(wide=True, prompt="Look at the dots. Circle how many.", svg=side(P("3up", 220), numcards([1, 2, 3], w=80, h=96, fs=60, gap=30), gap=60), work="",
             a="3 (the last card), seen without counting each dot. Then shows 3 fingers"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 3 · Step 2 · Subitize 1, 2 and 3"
L["guide_url"] = "https://drive.google.com/file/d/1_0CLjoNKA307qucVvuXIVZHQL9umQ9aK/view"
L["guide"] = guide(
    one_line="Children see 1, 2 or 3 in one look, without counting, and say: “There are ___ dots. I can see ___ without counting.”",
    dnm="flash the plate, then hide it, so children look and do not count.",
    model="Paper dot plates: 1, 2 and 3 dots in different arrangements; children answer with fingers.",
    avoid="Numbers past 3. Counting each dot. Only showing 3 as a dice pattern.",
    rotate="matching, capacity",
    check=["Count 3 stars, circle 3 and show 3 fingers.", "Find the numeral 2."],
    gate="if a child cannot say or show 1, 2 and 3 on fingers, chant 1, 2, 3 with fingers before the lesson.",
    words=["<b>subitize</b> = see how many without counting", "<b>dot plate</b> = a plate with dots on it", "<b>same</b> = the same number"],
    tw=["“How many dots? Just look.”", "“Show me on your fingers.”", "“How do you know?”"],
    routine="Flash the plate, hide it, children show fingers, reveal and check, say the stem.",
    ido_route=["Flash 2: show 2 fingers.", "Flash 3 (a triangle), then 1."],
    ido_watch=["<b>Counts each dot:</b> flash faster and hide the plate: “Just look.”"],
    wedo="3 in a line and on a slant, 2 and 1, match numerals to plates, then find a partner with the same number of dots.",
    wedo_watch=["<b>Thinks 3 only looks like a dice:</b> show 3 in a line, a triangle, spread out: “Still 3.”"],
    youdo="Read each prompt aloud. Children look quickly, then circle. Real dot plates on the tables to check. Check every child's first ★ problem.",
    skip="Protect: circle the plates with 2 dots. Leave the drawing (★★★) until 1, 2 and 3 are seen at once.",
    exit_items=["On paper: the child circles 3 for the plate of 3 dots. Then flash a plate of 3 (a triangle): “How many?” Child says 3 and shows 3 fingers.", "Show 2 dots in 2 new places. “Is it the same number? How many?” (yes, 2)"],
    showcall="Show 2 plates with 3 dots in different places. “Are they the same? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“There is 1 dot.” “There are ___ dots.” “I can see ___ without counting.”",
    support="Start with 1 and 2 only. Add 3 when 1 and 2 are quick.",
    resources="WRM Reception Autumn Block 3 Step 2 slides and adult-led ideas (dot plates, a track game with a 1 to 3 dice, objects under bowls). "
              "Get ready: paper plates with 1, 2 and 3 dots in different places, a 1 to 3 dice, small bowls and counters.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will see how many dots without counting.",
                       point="I can see how many. I do not need to count.",
                       ell="Pre-teach 3 words: subitize (point to your eyes: see it), dot plate (hold one up), same (2 hands together).",
                       student="“There are ___ dots.” Rehearse: choral, partner, on your own.",
                       tier2="Start with 1 and 2. Let children show fingers before they say the number.")
D = lambda n: [{"k": "dotcards", "n": n}, {"k": "fingers", "n": n}]
attach(L, {
    "prereq": [
        _gd(intro="Here are some stars. Count them. Circle how many.", steps=["Count the stars: 1, 2, 3.", "Circle 3.", "Show 3 fingers. Say: “3.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}, {"k": "fingers", "n": 3}], point="Say 1, 2, 3 and show it on fingers: one finger for each star.",
            ell="Count with fingers: 1, 2, 3.", tier2="Touch each star as you count.", watch="Showing 2 fingers. Response: “Count again with me.”"),
        _gd(intro="Here are some numbers. Find 2.", steps=["Point to each card: 1, 2, 3.", "Find 2.", "Circle 2."],
            tools=[{"k": "numcards", "from": 1, "to": 3}], point="The numeral 2 tells how many: as many as 2 fingers.", ell="Say each number as you point.",
            tier2="Trace the 2 with a finger.", watch="Circling 3. Response: “Say them with me: 1, 2 ... stop. Which is 2?”",
            stuck="Gate: if a child cannot say or show 1, 2, 3, chant with fingers before the lesson."),
    ],
    "ido": [
        _gd(intro="Look at the plate. How many dots?", steps=["Flash the plate. Hide it.", "Children show fingers.", "Show it again: 2.", "Say: “There are 2 dots.”"],
            tools=D(2), point="2 dots make a shape we know, so we just see 2.", say="“How many dots? Just look.”", student="“There are 2 dots.”",
            ell="Point to your eyes: “Look.” Then show fingers.", tier2="Show the plate a little longer at first.",
            watch="Counting 1, 2 aloud. Response: “Just look. How many?”"),
        _gd(intro="Look at the plate. How many dots?", steps=["Flash the plate of 3. Hide it.", "Children show fingers.", "Show it again: 3.", "Say: “I can see 3 without counting.”"],
            tools=D(3), point="3 dots often make a triangle shape, so we just see 3.", say="“How many dots? Show me.”", student="“There are 3 dots.”",
            ell="Frame: “I can see ___.”", tier2="Show 3 counters in a triangle to copy.",
            watch="Saying 2 quickly. Response: “Look again. Show it on your fingers to check.”"),
    ],
    "wedo": [
        _gd(intro="Look at 2 plates. How many dots on each?", steps=["Flash the first plate: 3.", "Flash the second plate: 3.", "Say: “3 can look different. It is still 3.”"],
            tools=D(3), point="3 can look different: a line or a triangle. Count to check: still 3.", say="“Is it still 3? How do you know?”", student="“It is still 3.”",
            ell="Hold up 3 fingers for each plate.", tier2="Move 3 counters into a line, then a slant.",
            watch="Thinking a line is a new number. Response: “Count it to check: 3. Still 3.”"),
        _gd(intro="Look at the plates. How many dots?", steps=["Flash the first plate: 2.", "Flash the second plate: 1.", "Show fingers each time."],
            tools=D(2), point="See 1 and 2 at once: 2 small groups we know make 3.", say="“How many? Show me.”", student="“There are 2 dots.” “There is 1 dot.”",
            ell="For 1, say “There is 1 dot.”", tier2="Use real counters on a plate.",
            watch="Guessing a number. Response: “Look again. Show me on your fingers.”"),
        _gd(intro="Match the numbers to the dot plates.", steps=["Look at a plate.", "Say how many.", "Find the number card.", "Put it under the plate."],
            tools=[{"k": "numcards", "from": 1, "to": 3}, {"k": "dotcards", "n": 3}], point="See how many dots, then find the numeral that tells that many.", say="“How do you know?”",
            student="“There are 3 dots. I can see 3.”", ell="Point to the numeral and say it.", tier2="Match 1 and 2 first.",
            watch="Matching by position. Response: “How many dots? Find that number.”"),
        _gd(intro="Find a partner with the same number of dots.", steps=["Look at your plate.", "Say how many.", "Find a plate with the same number."],
            tools=D(3), point="Not the same picture, but the same number. Look at how many.", say="“Is it the same number?”", student="“We have 3 dots. It is still 3.”",
            ell="Partners say the frame together.", tier2="Walk with the child and compare 2 plates.",
            watch="Looking for the same picture. Response: “Not the same picture. The same number.”"),
    ],
    "youdo": [
        _gd(intro="Look at the plates. Which ones have 2 dots?", steps=["Look at each plate.", "Say how many.", "Circle the plates with 2."],
            tools=D(2), point="2 can look different. Look at how many, not where the dots are.", ell="Frame: “There are 2 dots.”", tier2="Cover the other plates; show one at a time.",
            tell="“Look. Do not count.”", watch="Circling only one plate. Response: “Look again. Find another 2.”"),
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the dots.", "Say how many: 3.", "Circle 3."],
            tools=D(3), point="See 3, then find the numeral that tells 3.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot to check.",
            tell="“Just look. Then circle the number.”", watch="Circling 2. Response: “Look again. Show me on your fingers.”"),
        _gd(intro="Look at the plates. Which ones have 3 dots?", steps=["Look at each plate.", "Say how many.", "Circle the plates with 3."],
            tools=D(3), point="★★ 3 can look different: a line, a triangle, an L. Each has 3.", ell="Frame: “There are 3 dots.”", tier2="Check with counters.",
            tell="“3 can look different.”", watch="Missing the 3 in an L shape. Response: “Look at this one. How many?”"),
        _gd(intro="Look at the plate. Draw the same number of dots.", steps=["Look: 3 dots.", "Draw 3 dots on the empty plate.", "Check: still 3."],
            tools=D(3), point="★★★ Make 3 a new way. The dots can move; it is still 3.", ell="Frame: “I drew 3 dots.”", tier2="Put 3 counters on the plate first.",
            tell="“Your dots can go anywhere.”", watch="Drawing 4 dots. Response: “Look again. How many on my plate?”",
            reveals="Shows 3 in a new arrangement. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the plate.", "Child says how many.", "Child circles 3.", "Then: child shows 3 fingers."],
            tools=D(3), point="See 3 without counting.", reveals="Says 3 at once and shows 3 fingers. Note who counts each dot.",
            ell="Frame: “There are 3 dots.”", tier2="Allow a second look.",
            watch="Counting each dot. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("hat", "red", ["yellow", "blue"], 1), _E[1], w.big("dog", when="last week"), _E[0]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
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


_F = lambda n, lay=None: dict({"k": "dotcards", "n": n, "flash": 2}, **({"layout": lay} if lay else {}))
_FG = lambda n: {"k": "fingers", "n": n}
_add26(L, {
    "prereq": [
        _S(["Put 3 real stars (or counters) in a line.", "Touch and count: 1, 2, 3.", "Lift 1 finger for each star."], ["Put a counter on each star.", "Show the same fingers: 3."],
           "“1 finger for each star: 3.”", [{"k": "counters", "n": 3, "color": "yellow"}, _FG(3)]),
        _S(["Hold up 2 fingers.", "Find the card that says 2."], ["Point to each card and say its name.", "Circle 2."],
           "“This numeral is 2. It means 2 things.”", [{"k": "numcards", "from": 1, "to": 3}, _FG(2)]),
    ],
    "ido": [
        _S(["Put 2 counters on a paper plate.", "Cover it, show it for 2 seconds.", "Show 2 fingers."], ["Flash the 2 dot card.", "See 2 without counting."],
           "“I did not count. I can see 2.”", [_F(2), _FG(2)]),
        _S(["Put 3 counters on a plate in a triangle.", "Flash it for 2 seconds.", "Show 3 fingers."], ["Flash the 3 dot card: a triangle.", "Say 3 straight away."],
           "“3 makes a triangle. I see 3.”", [_F(3), _FG(3)]),
    ],
    "wedo": [
        _S(["Put 3 counters in a line, then move them onto a slant.", "Ask: “Did any go away? Still 3?”"], ["Flash 3 in a line, then 3 on a slant.", "Show 3 fingers each time."],
           "“3 can look different. It is still 3.”", [_F(3, "line"), _F(3, "scatter")]),
        _S(["Flash a plate of 2 counters, then a plate of 1.", "Show fingers after each one."], ["Flash the 2 card, then the 1 card.", "Show 2 fingers, then 1."],
           "“There are 2 dots. There is 1 dot.”", [_F(2), _F(1)]),
        _S(["Put plates of 2, 3 and 1 counters on the table.", "Put the 1, 2, 3 cards beside the plate that matches."], ["Look at a plate. Say how many.", "Point to the same numeral."],
           "“I see 3 dots, so it matches 3.”", [{"k": "numcards", "from": 1, "to": 3}, _F(3), _F(2), _F(1)]),
        _S(["Give each child a plate with 2 or 3 counters.", "Walk and find a plate with the same number."], ["Look at 2 plates side by side.", "Say how many on each: same?"],
           "“They look different. It is still 3.”", [_F(3, "line"), _F(3)]),
    ],
    "youdo": [
        _S(["Put plates of 2, 3, 2 and 1 counters in a row.", "Look at each one: is it 2?"], ["Point to each plate.", "Circle the ones you see as 2."],
           "“2 dots side by side or up and down: still 2.”", [_F(2), _F(2, "line")]),
        _S(["Put 3 counters on a slant on a plate.", "Look for 2 seconds. Show fingers."], ["Look at the plate.", "Circle the card that matches your fingers."],
           "“3 on a slant is still 3.”", [_F(3, "line"), {"k": "numcards", "from": 1, "to": 3}]),
        _S(["Put plates of 3 (line), 2, 3 (corner) and 2 counters in a row.", "Look at each one: is it 3?"], ["Point to each plate.", "Circle the ones you see as 3."],
           "“3 can be a line or a corner shape. It is still 3.”", [_F(3, "line"), _F(3)]),
        _S(["Copy the plate: put 3 counters on an empty plate.", "Draw a dot where each counter is."], ["Look at the first plate: 3.", "Draw 3 dots on the empty plate."],
           "“Same number: 3 here, 3 there.”", [_F(3), {"k": "counters", "n": 3, "color": "red"}]),
    ],
    "exit": [
        _S(["Put 3 counters up and down on a plate.", "Flash it. Show fingers."], ["Flash the 3 line card.", "Show 3 fingers."],
           "“3 in a line: I see 3.”", [_F(3, "line"), _FG(3)]),
    ],
})

_CUPS = {"k": "jug", "scale": False, "jugs": [0.9, 0, 0.5]}
L["warm4_guides"] = [
    _gd26(intro="In this box we find the red hat.", steps=["Look at the 3 hats.", "Find the red one.", "Circle it."],
          point="Color is one way things are different: only 1 hat is red.", ell="Frame: “This hat is red.”", tier2="Hold a red crayon to match.",
          watch="Circling the yellow hat. Response: “Is it red like an apple?”", tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}],
          support=_S(["Put a yellow, a red and a blue cube on the table.", "Hold a red crayon next to each one."], ["Point to each hat. Say its color.", "Circle the red one."],
                     "“Same color as an apple: red.”", [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}])),
    _gd26(intro="In this box we find the empty cup.", steps=["Look at the 3 cups.", "Find the one with no water.", "Circle it."],
          point="Empty means nothing inside.", ell="Frame: “This cup is empty.”", tier2="Show a real empty cup and a full cup.",
          watch="Circling the half-full cup. Response: “Is there any water in it?”", tools=[_CUPS],
          support=_S(["Pour water into 2 real cups. Leave 1 with none.", "Tip each cup: does water come out?"], ["Point to each cup.", "Circle the one with no water."],
                     "“No water at all: empty.”", [_CUPS])),
    _gd26(intro="In this box we find the big dog.", steps=["Look at the 2 dogs.", "Which one takes up more space?", "Circle the big dog."],
          point="Big means it takes up more space.", ell="Frame: “This dog is big.” Open arms wide for big.", tier2="Hold a big and a small real teddy.",
          watch="Circling the small dog. Response: “Show me big with your arms.”", tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "teddy", "n": 1, "size": "small"}]}],
          support=_S(["Put a big teddy and a small teddy side by side.", "Which one takes up more space?"], ["Point to each dog.", "Circle the bigger one."],
                     "“Big takes up more space.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1}, {"kind": "teddy", "n": 1, "size": "small"}]}])),
    _gd26(intro="In this box we find the 2 that match.", steps=["Look at the 3 pictures.", "Find 2 that are the same.", "Circle the 2 fish."],
          point="A match is the same: same animal, same look.", ell="Frame: “These 2 are the same.”", tier2="Lay picture cards on top of each other.",
          watch="Circling the duck. Response: “Is the duck the same as a fish?”", tools=[{"k": "objects", "items": [{"kind": "fish", "n": 2, "color": "orange"}]}],
          support=_S(["Put 2 toy fish and 1 toy duck on the table.", "Hold one up to each other one: same?"], ["Point to the first fish.", "Find the one that looks the same."],
                     "“Same animal, same look: a match.”", [{"k": "objects", "items": [{"kind": "fish", "n": 2, "color": "orange"}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Subitise 1, 2 and 3: flashdots (planned: a quick look, then hide), dot cards (built: the
# plates, flash, a new pattern) and fingers to show it; number cards to match.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
FD, DC, FG = bt.FD, bt.DC, bt.FG
Q = lambda n, style="random", layout="dice": [FD(n, style), DC(n, layout), FG(n)]
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["red"], ["yellow hat", "red hat", "blue hat"])], [o("warm", 1), bt.JG(1, 0)],
             [o("warm", 2), bt.OBS(("ball", 1), ("ball", 1, None, "small"))], [o("warm", 3), bt.ML(1, 1, "fish")]],
    "prereq": [[bt.CM(3, "star", "line"), FG(3), bt.CT(3)], [bt.NC(1, 3), bt.NW(2), DC(2)]],
    "ido": [Q(2), Q(3)],
    "wedo": [[FD(3, "random"), DC(3, "dice"), DC(3, "line")], [FD(2, "random"), DC(2), DC(1)], [bt.NC(1, 3), DC(3), bt.ML(3, 3, "dot", "numeral")], [DC(3), DC(2), bt.ML(3, 3, "dot")]],
    "youdo": [[DC(2, "line"), DC(2, "scatter"), FD(2, "random")], [FD(3, "dice"), DC(3), bt.NC(1, 3)], [DC(3, "line"), DC(3, "scatter"), FD(3, "random")], [DC(3), FG(3), bt.CT(3)]],
    "exit": [Q(3)],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (o("warm", 1), o("warm", 1)), (o("warm", 2), o("warm", 2)), (o("warm", 3), bt.ML(1, 1, "fish"))],
    "prereq": [(FG(3), bt.CM(3, "star", "line")), (bt.NW(2), bt.NC(1, 3))],
    "ido": [(FG(2), DC(2)), (FG(3), DC(3))],
    "wedo": [(FG(3), DC(3)), (FG(2), DC(2)), (bt.NC(1, 3), DC(3)), (FG(3), DC(3))],
    "youdo": [(FG(2), DC(2, "line")), (FG(3), DC(3)), (FG(3), DC(3, "line")), (bt.CT(3), DC(3))],
    "exit": [(FG(3), DC(3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the red hat.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the red hat (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the empty cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0, 0.5]}),
        dict(mode='point', prompt='Point to the big dog.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the big dog (on the left)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1}, {'kind': 'teddy', 'n': 1, 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the 2 that match.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the 2 fish (first and last)', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 2, 'color': 'orange'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (shows 3 fingers)', tool={'k': 'countmat', 'n': 3, 'kind': 'star', 'layout': 'line'}),
        dict(mode='point', prompt='Point to 2.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the 2 (middle card)', tool={'k': 'numcards', 'from': 1, 'to': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “There are 2 dots.”', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “There are 3 dots.”', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 and 3. Both plates show 3.', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2, then 1', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['2 dots', '2'], ['3 dots', '3'], ['1 dot', '1']], correct_when='Moves or points each one to its match: 2 dots to 2; 3 dots to 3; 1 dot to 1', tool={'k': 'numcards', 'from': 1, 'to': 3}),
        dict(mode='point', prompt='Point to a partner with the same number of dots.', correct_when='Points to 3 and 3 are partners; 2 and 2 are partners', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the plates with 2 dots.', choices=[1, 2, 3, 4], answer=1, answers=[1, 3], at=[1, 3], correct_when='Points to the first and third plates (2 dots)', tool={'k': 'dotcards', 'n': 2, 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the plates with 3 dots.', choices=[1, 2, 3, 4], answer=1, answers=[1, 3], at=[1, 3], correct_when='Points to the first and third plates (3 dots)', tool={'k': 'dotcards', 'n': 3, 'layout': 'line'}),
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 3 dots drawn on the empty plate', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3, shows 3 fingers without counting each dot', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type): the first plate is done (1 dot, 1 finger); children show the second plate
add_problem(L, "wedo", dict(prompt="Look at the dots. Show how many on your fingers.", svg=side(A.frame(side(P(1, 170), hand(1, s=140), gap=24), pad=10), P(3, 190), gap=80),
                            a="3. “There are 3 dots.”",
                            notes="Partly worked: the first plate is done: 1 dot, 1 finger. Flash the second plate for 2 seconds. Children show 3 fingers and say the stem."),
            dict(intro="In this problem we finish the last step.", point="The first plate is done: 1 dot, 1 finger. We look at the next plate and just know: 3.",
                 steps=["Point to the first plate and hand: “1 dot. 1 finger.”", "Flash the second plate for 2 seconds.", "Children show 3 fingers. All say: “There are 3 dots.”"],
                 say="“This one is done: 1. Look at the next plate. Do not count. How many?”", student="“There are 3 dots.”",
                 ell="Frame: “There are ___ dots.”", tier2="Flash a real plate with 3 counters in a triangle.",
                 watch="Counting each dot aloud. Response: “Just look. What shape do the dots make?”",
                 stuck="Reteach the prerequisite: show 1, 2 and 3 on fingers. Hold up fingers and say the number together.", tools=[_F(3), _FG(3)]),
            dict(concrete=["Put 3 counters on a plate in a triangle.", "Show it for 2 seconds. Hide it.", "Show 3 fingers."], visual=["Point to the first plate and hand: 1 and 1.", "Look at the next plate: a triangle of 3."],
                 say="“3 dots make a triangle. I just know: 3.”", tools=[_F(3), _FG(3)]),
            best=Q(3), tools=(FG(3), DC(3)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3,
                          correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice'}),
            at=0)

# decision 7: 3 ★ problems of one type in a row (look at the dots, circle the number): the 3, then a new 2 and a new 1
move(L, "youdo", 1, 0)


def _look_circle(k, n, at, wide=False):
    pic, cards_ = P(k, 140), numcards([1, 2, 3], w=70, h=80, fs=56, gap=20)
    add_problem(L, "youdo", dict(stars=1, wide=wide, prompt="Look at the dots. Circle the number.",
                                 svg=side(pic, cards_, gap=60) if wide else stack(pic, cards_, gap=24), a=str(n)),
                dict(intro=f"In this problem we see {n} without counting.", steps=["Look at the dots.", f"Say how many: {n}.", f"Circle {n}."],
                     point=f"★ Just look: {n} dot{'s' if n > 1 else ''}. We know small groups without counting.", ell=f"Frame: “There {'are' if n > 1 else 'is'} {n} dot{'s' if n > 1 else ''}.”",
                     tier2="Cover the plate, show it for 2 seconds, then let the child check.", tell="“Look. Do not count.”",
                     watch="Touching each dot to count. Response: “Just look. How many?”",
                     stuck="Reteach the prerequisite: show 1, 2 and 3 on fingers. Match fingers to the dots.", tools=[_F(n), _FG(n)]),
                dict(concrete=[f"Put {n} counter{'s' if n > 1 else ''} on a plate.", "Show it for 2 seconds.", f"Show {n} finger{'s' if n > 1 else ''}. Find the card."],
                     visual=["Look at the dots.", f"Circle {n}."], say=f"“I can see {n}. I did not count.”", tools=[_F(n), _FG(n)]),
                best=[FD(n, "dice"), DC(n), bt.NC(1, 3)], tools=(FG(n), DC(n)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[1, 2, 3], answer=n,
                              correct_when=f'Points to or taps {n}', tool={'k': 'dotcards', 'n': n}),
                at=at)


_look_circle("2up", 2, 1)
_look_circle(1, 1, 2, wide=True)
_S = "Reteach the prerequisite: show 1, 2 and 3 on fingers. Flash 1, 2 and 3 fingers and say the number together."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: touch and count to 3. Move each star or counter as you count it."), (None, None)],
    "ido": [(None, _S), (None, _S)],
    "wedo": [(None, None), (None, _S), (None, _S), (None, "Reteach the prerequisite: the numerals 1, 2 and 3. Match each card to that many fingers."), (None, _S)],
    "youdo": [(None, _S), (None, None), (None, None), (None, _S), (None, _S), (None, "Reteach the prerequisite: make 3 with counters on a plate, then draw the same.")],
    "exit": [("“Look. How many dots? Show me.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Look at the dots. Circle the number." problems
