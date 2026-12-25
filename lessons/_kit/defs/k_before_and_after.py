"""Kindergarten · Before and after (support block).
Sources: WRM Y1 Summer Block 6 (Time) Step 1 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Events happen in an order: before is earlier, after is later. We order everyday routine cards
left to right and tell the order: “First, I wake up. Next, I eat breakfast. Finally, I go to school.” Morning,
afternoon and evening. No clocks yet. Pictures are our own routine cards (day sky or night sky). Test formats: True /
False, "circle all that apply". At most 2 sentences per problem (K). Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, wq, Wm, TF, choices, pick, fr, big_boxes, finish, rc, rbox_row, dbox,
                        cups_fill, MS)
from defs._yb01 import group, domino
from defs._k_w09 import trk

BA = '<p class="frame">' + pick("before", "after") + '</p>'
DAY = '<p class="frame">' + pick("morning", "afternoon", "evening") + '</p>'
TRK = lambda f, t, hide=(): {"k": "numbertrack", "from": f, "to": t, **({"hide": list(hide)} if hide else {})}

WARM4 = [
    Wm(wq("How many stars?", group("star", 8, s=40, per=4), "{B}"), "8", "Count the stars.", "Count", "fluency"),
    Wm(wq("How many cups fill the pitcher?", cups_fill("jug", 3, s=0.5), "{B} cups"), "3", "How many cups fill the pitcher?", "Capacity", "last week"),
    Wm(wq("What comes next?", trk([27, 28, 29, None], cell=64, h=60, fs=30)), "30", "27, 28, 29, ___", "Count to 50", "last month"),
    Wm(wq("Add.", domino(6, 3, s=30), "6 + 3 = {B}"), "9", "6 + 3 = ___", "Add within 10", "last term"),
]

L = dict(
    id="K_Before_and_after", warm_h=30, check_h=48,
    tools=["numbertrack", "numcards", "timer"],
    grade="Kindergarten",
    title="Before and after",
    ican="I can put events in order. I can use before and after.",
    ccss="K.MD (readiness: time words)",
    wrm="WRM Year 1 · Summer Block 6 · Step 1",
    prereq=[
        dict(q=wq("In the morning, what do we do first?", rc(["bed", "wake"], s=120)) + choices(["bed", "wake up"]), a="wake up", slide="In the morning, what do we do first: go to bed or wake up?"),
        dict(q=wq("What number comes <b>after</b> 6?") + choices([5, 7]), a="7", slide="What number comes after 6: 5 or 7?"),
        dict(q=wq("What number comes <b>before</b> 9?") + choices([8, 10]), a="8", slide="What number comes before 9: 8 or 10?"),
    ],
    intro=dict(
        vocab=[("before", "earlier: it happens first"), ("after", "later: it happens next"), ("next", "the one that comes after")],
        svg=rc(["wake", "bowl", "school"], s=150),
        rule="Things happen in an order. Before is earlier. After is later.",
        stem="First, I ___. Next, I ___. Finally, I ___.",
    ),
    ido=[
        dict(prompt="Circle what happens <b>before</b> school.", svg=rc(["bowl", "school"]), wide=True, work=choices(["breakfast", "school"]),
             a="breakfast", notes="We eat breakfast before we go to school."),
        dict(prompt="Put the pictures in order. Write 1, 2, 3.", svg=rbox_row(["school", "wake", "bowl"]), wide=True, work="",
             a="school 3, wake up 1, breakfast 2"),
    ],
    wedo=[
        dict(prompt="Circle what you do <b>after</b> breakfast.", svg=rc(["wake", "school"]), wide=True, work=choices(["wake up", "school"]), a="school"),
        dict(prompt="Rashid says: “This is the right order.” Circle True or False.", svg=rc(["bed", "school", "bowl"], s=150), wide=True, work=TF,
             a="False. Breakfast, school, then bed."),
        dict(prompt="When do we go to bed? Circle the word.", svg=rc(["bed"], s=160), work=DAY, a="evening"),
        dict(prompt="Circle the word.", svg=rc(["brush", "bed"], night=("brush",)), wide=True,
             work='<p class="frame">I brush my teeth ' + pick("before", "after") + ' bed.</p>', a="before"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle what happens first.", svg=rc(["school", "wake"]), wide=True, work=choices(["school", "wake up"]), a="wake up"),
        dict(stars=1, prompt="Circle the word.", svg=rc(["bowl", "school"]), wide=True,
             work='<p class="frame">I eat breakfast ' + pick("before", "after") + ' school.</p>', a="before"),
        dict(stars=1, prompt="When do we eat breakfast? Circle the word.", svg=rc(["bowl"], s=160), work=DAY, a="morning"),
        dict(stars=2, prompt="Put the pictures in order. Write 1, 2, 3.", svg=rbox_row(["bowl", "school", "wake"]), wide=True, work="",
             a="breakfast 2, school 3, wake up 1"),
        dict(stars=2, prompt="Khawla says: “I go to school before I wake up.” Circle True or False.", svg=rc(["school", "wake"], s=140), wide=True,
             work=TF, a="False. I wake up before school."),
        dict(stars=2, prompt="Circle all the things we do in the morning.", svg=rc(["wake", "bed", "bowl", "school"], s=140, letters=True), wide=True,
             work=choices(["A", "B", "C", "D"]), a="A, C and D (wake up, breakfast, school)"),
        dict(stars=3, prompt="Put the pictures in order. Write 1, 2, 3.", svg=rbox_row(["bed", "play", "wake"]), wide=True, work="",
             a="bed 3, play 2, wake up 1"),
        dict(stars=3, prompt="Draw something you do <b>after</b> school.", svg=dbox(), wide=True, work="", a="Any sensible after-school activity (play, read, eat dinner)."),
    ],
    exit=[
        dict(wide=True, prompt="Circle what I do <b>before</b> school.", svg=rc(["wake", "bed"], s=130), work=choices(["wake up", "go to bed"]), a="wake up"),
        dict(wide=True, prompt="Put the pictures in order. Write 1, 2, 3.", svg=rbox_row(["bed", "bowl", "wake"], s=130), work="",
             a="bed 3, breakfast 2, wake up 1"),
    ],
)
L["student_intro"] = "In this lesson we will put things in order with first, next, before and after."
finish_warm(L, WARM4, "Give counters for boxes 1 and 4, cups and a pitcher for box 2 and a number track for box 3.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 1 · Before and after"
L["guide_url"] = ""
L["guide"] = guide(
    one="Events happen in an order, and we tell it with “First, I ___. Next, I ___. Finally, I ___.” and “Before ___, I ___.”",
    dnm="before means earlier, after means later. Lay the cards left to right in the order they happen and point as you say the sentence.",
    model="Routine picture cards in a row, left to right (wake up, breakfast, school).",
    avoid="Clocks, o'clock and hours: this is time words only.",
    strands=["count (fluency)", "capacity (last week)", "count to 50 (last month)", "add within 10 (last term)"],
    checks=["We wake up first.", "7 comes after 6.", "8 comes before 9."],
    gate="if a student cannot order 2 events, stay with 2 cards: “Which is first? Which is after?” before 3 cards.",
    vocab=[("before", "earlier"), ("after", "later"), ("next", "the one that comes after")],
    words=["“What do you do first? What do you do next?”", "“Is it before or after?”", "“Is this the right order? How do you know?”"],
    routine="Look at each card → find the first → put it on the left → say “first, next, finally” → point as you say it.",
    route=["2 cards: breakfast before school.", "3 cards: wake up, breakfast, school: write 1, 2, 3."],
    ido_watch=["<b>Swaps before and after:</b> “Before is earlier. What happens earlier?”",
               "<b>Numbers the cards left to right:</b> “Which happens first? That one gets 1.”"],
    talk="A says “First, I ___.” B says “Next, I ___.” A says “Finally, I ___.” Use the cards.",
    wedo_watch=["<b>Agrees with Rashid (bed first):</b> “Do we go to bed in the morning?”",
                "<b>Mixes morning and evening:</b> “The sky is dark. Morning or evening?”"],
    stuck="Act it out: students stand up and do each action in order (wake up, eat, walk to school).",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem and every word aloud. Cut-out cards for ordering.",
    skip="Protect: before and after with 2 pictures. Leave the ★★★ order and the drawing until 2-card order is secure.",
    exits=["Wake up before school: uses before.", "Wake up, breakfast, bed: orders a day."],
    show="Show Rashid's muddle: bed, getting dressed, lunch. “Is this right? What is the right order? How do you know?”",
    stems="“First, I ___. Next, I ___. Finally, I ___.” “Before ___, I ___.” “After ___, I ___.”",
    support="Routine picture cards, a class visual schedule, a number track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: before, after and next.",
                      point="Things in a day happen in an order. The one that happens earlier is before; the one that happens later is after.",
                      ell="Gesture: point behind you for before, in front for after. Students copy and say the word. Arabic: qabl (before), ba'd (after).",
                      student="“First, I wake up. Next, I eat breakfast. Finally, I go to school.” Choral, partner, on your own.",
                      tier2="Use 2 real cards only. Put the first card down, then the next.",
                      watch="Students who swap before and after. Response: “Before is earlier.”")

attach(L, {
    "prereq": [
        N("In this problem we find what comes first.", "We wake up before we go to bed.", ["Look at both cards.", "Circle wake up."],
          "Frame: “I wake up first.”", "Act it out.", "Circling bed. Response: “Do we go to bed in the morning?”", tools=[TRK(1, 10)]),
        N("In this problem we find the number after 6.", "After means the next number: 7.", ["Count: 5, 6 ...", "Circle 7."],
          "Gesture: step forward for after.", "Number track and a finger.", "Circling 5. Response: “5 is before 6.”", tools=[TRK(1, 10)]),
        N("In this problem we find the number before 9.", "Before means the number just behind: 8.", ["Count: 7, 8, 9.", "Circle 8."],
          "Gesture: step back for before.", "Number track and a finger.", "Circling 10. Response: “10 is after 9.”",
          stuck="Gate: if 2 events cannot be ordered, practice with 2 cards first.", tools=[TRK(1, 10)]),
    ],
    "ido": [
        N("In this problem we find what happens before school.", "Breakfast is earlier than school, so it is before.", ["Look at both.", "Which is earlier?", "Circle breakfast."],
          "Frame: “I eat breakfast before school.”", "Act it out.", "Circling school. Response: “Before is earlier.”",
          say="“Is it before or after?”", tools=[TRK(1, 3)]),
        N("In this problem we order 3 pictures.", "Wake up is first (1), breakfast next (2), school last (3).", ["Find the first: write 1.", "Find the next: write 2.", "The last: write 3."],
          "Frame: “First, I wake up. Next, I eat breakfast. Finally, I go to school.”", "Cut out the cards and move them.",
          "Numbering left to right. Response: “Which happens first?”", say="“What do you do first?”", tools=[TRK(1, 3)]),
    ],
    "wedo": [
        N("In this problem we find what happens after breakfast.", "School is after breakfast.", ["Which is later?", "Circle school."],
          "Partner says: “After breakfast, I go to school.”", "Act it out.", "Circling wake up. Response: “After is later.”", tools=[TRK(1, 3)]),
        N("In this problem we check Rashid.", "Bed is last, not first: the right order is breakfast, school, bed.", ["Is bed first?", "Circle False."],
          "Frame: “False. Bed is last.”", "Reorder the cards together.", "Circling True. Response: “Do we go to bed first?”", tools=[TRK(1, 3)]),
        N("In this problem we choose the time of day.", "The sky is dark: we go to bed in the evening.", ["Look at the sky.", "Circle evening."],
          "Say: morning, afternoon, evening. Students echo.", "Show a day sky and a night sky.", "Circling morning. Response: “Is the sky dark?”", tools=[TRK(1, 3)]),
        N("In this problem we choose before or after.", "We brush our teeth, then go to bed: before.", ["Which happens first?", "Circle before."],
          "Frame: “I brush my teeth before bed.”", "Act it out.", "Circling after. Response: “Which is earlier?”", tools=[TRK(1, 3)]),
    ],
    "youdo": [
        N("In this problem we find what happens first.", "★ Wake up is first.", ["Look at both.", "Circle wake up."], "Frame: “I wake up first.”",
          "Act it out.", "Circling school. Response: “Can you go to school asleep?”", tell="“Which is earlier?”", tools=[TRK(1, 3)]),
        N("In this problem we choose before or after.", "★ Breakfast is before school.", ["Which happens first?", "Circle before."],
          "Frame: “I eat breakfast before school.”", "Act it out.", "Circling after. Response: “Before is earlier.”", tell="“Read the sentence with each word.”", tools=[TRK(1, 3)]),
        N("In this problem we choose the time of day.", "★ We eat breakfast in the morning.", ["Look at the sky.", "Circle morning."],
          "Frame: “I eat breakfast in the morning.”", "Show the sun card.", "Circling evening. Response: “Breakfast is the first meal.”", tell="“Look at the sky.”", tools=[TRK(1, 3)]),
        N("In this problem we order 3 pictures.", "★★ Wake up 1, breakfast 2, school 3.", ["Find the first: 1.", "Next: 2.", "Last: 3."],
          "Frame: “First ___. Next ___. Finally ___.”", "Cut-out cards to move.", "Writing 1, 2, 3 left to right. Response: “Which happens first?”",
          tell="“Find the first one. It may not be on the left.”", tools=[TRK(1, 3)]),
        N("In this problem we check Khawla.", "★★ We wake up before school: Khawla is not right.", ["Which is first?", "Circle False."],
          "Frame: “False. I wake up before school.”", "Act it out.", "Circling True. Response: “Before is earlier.”", tell="“Check the order.”", tools=[TRK(1, 3)]),
        N("In this problem we find all morning things.", "★★ Wake up, breakfast and school are in the morning. Bed is in the evening.",
          ["Look at each card.", "Morning? Circle it.", "Check every card."], "Frame: “I ___ in the morning.”", "Sort real cards into morning and evening.",
          "Circling only 1. Response: “Circle all that apply.”", tell="“There is more than 1 answer.”", tools=[TRK(1, 4)]),
        N("In this problem we order 3 pictures.", "★★★ Wake up 1, play 2, bed 3.", ["Find the first.", "Then the next.", "Then the last."],
          "Frame: “First, I wake up. Next, I play. Finally, I go to bed.”", "Cut-out cards.", "Bed first. Response: “Is the sky dark in the morning?”",
          tell="“Look at the sky.”", reveals="Orders a whole day. Skip if overloaded.", tools=[TRK(1, 3)]),
        N("In this problem we draw something after school.", "★★★ Any later event: play, read, dinner.", ["Think: what do I do after school?", "Draw it.", "Say the sentence."],
          "Frame: “After school, I ___.”", "Give 3 picture choices first.", "Drawing breakfast. Response: “Is that after school?”",
          tell="“After means later.”", reveals="Uses after about their own day. Skip if overloaded.", tools=[TRK(1, 3)]),
    ],
    "exit": [
        N("In this problem we use before.", "Before school: wake up.", ["Circle wake up."], "Read it aloud.", "Read aloud; no prompting.",
          "Circling bed. Note it.", reveals="Uses before correctly."),
        N("In this problem we order a day.", "Wake up 1, breakfast 2, bed 3.", ["Write 1, 2, 3."], "Read it aloud.", "Read aloud.",
          "Numbering left to right. Note it.", reveals="Sequences a routine."),
    ],
})
big_boxes(L)
finish(L)


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


NC = lambda n: {"k": "numcards", "from": 1, "to": n, "order": "shuffle", "label": f"Order cards 1 to {n}"}
NT = lambda a, b, m: {"k": "numbertrack", "from": a, "to": b, "marker": m}


def two(first, later, word="before"):    # 2 routine cards: which is first / before / after
    return _S([f"Give 2 picture cards: {first} and {later}.", f"Act out each one: {first}, then {later}.",
               f"Put {first} on the left (first), {later} on the right (after).", f"Point and say: “I {first} before I {later}.”"],
              ["Draw an arrow from the first card to the next card.", "Write 1 under the first card and 2 under the next."],
              f"“I {first} earlier, so it is before. I {later} later, so it is after.”", [NC(2)])


def three(a, b, c):                      # order 3 routine cards (a, b, c is the right order)
    return _S([f"Cut out the 3 cards.", f"Act them out in order: {a}, {b}, {c}.", "Lay them left to right as you act.", "Write 1, 2, 3 under them."],
              [f"Draw a sun on the morning cards and a moon on the night cards.", f"Draw an arrow: {a} → {b} → {c}."],
              f"“First, I {a}. Next, I {b}. Finally, I {c}. Each thing happens after the one before.”", [NC(3)])


def tod(thing, ans):                     # time of day
    return _S([f"Hold up a sun card (morning), a half sun (afternoon) and a moon card (evening).", f"Act out: {thing}.",
               f"Hold it next to the right card: {ans}."],
              ["Look at the sky in the picture: light or dark?", "Draw a line from the picture to the sun or the moon."],
              f"“We {thing} in the {ans}. The sky shows the time of day.”", [NC(3)])


for p, s in zip(L["prereq"], [
    two("wake up", "go to bed"),
    _S(["Line up number cards 1 to 10.", "Put a finger on 6.", "Step 1 to the right: 7."], ["On a number track, draw an arrow from 6 to the next box."],
       "“After 6 we say 7. After means the next number.”", [NT(1, 10, 6)]),
    _S(["Line up number cards 1 to 10.", "Put a finger on 9.", "Step 1 to the left: 8."], ["On a number track, draw an arrow from 9 back 1 box."],
       "“Before 9 we say 8. Before means just behind.”", [NT(1, 10, 9)]),
]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["ido"], [two("eat breakfast", "go to school"), three("wake up", "eat breakfast", "go to school")]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["wedo"], [two("eat breakfast", "go to school"), three("eat breakfast", "go to school", "go to bed"), tod("go to bed", "evening"),
                           two("brush my teeth", "go to bed")]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["youdo"], [two("wake up", "go to school"), two("eat breakfast", "go to school"), tod("eat breakfast", "morning"),
                            three("wake up", "eat breakfast", "go to school"), two("wake up", "go to school"),
                            _S(["Give the 4 cards. Make 2 piles: sun (morning) and moon (evening).", "Put each card on a pile.", "Circle all the cards in the sun pile."],
                               ["Draw a sun next to each morning picture."], "“Wake up, breakfast and school are in the morning. Bed is in the evening.”", [NC(4)]),
                            three("wake up", "play", "go to bed"),
                            _S(["Act out: go to school. Then act out one thing you do next.", "Say: “After school, I ___.”"],
                               ["Draw the school, an arrow, then your picture."], "“After means later. What do you do when school ends?”", [NC(2)])]):
    _set(p, support=s, tools=s["tools"])
for p, s in zip(L["exit"], [two("wake up", "go to school"), three("wake up", "eat breakfast", "go to bed")]): _set(p, support=s, tools=s["tools"])

L["warm4_guides"] = [
    _lgd(intro="In this box we count the stars.", steps=["Touch each star once.", "Count: 1 to 8.", "Write 8."],
         point="The last number we say is how many stars.", ell="Frame: “There are ___ stars.”", tier2="Count 8 real counters, moving each one.",
         watch="Counting a star twice. Response: “Touch and move each one.”", tools=[{"k": "objects", "kind": "star", "n": 8}],
         support=_S(["Put 8 counters on the stars.", "Move each counter off as you count it.", "Say the last number: 8."], ["Draw a dot on each star as you count: 4 and 4."],
                    "“The last number tells how many. 4 and 4 make 8.”", [{"k": "objects", "kind": "star", "n": 8}, {"k": "tenframe", "count": 8}])),
    _lgd(intro="In this box we find how many cups fill the pitcher.", steps=["Count the cups: 1, 2, 3.", "3 cups fill the pitcher.", "Write 3."],
         point="We measure the pitcher with cups: we count how many cups of water it holds.", ell="Frame: “___ cups fill the pitcher.”", tier2="Pour 3 small cups into a real pitcher.",
         watch="Writing 1 (the pitcher). Response: “Count the cups.”", tools=[{"k": "jug", "value": 3, "max": 5, "step": 1, "unit": "cups"}],
         support=_S(["Fill a pitcher with water from small cups.", "Count each cup as you pour: 1, 2, 3."], ["Draw 3 cups and ring them: they fill 1 pitcher."],
                    "“3 cups of water fill the pitcher, so the pitcher holds 3 cups.”", [{"k": "jug", "value": 3, "max": 5, "step": 1, "unit": "cups"}])),
    _lgd(intro="In this box we find the number after 29.", steps=["Read 27, 28, 29.", "Say the next number: 30.", "Write 30."],
         point="After 29 the ones are full: 3 tens make thirty.", ell="Frame: “After 29 comes ___.”", tier2="Count along a number track with a finger.",
         watch="Writing 20 or 210. Response: “29, then a new ten: thirty.”", tools=[NT(25, 32, 29)],
         support=_S(["Show 29 as 2 ten sticks and 9 cubes.", "Add 1 cube: 10 cubes make a new stick.", "Now 3 sticks: 30."], ["Draw a number track 27 to 30 and step 1 right from 29."],
                    "“10 ones make a new ten. 3 tens is 30.”", [NT(25, 32, 29), {"k": "bundles", "tens": 2, "ones": 9}])),
    _lgd(intro="In this box we add 6 and 3.", steps=["Count 6 dots.", "Count on 3 more: 7, 8, 9.", "Write 9."],
         point="Adding puts the 2 parts together: 6 and 3 make 9.", ell="Frame: “6 and 3 make ___.”", tier2="Use 6 red and 3 yellow counters on a ten frame.",
         watch="Writing 3 or 6. Response: “Put both parts together. How many now?”", tools=[{"k": "tenframe", "count": 6, "count2": 3}],
         support=_S(["Put 6 red counters on a ten frame.", "Add 3 yellow counters.", "Count all: 9."], ["Draw 6 dots and 3 dots. Ring them all and count."],
                    "“6 and 3 more make 9. We count on from 6: 7, 8, 9.”", [{"k": "tenframe", "count": 6, "count2": 3}, {"k": "fingers", "n": 9}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 8}, {"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "jug", "value": 3, "max": 5, "step": 1, "unit": "cups"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}],
        [{"k": "numbertrack", "from": 25, "to": 32, "marker": 29}, {"k": "numberline", "from": 25, "to": 32, "labels": "all", "marks": [29]}, {"k": "numcards", "from": 25, "to": 32}],
        [{"k": "tenframe", "count": 6, "count2": 3}, {"k": "dotcards", "n": 9, "layout": "frame", "parts": [6, 3]}, {"k": "rekenrek", "beads": 20, "show": 9}],
    ],
    "prereq": [
        [{"k": "sequencecards", "cards": ["wake up", "bed"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 6}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [6]}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 9}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [9]}, {"k": "numcards", "from": 1, "to": 10}],
    ],
    "ido": [
        [{"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}, {"k": "numbertrack", "from": 1, "to": 3}],
    ],
    "wedo": [
        [{"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}, {"k": "numbertrack", "from": 1, "to": 3}],
        [{"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}, {"k": "clock", "time": "8:00"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}],
        [{"k": "sequencecards", "cards": ["brush my teeth", "bed"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
    ],
    "youdo": [
        [{"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}, {"k": "clock", "time": "7:00"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}],
        [{"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}, {"k": "numbertrack", "from": 1, "to": 3}],
        [{"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}, {"k": "clock", "time": "7:00"}, {"k": "numcards", "from": 1, "to": 4, "order": "shuffle", "label": "Order cards 1 to 4"}],
        [{"k": "sequencecards", "cards": ["wake up", "play", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}, {"k": "numbertrack", "from": 1, "to": 3}],
        [{"k": "sequencecards", "cards": ["school", "play", "dinner"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 3}],
    ],
    "exit": [
        [{"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}, {"k": "numbertrack", "from": 1, "to": 2}],
        [{"k": "sequencecards", "cards": ["wake up", "breakfast", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}, {"k": "numbertrack", "from": 1, "to": 3}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "jug", "value": 3, "max": 5, "step": 1, "unit": "cups"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "numbertrack", "from": 27, "to": 30}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 3]}),
    ],
    "prereq": [
        ({"k": "sequencecards", "cards": ["wake up", "bed"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "numcards", "from": 1, "to": 10}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6}),
        ({"k": "numcards", "from": 1, "to": 10}, {"k": "numbertrack", "from": 1, "to": 9}),
    ],
    "ido": [
        ({"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}),
    ],
    "wedo": [
        ({"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}),
        ({"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}),
        ({"k": "sequencecards", "cards": ["brush my teeth", "bed"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
    ],
    "youdo": [
        ({"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["breakfast", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "sequencecards", "cards": ["breakfast", "school", "bed"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}),
        ({"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}),
        ({"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "sequencecards", "cards": ["wake up", "breakfast", "school"], "mode": "sort", "groups": ["morning", "afternoon", "evening"]}),
        ({"k": "sequencecards", "cards": ["wake up", "play", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}),
        ({"k": "sequencecards", "cards": ["school", "play", "dinner"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
    ],
    "exit": [
        ({"k": "sequencecards", "cards": ["wake up", "school"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 2, "order": "shuffle", "label": "Order cards 1 to 2"}),
        ({"k": "sequencecards", "cards": ["wake up", "breakfast", "bed"], "order": [0, 1, 2], "slots": ["First", "Then", "Finally"], "mode": "order"}, {"k": "numcards", "from": 1, "to": 3, "order": "shuffle", "label": "Order cards 1 to 3"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'star', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cups with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'jug', 'value': 3, 'max': 5, 'step': 1, 'unit': 'cups'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numbertrack', 'from': 25, 'to': 32, 'marker': 29}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 6, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the bed card or the wake up card.', choices=['bed', 'wake up'], answer='wake up', correct_when='Shows wake up: wake up', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 10], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to what happens before school.', correct_when='Points to breakfast', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: school 3, wake up 1, breakfast 2', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle', 'label': 'Order cards 1 to 3'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to what you do after breakfast.', correct_when='Points to school', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Breakfast, school, then bed.', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle', 'label': 'Order cards 1 to 3'}),
        dict(mode='hold_up', card='word', prompt='Show the morning card or the evening card.', choices=['morning', 'evening'], answer='evening', correct_when='Shows evening: evening', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='hold_up', card='word', prompt='Show the before card or the after card.', choices=['before', 'after'], answer='before', correct_when='Shows before: before', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to what happens first.', correct_when='Points to wake up', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='hold_up', card='word', prompt='Show the before card or the after card.', choices=['before', 'after'], answer='before', correct_when='Shows before: before', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='hold_up', card='word', prompt='Show the morning card or the evening card.', choices=['morning', 'evening'], answer='morning', correct_when='Shows morning: morning', tool={'k': 'clock', 'time': '7:00'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: breakfast 2, school 3, wake up 1', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle', 'label': 'Order cards 1 to 3'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. I wake up before school.', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='point', prompt='Point to all the things we do in the morning.', at=1, correct_when='Points to A, C and D (wake up, breakfast, school)', tool={'k': 'clock', 'time': '7:00'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: bed 3, play 2, wake up 1', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle', 'label': 'Order cards 1 to 3'}),
        dict(mode='say', prompt='Tell me something you do after school.', frame='After school I ___.', correct_when='Says it: any sensible after-school activity, for example play or eat a snack', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to what I do before school.', correct_when='Points to wake up', tool={'k': 'numcards', 'from': 1, 'to': 2, 'order': 'shuffle', 'label': 'Order cards 1 to 2'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: bed 3, breakfast 2, wake up 1', tool={'k': 'numcards', 'from': 1, 'to': 3, 'order': 'shuffle', 'label': 'Order cards 1 to 3'}),
    ],
})
