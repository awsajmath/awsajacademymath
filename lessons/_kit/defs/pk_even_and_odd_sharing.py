"""PK4 · Even and odd sharing (W34).
Sources: WRM Reception Summer Block 4 (Sharing and grouping) Step 5: the teaching slides (pick a numeral card, count
out that many counters, share them between 2 children: 6 is even, 5 is odd with 1 left over, 8 is even; your turn:
in pairs pick a card, share the counters, sort the card into an odd or even hoop), the step page (notes and guidance,
key questions, sentence stems) and its Guide D teaching guide (exit: 8 counters even, 7 counters odd).
All pictures are redrawn: counters shared onto 2 paper plates."""
from lessons import _gd
from defs._pk_a import side, stack, frame, numcard, numcards, dice, pattern, pos
from defs._w07_k import _w
from defs._pk_b4 import vessel, arrow, thumbs
from defs._pk_b3 import hoops_txt
from defs._pk_b9a import V, W, attach, counters, plate, shared, leftover, eo_card, eo_choice
from defs._k_addition import RED, YEL, BLU

F = lambda s: frame(s, pad=10)
NC = dict(w=70, h=84, fs=56, gap=22, write=False)


def _card_and(n, pic, gap=40):
    """a numeral card beside a picture."""
    return side(numcard(n, w=90, h=110, fs=72), pic, gap=gap)


