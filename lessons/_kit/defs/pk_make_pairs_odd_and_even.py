"""PK4 · Make pairs-odd and even (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 6: the teaching slides (how many children in all? get into
pairs on a floor ten frame: 6 is even because everyone has a partner, 7 is odd because there are 3 pairs and one left
over, 8 is even because we have made 4 pairs; your turn: chalk a big ten frame on the floor, groups of children get
into pairs), the step page and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import side, stack, numcards, line_of, one, INK
from defs._w07_k import _w, _place, _size
from defs._k_addition import RED, BLU, GRN, ORG
from defs._pk_b4 import V, W, F, attach, tenframe, pairs_row, sock, sock_rows, hands, vessel, scene_pairs, PAPER

_F = 'font-family="Andika, sans-serif"'


def _socks(cols, s=70, gap=30):
    """single socks in a row (to find the 2 that match)."""
    body = "".join(sock(4 + s / 2 + i * (s + gap), 4 + s / 2, s / 2, c) for i, c in enumerate(cols))
    return svg._svg(8 + len(cols) * (s + gap) - gap, s + 8, body)


def _word(word, n, w=150, h=110):
    """a word card with a small picture: even (2 pairs, nobody left) or odd (a pair and one left over)."""
    body = f'<rect x="4" y="4" width="{w}" height="{h}" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>'
    body += f'<text x="{4+w/2}" y="44" {_F} font-size="34" font-weight="700" text-anchor="middle">{word}</text>'
    xs = [4 + w / 2 - 30, 4 + w / 2 - 10, 4 + w / 2 + 14, 4 + w / 2 + 34][:n]
    for i, x in enumerate(xs):
        body += f'<circle cx="{x}" cy="{h-22}" r="8" fill="{RED}"/>'
    if n >= 2: body += f'<rect x="{xs[0]-14}" y="{h-36}" width="{xs[1]-xs[0]+28}" height="28" rx="14" fill="none" stroke="{BLU}" stroke-width="2.4"/>'
    if n >= 4: body += f'<rect x="{xs[2]-14}" y="{h-36}" width="{xs[3]-xs[2]+28}" height="28" rx="14" fill="none" stroke="{BLU}" stroke-width="2.4"/>'
    return svg._svg(w + 8, h + 8, body)


def _oe(gap=30):
    return side(_word("even", 4), _word("odd", 3), gap=gap)


L = dict(
    id="PK_Make_pairs_odd_and_even", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack"],
    grade="PK4",
    title="Make pairs-odd and even",
    ican="I can make pairs and find odd and even.",
    ccss="",
    wrm="WRM Reception · Spring Block 3 · Step 6",
    warm_domains=["Number", "Number", "Capacity", "Size"],
    warm=[],
    prereq=[
        dict(q=f'Count the children. How many?{V(line_of("child", 6, s=56, gap=16))}', a="6", slide="Count the children. How many?"),
        dict(q=f'Circle the 2 socks that match.{V(_socks([RED, BLU, RED], s=74, gap=40))}', a="the 2 red socks (first and last)", slide="Circle the 2 socks that match."),
    ],
    intro=dict(
        vocab=[("pair", "two together"), ("even", "everyone has a partner"), ("odd", "one is left over")],
        svg=side(tenframe(6, "child", s=60, order="pair"), tenframe(7, "child", s=60, order="pair"), gap=50),
        rule="Make pairs. None left over: even. One left over: odd.",
        stem="___ is even. Everyone has a partner.",
    ),
    ido=[
        dict(prompt="6 children. Make pairs.", svg=tenframe(6, "child", s=100, order="pair"), a="3 pairs. “6 is even. Everyone has a partner.”",
             notes="Six children stand on a big floor ten frame. SAY: 'Get into pairs: 2 in each column.' Count the pairs: 3. "
                   "ASK: 'Does everyone have a partner?' (Yes) SAY: '6 is an even number. Everyone has a partner.'"),
        dict(prompt="7 children. Make pairs.", svg=tenframe(7, "child", s=100, order="pair"), a="3 pairs and 1 left over. “7 is odd. One is left over.”",
             notes="One more child joins: 7. Make pairs again. ASK: 'Does everyone have a partner?' Point to the child alone. "
                   "SAY: '7 is an odd number. One is left over.'"),
    ],
    wedo=[
        dict(prompt="8 children. Make pairs.", svg=tenframe(8, "child", s=96, order="pair"), a="4 pairs. “8 is even. Everyone has a partner.”",
             notes="One more child joins: 8. The class counts the pairs: 4. ASK: 'Is anyone left over?' (No) All say: '8 is even. Everyone has a partner.'"),
        dict(prompt="5 socks. Odd or even?", svg=pairs_row(5, "sock", s=80), a="2 pairs and 1 left over: 5 is odd",
             notes="Put real socks on the line, in pairs. ASK: 'Does every sock have a partner?' Point to the lonely sock. SAY: '5 is odd. One is left over.'"),
        dict(prompt="6 shoes. Odd or even?", svg=pairs_row(6, "shoe", s=80), a="3 pairs: 6 is even",
             notes="Children bring their shoes in pairs. Count the pairs: 3. ASK: 'Is one left over?' (No) All say: '6 is even. Everyone has a partner.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a loop around each pair.", svg=_w(sock_rows([[[RED, RED], [BLU, BLU]], [[GRN, GRN]]], s=70, loops=False)), a="3 loops, each around 2 socks of one color"),
        dict(stars=1, prompt="Circle the sock with no partner.", svg=_w(sock_rows([[[RED, RED], [BLU, BLU]], [[GRN]]], s=70)), a="the green sock (it has no partner)"),
        dict(stars=2, prompt="Make pairs. Odd or even? Circle it.", svg=_w(stack(tenframe(7, "cube", s=50, order="pair"), _oe(), gap=24)), a="odd (3 pairs and 1 left over)"),
        dict(stars=3, prompt="Join the apples in pairs. Odd or even? Circle it.", svg=_w(stack(scene_pairs("apple", 8, s=52, per=4, gap=30), _oe(), gap=24)),
             a="4 pairs: even"),
    ],
    exit=[
        dict(wide=True, prompt="Make pairs. Circle odd or even.", svg=side(tenframe(6, "cube", s=70, order="pair"), _oe(), gap=60), work="",
             a="even (6: 3 pairs, everyone has a partner). Then, with real cubes: add 1 more: 7 is odd (one left over)"),
    ],
)
L["warm4"] = [
    W("Count the fingers.", hands(6, s=110), "6", "Count the fingers.", "Number", "fluency"),
    W("Count the counters. Circle the number.", stack(tenframe(7, s=40), numcards([6, 7, 8], w=50, h=58, fs=40, gap=14, write=False), gap=14),
      "7", "Count the counters. Circle the number.", "Number", "last week"),
    W("Circle the one that holds <b>less</b>.", side(F(vessel("mug", 0, s=1.0)), F(vessel("bucket", 0, s=1.0)), gap=30, valign="bottom"),
      "the mug", "Circle the one that holds less.", "Capacity", "last month"),
    W("Circle the <b>big</b> teddy.", side(F(one("teddy", 60)), F(one("teddy", 120)), gap=30, valign="bottom"),
      "the teddy on the right", "Circle the big teddy.", "Size", "last term"),
]
L["student_intro"] = "In this lesson we will make pairs and find odd and even."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 6), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 6 · Make pairs-odd and even"
L["guide_url"] = "https://drive.google.com/file/d/1arXjmGoY1mLS42z492GDllW-fiJw2cLG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A pair is 2. A number is even when everyone has a partner, and odd when one is left over: “6 is even. Everyone has a partner.”</p>
<div class="dnm"><b>Do not miss:</b> always make the pairs and look for one left over. Do not decide by how big it looks.</div>
<h4>Key model</h4><p>A big floor ten frame: children stand in pairs, 2 in each column.</p>
<h4>Avoid</h4><p>Written rules (“ends in 0, 2, 4”), doubles, sharing.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: fingers (fluency), ten frames (last week), capacity (last month), size (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 6 children.</li><li>Find 2 things that match.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 6 to 8 reliably, stay on counting first. Pairing needs a secure count of the whole.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pair</b> = two together</li><li><b>even</b> = everyone has a partner</li><li><b>odd</b> = one is left over</li></ul>
<h4>Teacher words</h4><ul><li>“Get into pairs.”</li><li>“Does everyone have a partner?”</li><li>“Is it odd or even? How do you know?”</li></ul>
<h4>Routine</h4><p>Count the whole, make pairs, look for one left over, say odd or even.</p>
<h4>Resources</h4><p>Chalk or tape for a big floor ten frame, socks and shoes, cubes, a ten frame for each pair of children.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6 children make 3 pairs: even.</li><li>1 more child: 7, one left over: odd.</li></ol>
<h4>Watch for</h4><ul><li><b>Misses the one left over:</b> “Count the pairs. Who is left?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: 2 pairs of socks are looped; children loop the last pair, find the sock left over and circle odd. Then 8 children (even), 5 socks (odd), 6 shoes (even).</p>
<h4>Watch for</h4><ul><li><b>Groups of 3:</b> “Groups of 2 only. Move one.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Cubes and a ten frame on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (draw a loop around each pair). Leave the sock with no partner and the odd or even words (Extra Practice) until pairing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, with real cubes)</h4><ul><li>Pair 6 cubes: “6 is even. Everyone has a partner.”</li><li>On paper: loop the pairs and circle <b>even</b>.</li><li>Then with real cubes (not on paper): add 1 more: 7. Pair again: “7 is odd. One is left over.”</li></ul>
<h4>Show call</h4><p>Hold up 2 socks: a pair. Then 3 socks: “Is it a pair? What is left over?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“___ is even. Everyone has a partner.” “___ is odd. One is left over.” “This is a pair because there are 2.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 6 slides and the floor ten frame activity, redrawn. The words odd and even are read by the teacher; the cards show a picture too.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: show fingers; cover the top row and say 5; pour a mug into a bucket; hold a small and a big teddy.")
L["learn_guide"] = _gd(intro="In this lesson we will make pairs and find odd and even.",
                       point="Make pairs. None left over: even. One left over: odd.",
                       ell="Pre-teach 3 words: pair (hold up 2 socks), even (hold hands with a partner), odd (stand alone).",
                       student="“___ is even. Everyone has a partner.” “___ is odd. One is left over.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects to pair up. Point to the empty box on the ten frame.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the children. How many?", steps=["Touch each child.", "Count: 1 to 6.", "Say: “There are 6.”"],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count the whole first, so we know how many we will put in pairs.", say="“How many children?”", ell="Frame: “There are 6 children.”",
            tier2="Put a counter on each child.",
            watch="Missing one. Response: “One touch, one number.”",
            stuck="Gate: if counting to 8 is not secure, count on a ten frame first (Steps 1 and 2)."),
        _gd(intro="In this problem we find 2 socks that match.", steps=["Look at each sock.", "Find 2 the same.", "Circle them."],
            point="Two socks match when they are the same color. That is how we make a pair.", say="“Do these two match? How do you know?”", ell="Frame: “These 2 are the same.”",
            tier2="Play a sock matching game with real socks.",
            watch="Circling the blue sock. Response: “Is it the same color?”"),
    ],
    ido=[
        _gd(intro="In this problem we put 6 children in pairs.", steps=["Count: 6.", "Make pairs: 2 in each column.", "Look: is anyone left over?", "Say: “6 is even.”"],
            tools=[{"k": "tenframe", "count": 6}],
            point="6 makes 3 pairs and nobody is alone. Everyone has a partner, so 6 is even.", say="“Does everyone have a partner?”", student="“6 is even. Everyone has a partner.”",
            ell="Hold hands with a partner: “pair”.", tier2="Children stand on a real floor ten frame.",
            watch="Making a group of 3. Response: “A pair is 2: you and a partner. Who can move to make 2?”"),
        _gd(intro="In this problem we put 7 children in pairs.", steps=["Count: 7.", "Make pairs.", "Find the one left over.", "Say: “7 is odd.”"],
            tools=[{"k": "tenframe", "count": 7}],
            point="7 makes 3 pairs, and 1 child has no partner. One is left over, so 7 is odd.", say="“Who has no partner?”", student="“7 is odd. One is left over.”",
            ell="Stand alone: “left over”.", tier2="Point to the empty box next to the child alone: no partner there, so one is left over.",
            watch="Saying even because there are lots. Response: “Make the pairs. Is one left over?”"),
    ],
    wedo=[
        _gd(intro="In this problem we put 8 children in pairs.", steps=["Count: 8.", "Make pairs: 4.", "Nobody is left over.", "Say: “8 is even.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="8 makes 4 pairs. Every column on the frame is full, so everyone has a partner: even.", say="“Is anyone left over? How do you know?”", student="“8 is even. Everyone has a partner.”",
            ell="Frame: “Everyone has a partner.”", tier2="Count the pairs with a finger: 1, 2, 3, 4.",
            watch="Counting pairs as 8. Response: “8 children, 4 pairs.”"),
        _gd(intro="In this problem we pair 5 socks.", steps=["Find the pairs: 2.", "Find the sock alone.", "Say: “5 is odd.”"],
            tools=[{"k": "counters", "n": 5, "color": "red"}],
            point="2 pairs, and 1 sock has no partner. One is left over, so 5 is odd.", say="“Does every sock have a partner?”", student="“5 is odd. One is left over.”",
            ell="Frame: “One is left over.”", tier2="Pair real socks on a line.",
            watch="Missing the single sock. Response: “Look at the end. Does it have a partner?”"),
        _gd(intro="In this problem we pair 6 shoes.", steps=["Find the pairs: 3.", "Look for one left over: none.", "Say: “6 is even.”"],
            tools=[{"k": "counters", "n": 6, "color": "yellow"}],
            point="3 pairs and no shoe alone. Every shoe has a partner, so 6 is even.", say="“Is one left over? Show me.”", student="“6 is even. Everyone has a partner.”",
            ell="Forced choice: “Odd or even?”", tier2="Use real pairs of shoes.",
            watch="Saying odd. Response: “Find the shoe with no partner. Is there one?”"),
    ],
    youdo=[
        _gd(intro="In this problem we draw a loop around each pair.", steps=["Find 2 socks the same.", "Draw a loop around them.", "Do the next pair."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="A pair is 2 that match. Each loop holds 2 socks of one color.", ell="Frame: “This is a pair.”", tier2="Pair real socks first.",
            tell="“A pair is 2. Put 2 in each loop.”",
            watch="Looping 3 socks. Response: “A pair is 2.”"),
        _gd(intro="In this problem we find the sock with no partner.", steps=["Look at each pair.", "Find the sock alone.", "Circle it."],
            tools=[{"k": "counters", "n": 5, "color": "red"}],
            point="Look at the pairs first. The sock with no partner is the one left over.", ell="Frame: “This sock is left over.”", tier2="Point to each pair first.",
            tell="“Which sock is alone?”",
            watch="Circling a pair. Response: “Do these 2 have a partner? Look for the one alone.”"),
        _gd(intro="In this problem we make pairs with 7 cubes.", steps=["Look at each column: a pair.", "Find the cube alone.", "Circle odd."],
            tools=[{"k": "tenframe", "count": 7}],
            point="★★ 3 pairs and 1 cube with no partner. One is left over, so 7 is odd.", ell="Frame: “7 is odd. One is left over.”", tier2="Build 7 on a real ten frame in pairs.",
            tell="“Is one left over? How do you know?”",
            watch="Circling even. Response: “Find the cube with no partner.”"),
        _gd(intro="In this problem we join the apples in pairs.", steps=["Draw a line to join 2 apples.", "Do it again until none are left.", "None left over: circle even."],
            tools=[{"k": "counters", "n": 8, "color": "red"}],
            point="★★★ Join the apples 2 at a time. None left over, so 8 is even.", ell="Frame: “8 is even. Everyone has a partner.”", tier2="Put counters on the apples and move them into pairs.",
            tell="“Join 2 at a time.”",
            watch="Joining an apple twice. Response: “Each apple has one partner. Put a counter on it, then move it into a pair.”", reveals="Pairs a scattered group and names even. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we pair 6 cubes, then 7.", steps=["Pair 6 cubes: 3 pairs.", "Circle even: “6 is even.”", "With real cubes: add 1 more and pair again.", "Say: “7 is odd.”"],
            tools=[{"k": "tenframe", "count": 6}],
            point="Pair up and name even; spot the one left over and name odd.", reveals="Says even for 6 and odd for 7, pointing to the one left over.",
            ell="Frame: “___ is odd. One is left over.”", tier2="Allow pointing to the word cards.",
            watch="Naming odd or even without pairing. Note it; do not correct during the exit ticket."),
    ],
)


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


_P = lambda n, col="red": {"k": "counters", "n": n, "color": col, "rows": 2}   # counters in 2 rows: pairs side by side
_TF = lambda n: {"k": "tenframe", "count": n}
_add26(L, {
    "prereq": [
        _S(["Put a counter on each child.", "Move the counters and count: 1 to 6."], ["Touch each child in the picture.", "Say the last number: 6."],
           "“There are 6 children.”", [{"k": "counters", "n": 6, "color": "red"}]),
        _S(["Put out a red, a blue and a red sock.", "Hold each sock next to another one.", "Put the 2 that look the same together."], ["Point to each sock and say its color.", "Circle the 2 red socks."],
           "“These 2 socks match. They are both red.”", [{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "red"}, {"kind": "sock", "n": 1, "color": "blue"}]}]),
    ],
    "ido": [
        _S(["6 children stand up.", "Hold hands with a partner: 3 pairs.", "Is anyone left over? No."], ["Look at the ten frame: 2 in each column.", "Count the pairs: 3."],
           "“Everyone has a partner. 6 is even.”", [_P(6), _TF(6)]),
        _S(["7 children stand up.", "Make pairs: 3 pairs.", "1 child has no partner."], ["Look at the ten frame: 3 full columns.", "Point to the one on its own."],
           "“One is left over. 7 is odd.”", [_P(7), _TF(7)]),
    ],
    "wedo": [
        _S(["8 children make pairs.", "Count the pairs: 4.", "Is anyone left over? No."], ["Look at the ten frame: 2 in each column.", "Count the pairs: 4."],
           "“Everyone has a partner. 8 is even.”", [_P(8), _TF(8)]),
        _S(["Put out 5 real socks.", "Make pairs: 2 pairs.", "1 sock is left over."], ["Draw a loop around each pair.", "Point to the sock with no partner."],
           "“One is left over. 5 is odd.”", [_P(5), {"k": "objects", "items": [{"kind": "sock", "n": 5, "color": "purple"}]}]),
        _S(["Put out 6 real shoes.", "Make pairs: 3 pairs.", "Is one left over? No."], ["Draw a loop around each pair.", "Count the loops: 3."],
           "“Everyone has a partner. 6 is even.”", [_P(6, "yellow")]),
    ],
    "youdo": [
        _S(["Put out 2 red, 2 blue and 2 green socks.", "Put each sock with the one that matches."], ["Find 2 socks of one color.", "Draw a loop around them. Do the next color."],
           "“2 red socks make a pair.”", [{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "red"}, {"kind": "sock", "n": 2, "color": "blue"}, {"kind": "sock", "n": 2, "color": "green"}]}]),
        _S(["Put out 2 red, 2 blue and 1 green sock.", "Make pairs. Which sock is on its own?"], ["Loop the red pair and the blue pair.", "Circle the sock that is left."],
           "“The green sock has no partner.”", [{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "red"}, {"kind": "sock", "n": 2, "color": "blue"}, {"kind": "sock", "n": 1, "color": "green"}]}]),
        _S(["Put 7 cubes in pairs: 2, 2, 2.", "1 cube is left over."], ["Loop each pair in the ten frame.", "Is one left? Circle odd."],
           "“3 pairs and 1 left over. 7 is odd.”", [_P(7), _TF(7)]),
        _S(["Put out 8 apples or counters.", "Join them in pairs: 4 pairs.", "Is one left over? No."], ["Draw a line to join each pair.", "Count the pairs: 4. Circle even."],
           "“Everyone has a partner. 8 is even.”", [_P(8), {"k": "objects", "items": [{"kind": "apple", "n": 8, "color": "red"}]}]),
    ],
    "exit": [
        _S(["Put 6 cubes in pairs: 3 pairs.", "Add 1 more cube. Is one left over now?"], ["Loop the pairs: 6 is even.", "Add 1: one is left over. 7 is odd."],
           "“6 is even. 1 more makes 7. 7 is odd.”", [_P(6), _TF(6)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1 to 6.", "Say: “6.”"],
          point="5 on one hand and 1 more is 6. The last number we say is how many.", ell="Frame: “There are 6 fingers.”", tier2="Show the same fingers on your hands.",
          watch="Counting a finger twice. Response: “One touch, one number.”",
          tools=[{"k": "fingers", "n": 6}],
          support=_S(["Hold up your hands like the picture.", "Touch each finger and count: 1 to 6."], ["Point to each finger in the picture.", "Say: 5 and 1 more, 6."],
                     "“5 and 1 more. 6 fingers.”", [{"k": "fingers", "n": 6}])),
    _gd26(intro="In this box we count the counters.", steps=["Touch each counter.", "Count: 1 to 7.", "Circle 7."],
          point="The last number we say tells how many counters.", ell="Frame: “There are 7 counters.”", tier2="Count real counters in a ten frame.",
          watch="Circling 8. Response: “Touch each one once. What did you say last?”",
          tools=[_TF(7), {"k": "numcards", "from": 6, "to": 8}],
          support=_S(["Put 7 counters in a ten frame.", "Count them: 1 to 7."], ["Point to each counter and count.", "Circle the number you said last."],
                     "“5 and 2 more. 7 counters.”", [_TF(7)])),
    _gd26(intro="In this box we find the one that holds less.", steps=["Look at the mug and the bucket.", "Which one is smaller inside?", "Circle the mug."],
          point="Holds less means less water fits inside. A small mug holds less than a big bucket.", ell="Frame: “The mug holds less.”", tier2="Pour water from a mug into a bucket.",
          watch="Circling the bucket. Response: “Which one can we fill with less water?”",
          tools=[{"k": "jug", "scale": False, "jugs": [1, 1]}],
          support=_S(["Fill a mug with water.", "Pour it into a bucket. Is the bucket full? No.", "The mug holds less."], ["Point to the mug and the bucket.", "Circle the smaller one."],
                     "“The mug holds less than the bucket.”", [{"k": "jug", "scale": False, "jugs": [1, 1]}])),
    _gd26(intro="In this box we find the big teddy.", steps=["Look at the 2 teddies.", "Which one takes up more space?", "Circle the big teddy."],
          point="Big means it takes up more space.", ell="Frame: “This teddy is big.”", tier2="Stand a big and a small teddy side by side.",
          watch="Circling the small teddy. Response: “Which one is bigger? Put your hands around it.”",
          tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}],
          support=_S(["Stand a big and a small teddy side by side.", "Which one is taller and wider?"], ["Point to each teddy.", "Circle the bigger one."],
                     "“This teddy is big. That teddy is small.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Pairs, odd and even: counters in rows of 2 (each row a pair; one left over = odd),
# matchline (planned: pair one with one, the left-over glows) and the ten frame (pairs fill down the columns).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
P = lambda n, color="red": bt.CT(n, rows=2, color=color)
M = lambda n, kind: bt.ML((n + 1) // 2, n // 2, kind)
_sb(L, {
    "warm": [[bt.FG(6), bt.CM(6, "counter", "line"), bt.DC(6)], [bt.TF(7), bt.CM(7, "counter", "line"), o("warm", 1, 1)],
             [bt.JG(1, 0.4), o("warm", 2)], [o("warm", 3), bt.OBS(("ball", 1, None, "small"), ("ball", 1))]],
    "prereq": [[bt.CM(6, "child", "line"), bt.CT(6), bt.TF(6)], [c("prereq", 1), bt.ML(1, 1, "sock")]],
    "ido": [[P(6), M(6, "child"), bt.TF(6)], [P(7), M(7, "child"), bt.TF(7)]],
    "wedo": [[P(8), M(8, "child"), bt.TF(8)], [P(5), M(5, "sock"), bt.DC(5, "domino")], [P(6, "yellow"), M(6, "shoe"), bt.DC(6, "domino")]],
    "youdo": [[P(6), M(6, "sock")], [M(5, "sock"), P(5)], [P(7), M(7, "counter"), bt.TF(7)], [P(8), M(8, "apple"), bt.TF(8)]],
    "exit": [[P(6), P(7), M(7, "counter")]],
})
_sst(L, {
    "warm": [(bt.FG(6), bt.CM(6, "counter", "line")), (bt.TF(7), o("warm", 1, 1)), (o("warm", 2), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(bt.CT(6), bt.CM(6, "child", "line")), (c("prereq", 1), bt.ML(1, 1, "sock"))],
    "ido": [(M(6, "child"), P(6)), (M(7, "child"), P(7))],
    "wedo": [(M(8, "child"), P(8)), (M(5, "sock"), P(5)), (M(6, "shoe"), P(6, "yellow"))],
    "youdo": [(M(6, "sock"), P(6)), (M(5, "sock"), P(5)), (M(7, "counter"), P(7)), (M(8, "apple"), P(8))],
    "exit": [(M(7, "counter"), P(6))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'fingers', 'n': 6}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the one that holds less.', correct_when='Points to the mug', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.4]}),
        dict(mode='point', prompt='Point to the big teddy.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the teddy on the right', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'size': 'small'}, {'kind': 'teddy', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'child', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the 2 socks that match.', choices=['left', 'middle', 'right'], answer='left', answers=['left', 'right'], at=['left', 'right'], correct_when='Points to the 2 red socks (first and last)', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 2, 'color': 'red'}, {'kind': 'sock', 'n': 1, 'color': 'blue'}]}),
    ],
    "ido": [
        dict(mode='build', prompt='Make pairs.', correct_when='Builds it: 3 pairs. “6 is even. Everyone has a partner.”', tool={'k': 'counters', 'n': 6, 'color': 'red', 'rows': 2}),
        dict(mode='build', prompt='Make pairs.', correct_when='Builds it: 3 pairs and 1 left over. “7 is odd. One is left over.”', tool={'k': 'counters', 'n': 7, 'color': 'red', 'rows': 2}),
    ],
    "wedo": [
        dict(mode='build', prompt='Make pairs.', correct_when='Builds it: 4 pairs. “8 is even. Everyone has a partner.”', tool={'k': 'counters', 'n': 8, 'color': 'red', 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 2 pairs and 1 left over: 5 is odd', tool={'k': 'counters', 'n': 5, 'color': 'red', 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 3 pairs: 6 is even', tool={'k': 'counters', 'n': 6, 'color': 'yellow', 'rows': 2}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to each pair.', correct_when='Points to or traces 3 loops, each around 2 socks of one color', tool={'k': 'counters', 'n': 6, 'color': 'red', 'rows': 2}),
        dict(mode='point', prompt='Point to the sock with no partner.', correct_when='Points to the green sock (it has no partner)', tool={'k': 'matchline', 'a': 3, 'b': 2, 'kind_a': 'sock', 'kind_b': 'sock'}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd (3 pairs and 1 left over)', tool={'k': 'counters', 'n': 7, 'color': 'red', 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 4 pairs: even', tool={'k': 'counters', 'n': 8, 'color': 'red', 'rows': 2}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to odd or even.', choices=['odd', 'even'], answer='even', correct_when='Points to or taps even: 6 is even (3 pairs, everyone has a partner)', tool={'k': 'counters', 'n': 6, 'color': 'red', 'rows': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs._pk_b4 import PUR  # noqa: E402


def _pairs_part(n, k, s=80, gap=26, pgap=60, cols=None):
    """like the lesson's pairs_row: n socks set out in pairs, but only the first k pairs already have their loop."""
    cols = cols or [RED, BLU, GRN, ORG, PUR]
    body, x = "", 4
    for p in range((n + 1) // 2):
        m = 2 if 2 * p + 1 < n else 1
        x0 = x
        for j in range(m):
            body += sock(x + s / 2, 14 + s / 2, s / 2, cols[p % len(cols)])
            x += s + (8 if j == 0 else 0)
        if p < k and m == 2:
            body += f'<rect x="{x0-8}" y="2" width="{x-x0-8+16}" height="{s+24}" rx="20" fill="none" stroke="{BLU}" stroke-width="3"/>'
        x += pgap - 8
    return svg._svg(x - pgap + 12, s + 30, body)


_SOX = lambda pairs: {"k": "objects", "items": [{"kind": "sock", "n": 2, "color": c} for c in pairs]}
# decision 7: a partly worked We Do 1 (the I Do type, make pairs: odd or even?): 2 pairs are looped; children loop the last pair, find the one left over, circle odd
add_problem(L, "wedo", dict(prompt="7 socks. Make pairs. Odd or even?", svg=stack(_pairs_part(7, 2, s=74), _oe(), gap=24),
                            a="3 pairs and 1 left over: 7 is odd",
                            notes="Partly worked: 2 pairs are looped. Children loop the last pair (green), see 1 sock left over and circle odd."),
            dict(intro="In this problem we finish the last step.", point="2 pairs are looped. Loop the green pair: 3 pairs. The orange sock has no partner. One is left over: 7 is odd.",
                 steps=["Point to the 2 loops: 2 pairs.", "A child loops the green pair: 3 pairs.", "Point to the orange sock: no partner. Children circle odd."],
                 say="“2 pairs are done. Make the next pair. Does every sock have a partner?”", student="“7 is odd. One is left over.”",
                 ell="Frame: “___ is odd. One is left over.”", tier2="Lay out 7 real socks. Join them 2 at a time.",
                 watch="Circling even (counts the pairs, not the one left over). Response: “Is one sock alone? Then it is odd.”",
                 stuck="Reteach the prerequisite: a pair is 2 that go together. Match 2 red socks, then 2 blue socks.", tools=[_P(7), _TF(7)]),
            _S(["Put out 7 real socks. Make 2 pairs with the class.", "Children make the third pair.", "1 sock is left over: odd."],
               ["Point to the 2 loops.", "Loop the green pair. Point to the orange sock. Circle odd."], "“3 pairs and 1 left over. 7 is odd.”", [_P(7), _TF(7)]),
            best=[P(7), M(7, "sock"), bt.TF(7)], tools=(M(7, "sock"), P(7)),
            nopencil=dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd',
                          correct_when='Shows odd: 3 pairs and 1 left over: 7 is odd', tool={'k': 'counters', 'n': 7, 'color': 'red', 'rows': 2}),
            at=0)


