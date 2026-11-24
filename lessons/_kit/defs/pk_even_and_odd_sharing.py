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
        dict(q=f'Compare the plates. Circle yes or no.{V(side(stack(plate(3, s=50, pw=200), plate(3, s=50, pw=200), gap=16), stack(thumbs(True, 110), thumbs(False, 110), gap=30), gap=50))}',
             a="yes (3 and 3: the same)", slide="Compare 3 and 3 counters. Circle yes or no."),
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
        dict(prompt="1. Show 4, then 7, in 2 groups. 2. Order the cards: odd, even.",
             svg=stack(numcards([4, 7], w=90, h=110, fs=72, gap=60, write=False), hoops_txt(("even", "odd"), w=250, h=150), gap=20),
             a="4 in the even hoop (2 and 2); 7 in the odd hoop (3 and 3, 1 left over)",
             notes="Pairs of children pick a card, count out the counters and share them between the 2 of them. "
                   "ASK: 'Two equal groups, or 1 left over?' Each pair brings the card to the front and puts it in the odd hoop or the even hoop. "
                   "Point to the hoops: 'even: 2, 4, ... odd: 3, 5, 7.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the 4 counters on the 2 plates.", svg=_w(side(counters(4, s=70, gap=24, per=1), stack(plate(0, pw=230), plate(0, pw=230), gap=30), gap=50)),
             a="2 counters on each plate (4 is even)"),
        dict(stars=1, prompt="Count the 2 equal groups. Circle even or odd.", svg=_w(stack(plate(3, s=50, pw=210), plate(3, s=50, pw=210), eo_card("even"), eo_card("odd"), gap=22)),
             a="even (3 and 3, none left over)"),
        dict(stars=2, prompt="Find the 1 left over. Circle even or odd.", svg=_w(stack(side(stack(plate(2, s=50, pw=210), plate(2, s=50, pw=210), gap=22), leftover(56), gap=30), eo_choice(write=False), gap=22)),
             a="odd (2 and 2, 1 left over)"),
        dict(stars=3, prompt="Show 9 counters in 2 groups. Circle even or odd.",
             svg=_w(stack(counters(9, s=56, gap=16, per=3), plate(0, pw=230), plate(0, pw=230), eo_choice(write=False), gap=22)),
             a="4 and 4, 1 left over: odd"),
    ],
    exit=[
        dict(wide=True, prompt="Show 8 counters in 2 groups. Explain: odd or even.", svg=side(counters(8, s=64, gap=16, per=4), stack(plate(0, pw=220), plate(0, pw=220), gap=20), gap=60), work="",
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
<h4>Sentence stems</h4><p>“There are ___ altogether.” “There are 2 equal groups.” “There is 1 left over.” “I have an even / odd number.”</p>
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