L = dict(
    id="PK_Even_and_odd_sharing", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "numcards", "tenframe"],
    grade="PK4",
    title="Even and odd sharing",
    ican="I can share between 2 and say if a number is odd or even.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Summer Block 4 · Step 5",
    warm_domains=["Number", "Capacity", "Position", "Pattern"],
    warm=[],
    prereq=[
        dict(q=f'The same? Circle yes or no.{V(stack(side(plate(3, s=38, pw=200, sp=32), plate(3, s=38, pw=200, sp=32), gap=40), side(thumbs(True, 110), thumbs(False, 110), gap=60), gap=24))}',
             a="yes", slide="The same? Circle yes or no."),
        dict(q=f'Circle the group of 6.{V(side(F(counters(6, s=50, gap=12, per=3)), F(counters(5, s=50, gap=12, per=3)), gap=40))}',
             a="the group on the left (6 counters)", slide="Circle the group of 6."),
    ],
    intro=dict(
        vocab=[("share", "give one to you, one to me"), ("even", "2 equal groups, none left over"), ("odd", "1 left over")],
        svg=side(stack(shared(3, s=40, pw=150), eo_card("even", w=130, h=100, fs=34), gap=10),
                 stack(shared(2, left=1, s=40, pw=150), eo_card("odd", w=130, h=100, fs=34), gap=10), gap=50),
        rule="Share between 2. Equal groups: even. 1 left over: odd.",
        stem="I have an ___ number. I know because ___.",
    ),
    ido=[
        dict(prompt="Show 6 counters in 2 groups. Find: odd or even.", svg=stack(_card_and(6, counters(6, s=56)), shared(3, s=50), gap=26),
             a="3 and 3: 2 equal groups. 6 is even.",
             notes="Turn over the card: 6. Count out 6 counters. SAY: 'Now we share to find out.' DO: Deal one to you, one to me, until none are left. "
                   "ASK: 'Are the groups equal?' (3 and 3) SAY: 'No counters left over. 6 is even.' All say: 'I have an even number. I know because there are 2 equal groups.'"),
        dict(prompt="Show 5 counters in 2 groups. Find: odd or even.", svg=stack(_card_and(5, counters(5, s=56)), shared(2, left=1, s=50), gap=20),
             a="2 and 2, 1 left over. 5 is odd.",
             notes="Card 5. Count out 5. Share: one to you, one to me. ASK: 'Is there one left over?' Hold up the last counter. "
                   "SAY: 'We cannot share it. 1 is left over. 5 is odd.' All say: 'I have an odd number. I know because 1 is left over.'"),
    ],
    wedo=[
        dict(prompt="Show 8 counters in 2 groups. Find: odd or even.", svg=stack(_card_and(8, counters(8, s=50, gap=12)), shared(4, s=46), gap=26),
             a="4 and 4: 2 equal groups. 8 is even.",
             notes="Two children come to the front. A third child deals 8 counters: one to you, one to you. "
                   "ASK: 'Equal? Left over?' (4 and 4, none) All say: 'I have an even number. I know because there are 2 equal groups.'"),
        dict(prompt="Show 3 counters in 2 groups. Find: odd or even.", svg=stack(_card_and(3, counters(3, s=56)), shared(1, left=1, s=56), gap=20),
             a="1 and 1, 1 left over. 3 is odd.",
             notes="Card 3. A child shares 3 counters between 2 plates. ASK: 'What is left?' (1 counter) "
                   "SAY: 'Odd: 1 left over.' All say: 'I have an odd number. I know because 1 is left over.'"),
        dict(prompt="1. Show 4, then 7, in 2 groups. 2. Match each card to a hoop.",
             svg=stack(numcards([4, 7], w=90, h=110, fs=72, gap=60, write=False), hoops_txt(("even", "odd"), w=250, h=150), gap=20),
             a="4 in the even hoop (2 and 2); 7 in the odd hoop (3 and 3, 1 left over)",
             notes="Pairs of children pick a card, count out the counters and share them between the 2 of them. "
                   "ASK: 'Two equal groups, or 1 left over?' Each pair brings the card to the front and puts it in the odd hoop or the even hoop. "
                   "Point to the hoops: 'even: 2, 4, ... odd: 3, 5, 7.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the 4 counters on the 2 plates.", svg=_w(side(counters(4, s=70, gap=24, per=1), stack(plate(0, pw=230), plate(0, pw=230), gap=30), gap=50)),
             a="2 counters on each plate (4 is even)"),
        dict(stars=1, prompt="Count all the counters. Circle even or odd.", svg=_w(stack(side(plate(3, s=38, pw=210, sp=32), plate(3, s=38, pw=210, sp=32), gap=40), eo_choice(write=False), gap=26)),
             a="even (3 and 3, none left over)"),
        dict(stars=2, prompt="Count all the counters. Circle even or odd.", svg=_w(stack(side(stack(plate(2, s=44, pw=210, sp=36), plate(2, s=44, pw=210, sp=36), gap=22), leftover(50), gap=30), eo_choice(write=False), gap=22)),
             a="odd (2 and 2, 1 left over)"),
        dict(stars=3, prompt="Show 9 counters in 2 groups. Circle even or odd.",
             svg=_w(stack(counters(9, s=56, gap=16, per=3), plate(0, pw=230), plate(0, pw=230), eo_choice(write=False), gap=22)),
             a="4 and 4, 1 left over: odd"),
    ],
    exit=[
        dict(wide=True, prompt="Show 8 counters in 2 groups. Circle odd or even.", svg=stack(side(counters(8, s=64, gap=16, per=4), stack(plate(0, pw=220), plate(0, pw=220), gap=20), gap=60), eo_choice(write=False), gap=24), work="",
             a="4 and 4: even. (If time: 7 counters: 3 and 3, 1 left over: odd.)"),
    ],
)
L["warm4"] = [
    W("Count the dots.", dice(6, s=130), "6", "Count the dots.", "Number", "fluency"),
    W("Circle the <b>full</b> glass.", side(F(vessel("glass", 0.3, s=1.4)), F(vessel("glass", 1, s=1.4)), gap=50),
      "the glass on the right (water to the top)", "Circle the full glass.", "Capacity", "last term"),
    W("Circle the ball <b>on</b> the table.", side(F(pos("ball", "under", "table", W=150, H=150)), F(pos("ball", "on", "table", W=150, H=150)), gap=20),
      "the second picture (the ball is on the table)", "Circle the ball on the table.", "Position", "last term"),
    W("Draw what comes next.", pattern(["apple", "ball", "apple", "ball"], s=64, gap=10),
      "an apple", "Apple, ball, apple, ball. Draw what comes next.", "Pattern", "last month"),
]
L["student_intro"] = "In this lesson we will find odd and even."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Sum B4 Step 5), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 4 · Step 5 · Even and odd sharing"
L["guide_url"] = "https://drive.google.com/file/d/150vucijAf_-HPHAiBlHhn9S8-XTL9vP7/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Share a number between 2: 2 equal groups means even, 1 left over means odd. “I have an ___ number. I know because ___.”</p>
<div class="dnm"><b>Do not miss:</b> share first, then decide. Do not guess.</div>
<h4>Key model</h4><p>A numeral card, that many counters, and 2 plates (or 2 children): one to you, one to me.</p>
<h4>Avoid</h4><p>Digit rules (“ends in 2, 4, 6”). Reception decides by sharing.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting dots (fluency), capacity (last term), position (last term), patterns (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Say if 3 and 3 is fair.</li><li>Find the group of 6.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot share one to you, one to me, recap Steps 1 and 2 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>share</b> = give one to you, one to me</li><li><b>even</b> = 2 equal groups, none left over</li><li><b>odd</b> = 1 left over</li></ul>
<h4>Teacher words</h4><ul><li>“How many counters do you have?”</li><li>“Do you have 2 equal groups?”</li><li>“How many are left over?”</li></ul>
<h4>Routine</h4><p>Count it, share it, look (equal or 1 left over?), say it.</p>
<h4>Resources</h4><p>Numeral cards 1 to 10, counters, 2 paper plates per pair, 2 hoops labeled odd and even.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Card 6: share, 3 and 3, even.</li><li>Card 5: share, 2 and 2 and 1 left over, odd.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Guesses before sharing:</b> “Let's share and find out.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Card 8 (even), card 3 (odd), then pairs share their own card and sort it into the odd or even hoop.</p>
<h4>Watch for</h4><ul><li><b>Unequal groups (4 and 2):</b> “One to you, one to me. Count each plate.”</li><li><b>Forgets the left over:</b> “Is 1 left over? Then it is odd.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and 2 plates on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: share between 2 and say equal or 1 left over. Leave the 9 counters (★★★) until even and odd with small numbers are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, counters and 2 plates)</h4><ul><li>Share 8 counters: “4 and 4. It is even.”</li><li>If time: share 7 counters: “3 and 3, 1 left over. It is odd.”</li></ul>
<h4>Show call</h4><p>Hold up a numeral card. “Share it between 2. Odd or even? How do you know?” A child shares aloud and sorts the card into a hoop.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ in all.” “There are 2 equal groups.” “There is 1 left over.” “I have an even / odd number.”</p>
<h4>Resources</h4><p>WRM Reception Summer Block 4 Step 5 slides and the paired sharing activity with odd and even hoops, redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; fill a real cup to the top; put a real ball on a table; say the pattern aloud and clap it.")
L["learn_guide"] = _gd(intro="In this lesson we will find odd and even.",
                       point="Even: 2 equal groups. Odd: 1 left over.",
                       ell="Pre-teach 3 words: share (one to you, one to me with real counters), even (two hands level), odd (hold up 1 counter alone).",
                       student="“I have an ___ number. I know because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the 2 groups and the left over on the table while children answer.")