def _loops(rows, cnames, at):
    """a You Do ★ "Draw a loop around each pair." (socks, loops left to draw) with its note, support card, best tools and No writing way."""
    n = sum(len(r) for r in rows)
    add_problem(L, "youdo", dict(stars=1, prompt="Draw a loop around each pair.", svg=sock_rows(rows, s=70, loops=False),
                                 a=f"{n} loops, each around 2 socks of one color"),
                dict(intro="In this problem we loop the pairs.", steps=["Find 2 socks that match.", "Draw a loop around them.", "Do the next pair."],
                     point="★ A pair is 2 that go together: 2 socks of one color.", ell="Frame: “These 2 socks are a pair.”", tier2="Match real socks first.",
                     tell="“A pair is 2. Put 2 in each loop.”", watch="Looping 3 socks. Response: “A pair is 2. Which 2 match?”",
                     stuck="Reteach the prerequisite: a pair is 2 that go together. Match 2 red socks, then 2 blue socks.", tools=[_SOX(cnames)]),
                _S([f"Put out {2 * n} real socks: " + ", ".join(f"2 {c}" for c in cnames) + ".", "Put each sock with the one that matches."],
                   ["Find 2 socks of one color.", "Draw a loop around them. Do the next color."], "“2 socks of one color make a pair.”", [_SOX(cnames)]),
                best=[P(2 * n), M(2 * n, "sock")], tools=(M(2 * n, "sock"), P(2 * n)),
                nopencil=dict(mode='point', prompt='Point to each pair.', correct_when=f'Points to or traces {n} loops, each around 2 socks of one color',
                              tool={'k': 'counters', 'n': 2 * n, 'color': 'red', 'rows': 2}),
                at=at)