attach(L,
    prereq=[
        _gd(intro="In this problem we look at 2 plates. Is it fair?", steps=["Count the counters on each plate.", "3 and 3: the same.", "Circle yes."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}],
            point="Fair means the same on each plate.", say="“Is it fair? How do you know?”", ell="Frame: “It is fair. 3 and 3.”",
            tier2="Share 6 real counters onto 2 plates.",
            watch="Circling no. Response: “Count each plate. Are they the same?”"),
        _gd(intro="In this problem we find the group of 6.", steps=["Count each group.", "Find 6.", "Circle it."],
            tools=[{"k": "counters", "n": 6, "color": "red", "rows": 3}],
            point="Count out a set: one number for each counter. The last number tells how many.", say="“Which group has 6?”", ell="Frame: “This group has 6.”",
            tier2="Touch each counter and count aloud.",
            watch="Circling 5. Response: “Count again. One number for each counter. Is it 6?”",
            stuck="Gate: if counting out 6 is not secure, practice counting out sets before the lesson."),
    ],
    ido=[
        _gd(intro="In this problem we share 6 counters between 2.",
            steps=["Count out 6 counters.", "Share: one to you, one to me.", "Look: 3 and 3. Equal.", "Say: “6 is even.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}, {"k": "counters", "n": 6, "color": "red", "rows": 2}],
            point="2 equal groups, none left over: even.", say="“Now we share to find out.”", student="“I have an even number. I know because there are 2 equal groups.”",
            ell="Gesture: two hands level for even.", tier2="Deal real counters onto 2 plates with the child.",
            watch="Saying odd. Response: “Is one left over? No. 3 and 3. Even.”"),
        _gd(intro="In this problem we share 5 counters between 2.",
            steps=["Count out 5 counters.", "Share: one to you, one to me.", "Look: 2 and 2. 1 is left over.", "Say: “5 is odd.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 2, "total": 5, "remainder": 1, "item": "counters"}, {"k": "counters", "n": 5, "color": "red", "rows": 2}],
            point="1 left over: odd.", say="“Can we share this one? No. It is left over.”", student="“I have an odd number. I know because 1 is left over.”",
            ell="Hold up the 1 left over: “odd”.", tier2="Put the left-over counter in a ring.",
            watch="Giving one plate 3. Response: “Is it fair? Take it back. It is left over.”"),
    ],
    wedo=[
        _gd(intro="In this problem we share 8 counters between 2.",
            steps=["Count out 8.", "Share: one to you, one to me.", "4 and 4. Nothing left over.", "Say: “8 is even.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "counters"}, {"k": "counters", "n": 8, "color": "red", "rows": 2}],
            point="8 shares into 4 and 4: even.", say="“Do you have 2 equal groups? How do you know?”", student="“I have an even number.”",
            ell="Frame: “There are 2 equal groups.”", tier2="2 children hold out their hands; deal into them.",
            watch="Dealing 2 at a time and losing track. Response: “One to you, one to me. Slowly, so the groups stay equal.”"),
        _gd(intro="In this problem we share 3 counters between 2.",
            steps=["Count out 3.", "Share: one to you, one to me.", "1 is left over.", "Say: “3 is odd.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 1, "total": 3, "remainder": 1, "item": "counters"}, {"k": "counters", "n": 3, "color": "red"}],
            point="3 shares into 1 and 1 with 1 left over: odd.", say="“How many are left over?”", student="“I have an odd number. I know because 1 is left over.”",
            ell="Frame: “There is 1 left over.”", tier2="Use 3 big counters and 2 plates.",
            watch="Calling 3 even because it is small. Response: “Share it. Is 1 left over?”"),
        _gd(intro="In this problem we sort cards: odd or even.",
            steps=["Pick a card.", "Count out the counters.", "Share them between 2.", "Put the card in the even or the odd hoop."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 7, "remainder": 1, "item": "counters"}, {"k": "counters", "n": 4, "color": "yellow"}],
            point="Share to sort numbers: 4 even, 7 odd.", say="“Odd or even? How do you know?”", student="“I have an odd number. I know because 1 is left over.”",
            ell="Point to the word on each hoop and say it together.", tier2="Pairs keep the counters on the plates while they sort.",
            watch="Sorting without sharing. Response: “Share first. Then choose the hoop.”"),
    ],
    youdo=[
        _gd(intro="In this problem we share 4 counters onto 2 plates.",
            steps=["Point to a counter.", "Draw it on a plate.", "Draw the next one on the other plate.", "Count each plate: 2 and 2."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "counters"}, {"k": "counters", "n": 4, "color": "red"}],
            point="Share 4 between 2: one at a time gives 2 and 2, so it is fair.", ell="Frame: “2 and 2. Equal.”", tier2="Share 4 real counters onto 2 real plates first.",
            tell="“One on this plate, one on that plate.”",
            watch="Drawing all 4 on one plate. Response: “Is it fair? One to each plate.”"),
        _gd(intro="In this problem we look at 3 and 3. Even or odd?",
            steps=["Count each plate: 3 and 3.", "Is 1 left over? No.", "Circle even."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}],
            point="2 equal groups with none left over: even. 3 and 3.", ell="Frame: “It is even. 2 equal groups.”", tier2="Read both cards aloud and point to the dots on each card.",
            tell="“Look for 1 left over.”",
            watch="Circling odd. Response: “Is there one alone? No. Every counter has a partner. Even.”"),
        _gd(intro="In this problem we look at 2 and 2 and 1 left over.",
            steps=["Count each plate: 2 and 2.", "Find the 1 left over.", "Circle odd."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 2, "total": 5, "remainder": 1, "item": "counters"}],
            point="★★ 1 is left over, so we cannot make 2 equal groups: odd.", ell="Frame: “It is odd. 1 is left over.”", tier2="Put a real counter on the left-over one.",
            tell="“1 left over: it has no partner. That is odd.”",
            watch="Circling even because the plates match. Response: “Look at the one in the ring. Left over: odd.”"),
        _gd(intro="In this problem we share 9 counters. Even or odd?",
            steps=["Draw one counter on each plate, again and again.", "Count each plate: 4 and 4.", "1 is left over.", "Circle odd."],
            tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 9, "remainder": 1, "item": "counters"}, {"k": "counters", "n": 9, "color": "red", "rows": 2}],
            point="★★★ Share a bigger number: 9 is odd.", ell="Frame: “I have an odd number. I know because 1 is left over.”", tier2="Cross out each counter as you draw it.",
            tell="“Cross out each counter you share.”",
            watch="Losing count and making 5 and 4. Response: “Count each plate. Make them the same; the extra one is left over.”",
            reveals="Shares a larger set and spots the left over. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we share 8 counters between 2. Odd or even?",
            steps=["Count out 8 counters.", "Share: one to you, one to me.", "Look: 4 and 4.", "Say: “8 is even.”"],
            tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "counters"}, {"k": "counters", "n": 8, "color": "red", "rows": 2}],
            point="Share by 2 and say even or odd.", reveals="Says “I have an even number. I know because there are 2 equal groups.” Then 7: odd, 1 left over.",
            ell="Frame: “I have an ___ number. I know because ___.”", tier2="Allow real counters and plates.",
            watch="Says even or odd without sharing. Note it; do not correct during the exit ticket."),
    ],
)

# ---- qw7 b15 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support, ...]}; adds the support card to the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


_EG = lambda n: {"k": "equalgroups", "groups": 2, "each": n // 2, "total": n, **({"remainder": 1} if n % 2 else {}), "item": "counters"}
_sup26(L, {
    "prereq": [
        _S(["Put 3 counters on one plate, 3 on the other.", "Take one from each plate at the same time.", "Both plates run out together: the same."],
           ["Draw a line from each counter to one on the other plate.", "Every counter has a partner: yes."],
           "“Every counter has a partner, so the plates are the same.”", [_EG(6)]),
        _S(["Make a line of 6 counters and a line of 5.", "Touch and count each line.", "Put the card 6 by the line of 6."],
           ["Check off each counter as you count.", "Write the number under each group: 6 and 5."],
           "“The last number we say tells how many.”", [{"k": "counters", "n": 6, "color": "red", "rows": 3}, {"k": "counters", "n": 5, "color": "yellow", "rows": 3}]),
    ],
    "ido": [
        _S(["Count out 6 counters.", "Deal them onto 2 plates: one to you, one to me.", "Count each plate: 3 and 3. None left: even."],
           ["Draw 6 dots in 2 rows of 3.", "Each dot has a partner: even."],
           "“Every counter has a partner. 6 is even.”", [_EG(6)]),
        _S(["Count out 5 counters.", "Deal them onto 2 plates.", "2 and 2, and 1 has no plate: odd."],
           ["Draw 5 dots in pairs.", "Ring the dot with no partner: odd."],
           "“One counter has no partner. 5 is odd.”", [_EG(5)]),
    ],
    "wedo": [
        _S(["Count out 8 counters.", "Deal them onto 2 plates.", "4 and 4, none left: even."],
           ["Draw 8 dots in 2 rows of 4.", "Join each dot to its partner."],
           "“4 and 4. Every counter has a partner. 8 is even.”", [_EG(8)]),
        _S(["Count out 3 counters.", "Deal them onto 2 plates.", "1 and 1, and 1 left over: odd."],
           ["Draw 3 dots: a pair and one alone.", "Ring the one alone."],
           "“1 left over. 3 is odd.”", [_EG(3)]),
        _S(["Share 4 counters: 2 and 2. Put card 4 in the even hoop.", "Share 7 counters: 3 and 3, 1 left. Put card 7 in the odd hoop."],
           ["Draw 4 dots in pairs, then 7 dots in pairs.", "Ring any dot with no partner."],
           "“Share first. Then choose the hoop.”", [_EG(4), _EG(7)]),
    ],
    "youdo": [
        _S(["Put 4 real counters on 2 real plates: one here, one there.", "Count each plate: 2 and 2."],
           ["Draw one dot on each plate, then one more on each.", "Count: 2 and 2."],
           "“One for this plate, one for that plate.”", [_EG(4)]),
        _S(["Put 3 counters on each of 2 plates.", "Pair them: one from each plate.", "No counter is left alone: even."],
           ["Draw a line from each counter on one plate to one on the other.", "No one alone: circle even."],
           "“3 and 3, every counter has a partner: even.”", [_EG(6)]),
        _S(["Put 2 counters on each plate and 1 to the side.", "Can the extra one go on a plate and stay fair? No: odd."],
           ["Point to the counter in the ring.", "It has no partner: circle odd."],
           "“1 left over, so 5 is odd.”", [_EG(5)]),
        _S(["Count out 9 counters.", "Deal them onto 2 plates: 4 and 4.", "1 is left over: odd."],
           ["Cross out each counter as you draw it on a plate.", "Ring the 1 left over."],
           "“4 and 4 and 1 left over. 9 is odd.”", [_EG(9), {"k": "counters", "n": 9, "color": "red", "rows": 3}]),
    ],
    "exit": [
        _S(["Count out 8 counters.", "Deal them onto 2 plates: 4 and 4.", "None left over: even."],
           ["Draw 4 dots on each plate.", "Join each dot to a partner."],
           "“2 equal groups, none left over: even.”", [_EG(8), _EG(7)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots on the dice.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 6."],
          point="The last number we say tells how many. 6 dots: 2 rows of 3.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice and saying 7. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 6}],
          support=_S(["Put a counter on each of the 6 dots.", "Move each one off as you count: 1 to 6."], ["Draw the 6 dots.", "Check off each dot as you count."],
                     "“The last number tells how many: 6.”", [{"k": "dotcards", "n": 6}, {"k": "counters", "n": 6, "color": "red", "rows": 3}])),
    _gd26(intro="In this box we find the full glass.", steps=["Look at the water in each glass.", "Find the glass with water to the top.", "Circle it."],
          point="Full means the water is at the top. The other glass is nearly empty.", ell="Frame: “This glass is full.” Hand flat at the top: full.", tier2="Fill a real cup to the top, and one only a little.",
          watch="Circling the glass with less water. Response: “Where is the water? At the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.3, 1]}],
          support=_S(["Pour water into a cup up to the top: full.", "Pour a little into another cup: not full."], ["Point to the top of each glass.", "Is the water at the top? Circle that glass."],
                     "“The water is at the top, so the glass is full.”", [{"k": "jug", "scale": False, "jugs": [1, 0.3]}])),
    _gd26(intro="In this box we find the ball on the table.", steps=["Look at the ball in each picture.", "Find the ball on top of the table.", "Circle it."],
          point="On means on top of. Under means below.", ell="Frame: “The ball is on the table.” Put a hand on the desk: on.", tier2="Put a real ball on, then under, a table.",
          watch="Circling the ball under the table. Response: “Is the ball on top?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball on a real table.", "Put it under the table.", "Say on or under each time."], ["Point to the table top in each picture.", "Is the ball there? Circle it."],
                     "“The ball is on top of the table, so it is on.”", [{"k": "position", "obj": "ball"}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: apple, ball, apple, ball.", "Say what comes next: apple.", "Draw an apple."],
          point="An AB pattern repeats: apple, ball, again and again. After ball comes apple.", ell="Clap and say: “apple, ball, apple, ball, apple.”", tier2="Point to each picture as you say it.",
          watch="Drawing a ball. Response: “What comes after ball? Say it again.”", tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}],
          support=_S(["Make the pattern with red and blue cubes: red, blue, red, blue.", "Say it. Add the next cube: red."], ["Point to each picture and say it.", "Say the next one: apple."],
                     "“Apple, ball, apple, ball ... apple comes next.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "colors"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
def _eg(n):
    e, r = divmod(n, 2)
    return dict({"k": "equalgroups", "groups": 2, "each": e, "total": n, "item": "counters"}, **({"remainder": r} if r else {}))


_SB = lambda n: [b.SH(n, 2, "counter"), _eg(n), b.CN(n, rows=2, color="red")]
_SS = lambda n: (b.SH(n, 2, "counter"), _eg(n))
set_best(L, {
    "warm": [
        [b.DI(6), b.DC(6, "dice"), b.CM(6, "dot", "array")],
        [b.JUG(0.3, 1), b.POUR(["glass", "glass"], [0.3, 1], ask="full")],
        [b.POS("ball"), b.PS("table", [["ball", "on", "table"]], ask="on")],
        b.PATB("AB", 2, 1, items="objects", colors=("red", "blue")),
    ],
    "prereq": [
        [b.ML(3, 3, "counter", "counter"), _eg(6), b.SH(6, 2, "counter")],
        [b.CM(6, "counter", "line"), b.CN(6, rows=3, color="red"), b.NC(5, 6)],
    ],
    "ido": [_SB(6), _SB(5)],
    "wedo": [_SB(8), _SB(3), [b.SH(7, 2, "counter"), _eg(7), b.SORT([4, 7], ["even", "odd"], sort="even")]],
    "youdo": [_SB(4), [b.ML(3, 3, "counter", "counter"), _eg(6), b.SH(6, 2, "counter")], [_eg(5), b.SH(5, 2, "counter"), b.ML(2, 3)], _SB(9)],
    "exit": [_SB(8)],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=3, color="red"), b.DC(6)), (b.POUR(["cup", "cup"], [1, 0.3], ask="full"), b.JUG(1, 0.3)), (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="on"), b.POS("ball")),
             b.PATS("AB", 2, 1, colors=("red", "blue"))],
    "prereq": [(b.SH(6, 2, "counter"), b.ML(3, 3, "counter", "counter")), (b.CM(6, "counter", "line"), b.CN(6, rows=3, color="red"))],
    "ido": [(b.SH(6, 2, "counter"), b.CN(6, rows=3, color="red")), (b.SH(5, 2, "counter"), b.CN(5, rows=2, color="red"))],
    "wedo": [(b.SH(8, 2, "counter"), b.CN(8, rows=4, color="red")), (b.SH(3, 2, "counter"), b.CN(3, rows=2, color="red")), ([b.SH(4, 2, "counter"), b.SH(7, 2, "counter")], [_eg(4), _eg(7)])],
    "youdo": [_SS(4), (b.SH(6, 2, "counter"), b.ML(3, 3, "counter", "counter")), _SS(5), _SS(9)],
    "exit": [_SS(8)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dice', 'n': 1, 'value': 6}),
        dict(mode='point', prompt='Point to the full glass.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the glass on the right (water to the top)', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 1]}),
        dict(mode='point', prompt='Point to the ball on the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is on the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='build', prompt='Use cubes to show what comes next.', correct_when='Builds it: an apple', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 groups the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'counter', 'kind_b': 'counter'}),
        dict(mode='point', prompt='Point to the group of 6.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the group on the left (6 counters)', tool={'k': 'countmat', 'n': 6, 'kind': 'counter', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 3 and 3: 2 equal groups. 6 is even.', tool={'k': 'sharemat', 'n': 6, 'groups': 2, 'kind': 'counter'}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 2 and 2, 1 left over. 5 is odd.', tool={'k': 'sharemat', 'n': 5, 'groups': 2, 'kind': 'counter'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='even', correct_when='Shows even: 4 and 4: 2 equal groups. 8 is even.', tool={'k': 'sharemat', 'n': 8, 'groups': 2, 'kind': 'counter'}),
        dict(mode='hold_up', card='word', prompt='Show the odd card or the even card.', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: 1 and 1, 1 left over. 3 is odd.', tool={'k': 'sharemat', 'n': 3, 'groups': 2, 'kind': 'counter'}),
        dict(mode='build', prompt='Show 4, then 7, in 2 groups.', correct_when='Builds it: 4 in the even hoop (2 and 2); 7 in the odd hoop (3 and 3, 1 left over)', tool={'k': 'sharemat', 'n': 7, 'groups': 2, 'kind': 'counter'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use counters on the plates to show the 4 counters on the 2 plates.', correct_when='Builds it: 2 counters on each plate (4 is even)', tool={'k': 'sharemat', 'n': 4, 'groups': 2, 'kind': 'counter'}),
        dict(mode='hold_up', card='word', prompt='Show the even card or the odd card.', choices=['even', 'odd'], answer='even', correct_when='Shows even: even (3 and 3, none left over)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'counter', 'kind_b': 'counter'}),
        dict(mode='hold_up', card='word', prompt='Show the even card or the odd card.', choices=['even', 'odd'], answer='odd', correct_when='Shows odd: odd (2 and 2, 1 left over)', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 5, 'item': 'counters', 'remainder': 1}),
        dict(mode='hold_up', card='word', prompt='Show the even card or the odd card.', choices=['even', 'odd'], answer='odd', correct_when='Shows odd: 4 and 4, 1 left over: odd', tool={'k': 'sharemat', 'n': 9, 'groups': 2, 'kind': 'counter'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the even card or the odd card.', choices=['even', 'odd'], answer='even', correct_when='Shows even: 4 and 4: even. (If time: 7 counters: 3 and 3, 1 left over: odd.)', tool={'k': 'sharemat', 'n': 8, 'groups': 2, 'kind': 'counter'}),
    ],
})