# decision 7: 3 ★ problems of one type in a row (draw a loop around each pair): 3 new ones in one row each (2, 3 and 4 pairs);
# the lesson's own 3 pairs in 2 rows (★, taller on the sheet) follows on Extra Practice
_loops([[[BLU, BLU], [RED, RED]]], ["blue", "red"], 0)
_loops([[[ORG, ORG], [GRN, GRN], [BLU, BLU]]], ["orange", "green", "blue"], 1)
_loops([[[GRN, GRN], [ORG, ORG], [RED, RED], [BLU, BLU]]], ["green", "orange", "red", "blue"], 2)
set_stars(L["youdo"][4], 2)          # "Circle the sock with no partner" (the one left over) follows as ★★
_PR = "Reteach the prerequisite: a pair is 2 that go together. Match 2 red socks, then 2 blue socks."
_L1 = "Reteach the prerequisite: make pairs and look for one left over. 4 children hold hands in pairs, then 5."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: same and not the same. Hold up 2 red cubes and a blue cube: “Which 2 are the same?”")],
    "ido": [(None, _L1), (None, _L1)],
    "wedo": [(None, None), (None, _L1), (None, _PR), (None, _PR)],
    "youdo": [(None, None), (None, None), (None, None), (None, _PR), (None, _L1), (None, _L1), (None, _L1)],
    "exit": [("“Make pairs. Is one left over? Odd or even?” Then: “Add 1 more.”", _L1)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Draw a loop around each pair" problems
