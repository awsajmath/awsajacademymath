"""Kindergarten · Use a number line to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 9 teaching slides, worksheet and its Guide D teaching
guide (Curriculum Hub). Read what an arrow points to (count on from the start or back from the end, 1 mark = 1);
1 more is 1 jump forward, 1 less is 1 jump back; find hidden numbers. Pictures are our own: big number lines 0 to 10
and 10 to 20, number tracks, crayons to count. CCSS test item (K.CC.A.3): count a picture set and WRITE the numeral.
Test formats: write the number, circle 1 answer, True / False. K rules: at most 2 frame lines a problem, 4-page
sheet. Year build yb72."""
import svg
from defs._yb72 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, nline, nc, choices, INK
from defs._k_w09 import trk, tfn
from defs._yb01 import group

TRK = lambda vals, cell=70, **k: trk(vals, cell=cell, h=66, fs=34, **k)
NT = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 1}, **k)
CR = ["#d62828", "#2f6fd1", "#3f9b3a", "#f2b705", "#8e5cc4", "#e07b00"]


def NL(lo, hi, w=None, fs=34, **k):
    w = w or (900 if k.get("boxes") else 680)
    return nline(lo, hi, 1, w=w, fs=fs, **k)


def crayons(n, per=5, w=34, h=130, gap=22):
    """n crayons standing up in rows of `per` (to count)."""
    b = ""
    for i in range(n):
        r, c = divmod(i, per)
        x = 6 + c * (w + gap)
        y = 6 + r * (h + 26)
        col = CR[i % len(CR)]
        b += (f'<polygon points="{x},{y + 30} {x + w / 2},{y} {x + w},{y + 30}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
              f'<rect x="{x}" y="{y + 30}" width="{w}" height="{h - 30}" rx="4" fill="{col}" stroke="{INK}" stroke-width="2"/>'
              f'<rect x="{x}" y="{y + 52}" width="{w}" height="14" fill="white" opacity="0.55"/>')
    rows = (n + per - 1) // per
    return nc(svg._svg(12 + min(n, per) * (w + gap) - gap, 12 + rows * (h + 26) - 26, b))


WARM4 = [
    Wm(wq("Count the counters.", nc(tfn(9, cell=52)), "{B}"), "9", "Count the counters.", "Counting", "fluency"),
    Wm(wq("What comes next?", TRK([11, 12, 13, None])), "14", "11, 12, 13, ___", "Count to 20", "last week"),
    Wm(wq("Circle the greater number.") + '<p class="choices"><span class="ch">8</span><span class="ch">5</span></p>', "8",
       "Circle the greater number: 8 or 5.", "Compare", "last month"),
    Wm(big("4 + 3 = {B}"), "7", "4 + 3 = ___", "Addition", "last term"),
]

L = dict(
    id="K_Use_a_number_line_to_20", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "tenframe", "counters"],
    grade="Kindergarten",
    title="Use a number line to 20",
    ican="I can use a number line to 20.",
    ccss="K.CC.A.3",
    wrm="WRM Year 1 · Spring Block 1 · Step 9",
    prereq=[
        dict(q=wq("Write the missing numbers.", TRK([10, 11, None, 13, None])), a="12, 14", slide="10, 11, ___, 13, ___"),
        dict(q=wq("1 more than 15?", TRK([15, None])), a="16", slide="1 more than 15 is ___"),
        dict(q=wq("1 less than 15?", TRK([None, 15])), a="14", slide="1 less than 15 is ___"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line; each mark is 1 more"), ("1 more", "the next number along"),
               ("1 less", "the number before")],
        svg=NL(10, 20, jumps=(12, 1, 1)),
        rule="1 jump forward is 1 more. 1 jump back is 1 less.",
        stem="1 more than ___ is ___. 1 less than ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="What number is the arrow pointing to?", svg=NL(0, 10, arrows=[(8, "")], ends_only=True),
             work=fr("The arrow points to {B}."), a="8",
             notes="Start at 0. Count each mark: 1, 2, 3 ... 8. Or count back from 10: 9, 8."),
        dict(wide=True, prompt="What is 1 more than 12?", svg=NL(10, 20, jumps=(12, 1, 1)), work=fr("1 more than 12 is {B}."), a="13",
             notes="Find 12. Make 1 jump forward. Say: “1 more than 12 is 13.”"),
        dict(wide=True, prompt="Some numbers are hidden. Write them.", svg=NL(10, 20, boxes=(15, 16, 17)), a="15, 16, 17",
             notes="Count on from 14: 15, 16, 17. Check: the next number is 18."),
    ],
    wedo=[
        dict(wide=True, prompt="What is 1 less than 12?", svg=NL(10, 20, jumps=(12, -1, 1)), work=fr("1 less than 12 is {B}."), a="11"),
        dict(wide=True, prompt="What number is the arrow pointing to?", svg=NL(10, 20, arrows=[(18, "")], ends_only=True),
             work=fr("The arrow points to {B}."), a="18"),
        dict(wide=True, prompt="Write the missing numbers.", svg=NL(10, 20, boxes=(12, 15, 18)), a="12, 15, 18"),
        dict(wide=True, prompt="Khadija says the arrow points to 7. Circle True or False.", svg=NL(0, 10, arrows=[(9, "")], ends_only=True),
             work=TF, a="False. It points to 9."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=NL(0, 10, boxes=(3, 6, 8)), a="3, 6, 8"),
        dict(stars=1, wide=True, prompt="What is 1 more than 16?", svg=NL(10, 20, arrows=[(16, "")]), work=fr("1 more than 16 is {B}."), a="17"),
        dict(stars=1, prompt="Count the crayons. Write the number.", svg=crayons(8, per=4), work=fr("{B} crayons"), a="8"),
        dict(stars=2, wide=True, prompt="What number is the arrow pointing to?", svg=NL(10, 20, arrows=[(13, "")], ends_only=True),
             work=fr("The arrow points to {B}."), a="13"),
        dict(stars=2, prompt="Count the crayons. Write the number.", svg=crayons(14, per=5), work=fr("{B} crayons"), a="14"),
        dict(stars=2, wide=True, prompt="What is 1 less than 19?", svg=NL(10, 20, arrows=[(19, "")]), work=fr("1 less than 19 is {B}."), a="18"),
        dict(stars=3, wide=True, prompt="Is 13 closer to 10 or to 20? Circle.", svg=NL(10, 20, arrows=[(13, "")]), work=choices([10, 20]), a="10"),
        dict(stars=3, wide=True, prompt="Majid says the arrow points to 16. Circle True or False.",
             svg=NL(10, 20, arrows=[(17, "")], label_list=[10, 15, 20]), work=TF, a="False. It points to 17."),
    ],
    exit=[
        dict(wide=True, prompt="Count the crayons. Write the number.", svg=crayons(9, per=5), work=fr("{B} crayons"), a="9"),
        dict(wide=True, prompt="The arrow points to 14. Write 1 more and 1 less.", svg=NL(10, 20, arrows=[(14, "")]),
             work=frs("1 more is {B}.", "1 less is {B}."), a="15; 13"),
    ],
)
L["student_intro"] = "In this lesson we will use a number line to 20. We find numbers, 1 more and 1 less."
finish_warm(L, WARM4, "Give a ten frame and counters for box 1, a number track for box 2, cubes for box 3 and 4 red and 3 yellow counters for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 9 · Use a number line to 20"
L["guide_url"] = "https://drive.google.com/file/d/1R-snOkvl4l-vHduVTNUPoQvsPDjXZOA-/view"
L["guide"] = guide(
    one="We use a number line to 20: read what an arrow points to, find 1 more (1 jump forward) and 1 less (1 jump back), and find hidden numbers.",
    dnm="each mark is 1. Count the marks (jumps), not the gaps you skip. 1 more is the next number along; 1 less is the number before.",
    model="A big number line 10 to 20 with every number shown, then lines with only the ends labeled; jumps drawn as arcs.",
    avoid="Counting the start mark as a jump; reading the number line from the wrong end; long words.",
    strands=["counting (fluency)", "count to 20 (last week)", "compare (last month)", "addition within 10 (last term)"],
    checks=["10, 11, 12, 13, 14.", "1 more than 15 is 16.", "1 less than 15 is 14."],
    gate="if students cannot say the number after or before within 20, stop. Count forward and back on a number track first.",
    vocab=[("number line", "numbers in order on a line; each mark is 1 more"), ("1 more", "the next number along"),
           ("1 less", "the number before")],
    words=["“Which mark is it on?”", "“1 jump forward is 1 more.”", "“1 jump back is 1 less.”", "“How do you know?”"],
    routine="Find the number, put a finger on it, jump 1 forward (1 more) or 1 back (1 less), say the sentence.",
    route=["Count along a number track 10 to 20.", "The same numbers on a number line: each mark is 1.",
           "Arrow on a mark: count on from the start.", "1 more: 1 jump forward. 1 less: 1 jump back.", "Hidden numbers: count on from the number before."],
    ido_watch=["<b>Counts the start mark as 1:</b> “Put your finger on 0. Jump, then say 1.”",
               "<b>1 less goes forward:</b> “Less is smaller. Jump back.”"],
    talk="Partner A points to the number. Partner B jumps 1 forward or 1 back and says the sentence.",
    wedo_watch=["<b>Agrees with Khadija:</b> “Count the marks from 0 with me.”", "<b>Skips a missing number:</b> “Say every number. Touch every mark.”"],
    stuck="Use a number track with the same numbers. Put a counter on the number and move it.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: 1 more, 1 less, reading an arrow, writing how many. Leave the ★★★ problems until these are secure.",
    exits=["9 crayons.", "1 more is 15; 1 less is 13."],
    show="Show the hidden numbers line (10 to 14, three boxes, 18 to 20). “Which numbers are hidden? How do you know?”",
    stems="“1 more than ___ is ___.” “1 less than ___ is ___.” “The arrow points to ___.” “There are ___ crayons.”",
    support="Number track and number line 0 to 20, counters, a ten frame, crayons to touch and count.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: number line, 1 more and 1 less.",
                      point="The numbers on a number line go in order, 1 more each mark. So 1 jump forward is 1 more, and 1 jump back is 1 less.",
                      ell="Point to the line: “number line”. Jump forward with your hand: “1 more”. Jump back: “1 less”. Students echo.",
                      student="“1 more than 12 is 13.” Choral, partner, alone.",
                      tier2="Walk on a floor number line 10 to 20. Step 1 forward for 1 more.",
                      watch="Students who jump 2 marks. Response: “1 more is 1 jump only.”")

attach(L, {
    "prereq": [
        N("In this problem we fill a number track.", "The numbers go up 1 each box: 10, 11, 12, 13, 14.", ["Say the numbers.", "Write 12 and 14."],
          "Frame: “After 11 comes ___.”", "Point and say each number aloud.", "Writing 21 for 12. Response: “1 ten and 2 ones: 1, 2.”",
          tools=[{"k": "numbertrack", "from": 10, "to": 14}]),
        N("In this problem we find 1 more.", "1 more is the next number we say: 15, 16.", ["Say 15.", "Say the next number: 16."],
          "Frame: “1 more than 15 is ___.”", "Hold up 15 on a track, move 1 forward.", "Writing 14. Response: “More is the next number.”",
          tools=[{"k": "numbertrack", "from": 12, "to": 18, "marker": 15, "hide": [16]}]),
        N("In this problem we find 1 less.", "1 less is the number before: 14, 15.", ["Say 15.", "Say the number before: 14."],
          "Frame: “1 less than 15 is ___.”", "Move 1 back on a track.", "Writing 16. Response: “Less is the number before.”",
          tools=[{"k": "numbertrack", "from": 12, "to": 18, "marker": 15, "hide": [14]}]),
    ],
    "ido": [
        N("In this problem we read an arrow.", "Each mark is 1. From 0, count the marks to the arrow: 8. Or count back from 10: 9, 8.",
          ["Finger on 0.", "Count each mark.", "Stop at the arrow: 8."], "Frame: “The arrow points to ___.”", "Number line with every number for a peek.",
          "Counting 0 as 1. Response: “0 is the start. The first jump is 1.”", say="“Which mark is it on?”", tools=[NT(0, 10, marks=[8])]),
        N("In this problem we find 1 more.", "Find 12. 1 jump forward lands on 13, so 1 more than 12 is 13.", ["Find 12.", "Jump 1 forward.", "Say 13."],
          "Frame: “1 more than 12 is ___.”", "Jump a counter 1 forward.", "Jumping back. Response: “More goes forward.”", tools=[NT(10, 20, marks=[12])]),
        N("In this problem we find hidden numbers.", "After 14 come 15, 16, 17. The next number, 18, checks it.", ["Say the number before the boxes.", "Count on.", "Check with 18."],
          "Frame: “The hidden numbers are ___.”", "Number track under the line.", "Writing 15, 17, 19. Response: “1 more each time.”",
          tools=[NT(10, 20)]),
    ],
    "wedo": [
        N("In this problem we find 1 less.", "Find 12. 1 jump back lands on 11, so 1 less than 12 is 11.", ["Find 12.", "Jump 1 back.", "Say 11."],
          "Frame: “1 less than 12 is ___.”", "Jump a counter back.", "Writing 13. Response: “Less goes back.”", tools=[NT(10, 20, marks=[12])]),
        N("In this problem we read an arrow.", "Only 10 and 20 are shown. Count back from 20: 19, 18. The arrow is on 18.", ["Finger on 20.", "Count back 2 marks.", "18."],
          "Frame: “The arrow points to ___.”", "Write the numbers on the marks.", "Counting on from 10 and losing count. Response: “It is near 20. Count back.”",
          tools=[NT(10, 20, marks=[18])]),
        N("In this problem we write missing numbers.", "Count on along the line: 10, 11, 12 ... Write each number in its box.", ["Count on.", "Write 12, 15, 18."],
          "Frame: “After ___ comes ___.”", "Number track to copy from.", "Writing 21 for 12. Response: “1 ten 2 ones: 12.”", tools=[NT(10, 20)]),
        N("In this problem we check Khadija's idea.", "Count from 0: the arrow is on 9, not 7. 9 is 1 less than 10.", ["Count from 0.", "Or 1 back from 10.", "Circle False."],
          "Frame: “Khadija is wrong. It points to ___.”", "Touch each mark.", "Circling True. Response: “Count the marks with me.”",
          tools=[NT(0, 10, marks=[9])]),
    ],
    "youdo": [
        N("In this problem we write missing numbers.", "Count from 0: 3, 6 and 8 are missing.", ["Count from 0.", "Write each missing number."],
          "Frame: “After ___ comes ___.”", "Number track 0 to 10.", "Writing 4 for 3. Response: “Say every number.”",
          tell="“Say every number as you touch it.”", tools=[NT(0, 10)]),
        N("In this problem we find 1 more.", "16, then 1 jump forward: 17.", ["Find 16.", "Jump forward 1.", "Write 17."], "Frame: “1 more than 16 is ___.”",
          "Counter on 16, jump forward.", "Writing 15. Response: “More goes forward.”", tell="“More goes forward.”", tools=[NT(10, 20, marks=[16])]),
        N("In this problem we count crayons.", "Touch each crayon once and say the numbers. The last number is how many: 8.",
          ["Touch and count.", "Say the last number.", "Write 8."], "Frame: “There are ___ crayons.”", "Cross out each crayon as you count.",
          "Counting a crayon twice. Response: “Touch each one once.”", tell="“Touch each crayon once.”", tools=[{"k": "counters", "n": 8}]),
        N("In this problem we read an arrow.", "From 10, count the marks: 11, 12, 13.", ["Finger on 10.", "Count 3 marks.", "13."],
          "Frame: “The arrow points to ___.”", "Write the numbers on the marks.", "Writing 12. Response: “Count the marks, not the gaps.”",
          tell="“Start at 10.”", tools=[NT(10, 20, marks=[13])]),
        N("In this problem we count more crayons.", "The first 2 rows make 10: 5, 10. Then 11, 12, 13, 14.", ["Count the first 2 rows: 5, 10.", "Count on: 11, 12, 13, 14.", "Write 14."],
          "Frame: “There are ___ crayons.”", "Cross out each crayon as you count.", "Writing 41. Response: “1 ten and 4 ones: 14.”",
          tell="“Count on from 10.”", tools=[{"k": "counters", "n": 14}]),
        N("In this problem we find 1 less.", "19, then 1 jump back: 18.", ["Find 19.", "Jump back 1.", "Write 18."], "Frame: “1 less than 19 is ___.”",
          "Counter on 19, jump back.", "Writing 20. Response: “Less goes back.”", tell="“Less goes back.”", tools=[NT(10, 20, marks=[19])]),
        N("In this problem we find which is closer.", "13 is 3 jumps from 10 and 7 jumps from 20, so 13 is closer to 10.", ["Count jumps to 10: 3.", "Count jumps to 20: 7.", "Circle 10."],
          "Frame: “13 is closer to ___.”", "Count the jumps with a finger.", "Circling 20. Response: “Count the jumps both ways.”",
          tell="“Fewer jumps is closer.”", tools=[NT(10, 20, marks=[13])]),
        N("In this problem we check Majid's idea.", "15 is the middle mark. The arrow is 2 marks after 15: 16, 17.", ["Find 15.", "Count on 2 marks.", "Circle False."],
          "Frame: “Majid is wrong. It points to ___.”", "Write the numbers on the marks.", "Circling True. Response: “Count on from 15.”",
          tell="“Start at 15.”", tools=[NT(10, 20, marks=[17])]),
    ],
    "exit": [
        N("In this problem we count crayons.", "Touch and count: 9 crayons.", ["Count.", "Write 9."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 (a crayon counted twice). Note it.", reveals="Counts a set and writes the numeral.", tools=[{"k": "counters", "n": 9}]),
        N("In this problem we find 1 more and 1 less.", "1 jump forward from 14 is 15. 1 jump back is 13.", ["1 more: 15.", "1 less: 13."],
          "Read the question aloud.", "Read aloud.", "15 and 13 swapped. Note it.", reveals="1 more forward, 1 less back.", tools=[NT(10, 20, marks=[14])]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

TRKT = lambda a, b, **k: dict({"k": "numbertrack", "from": a, "to": b}, **k)
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}


def ARROW(lo, n):
    return [f"Lay number cards {lo} to {lo + 10} in a line.", f"Put a counter on {lo}. Move it 1 card at a time.", f"Stop at the arrow's place: {n}."]


def ARROWV(lo, n):
    return [f"Draw the line {lo} to {lo + 10}.", f"Write a number on every mark from {lo}.", f"Read the number under the arrow: {n}."]


add_support(L, {
    "prereq": [
        S(["Lay number cards 10 to 14; turn 12 and 14 face down.", "Say each number. Turn the cards up."], ["Draw the track 10 to 14.", "Touch each box and say it. Write 12 and 14."], "“1 more each box.”", [TRKT(10, 14, hide=[12, 14])]),
        S(["Slide 15 beads on a rekenrek.", "Slide 1 more: 16."], ["Draw the track 15, ___.", "Jump 1 box forward: 16."], "“1 more is the next number: 16.”", [RK(15), TRKT(12, 18, marker=15, hide=[16])]),
        S(["Slide 15 beads on a rekenrek.", "Slide 1 back: 14."], ["Draw the track ___, 15.", "Jump 1 box back: 14."], "“1 less is the number before: 14.”", [RK(15), TRKT(12, 18, marker=15, hide=[14])]),
    ],
    "ido": [
        S(ARROW(0, 8), ARROWV(0, 8), "“Each mark is 1. Count the jumps from 0: 8.”", [NT(0, 10, marks=[8]), TRKT(0, 10)]),
        S(["Put a counter on 12 on a floor number line.", "Step 1 forward: 13."], ["Draw the line 10 to 20.", "Draw 1 jump from 12 to 13."], "“1 jump forward is 1 more: 13.”", [NT(10, 20, marks=[12], jumps=[[12, 13, "+1"]]), RK(12)]),
        S(["Lay cards 10 to 20; turn 15, 16, 17 face down.", "Count on from 14 and turn each card up."], ["Draw the line.", "Write a number on each blank mark, counting on from 14."], "“After 14 come 15, 16, 17. Then 18 checks it.”", [TRKT(10, 20, hide=[15, 16, 17])]),
    ],
    "wedo": [
        S(["Put a counter on 12 on a floor number line.", "Step 1 back: 11."], ["Draw 1 jump back from 12.", "Write 11."], "“1 jump back is 1 less: 11.”", [NT(10, 20, marks=[12], jumps=[[12, 11, "-1"]]), RK(12)]),
        S(["Lay cards 10 to 20.", "Put a counter on 20. Move back 2 cards: 18."], ARROWV(10, 18), "“It is near 20. Count back: 19, 18.”", [NT(10, 20, marks=[18]), RK(18)]),
        S(["Lay cards 10 to 20; turn 12, 15, 18 face down.", "Count along. Turn each card up."], ["Draw the line.", "Write each number as you count on."], "“Say every number. Touch every mark.”", [TRKT(10, 20, hide=[12, 15, 18])]),
        S(ARROW(0, 9), ["Draw the line 0 to 10.", "Count back 1 from 10: 9."], "“The arrow is 1 before 10: 9, not 7.”", [NT(0, 10, marks=[9])]),
    ],
    "youdo": [
        S(["Lay cards 0 to 10; turn 3, 6, 8 face down.", "Count along and turn each card up."], ["Draw the line.", "Write each number as you count on."], "“Say every number as you touch it.”", [TRKT(0, 10, hide=[3, 6, 8])]),
        S(["Put a counter on 16 on a floor number line.", "Step 1 forward: 17."], ["Draw 1 jump from 16.", "Write 17."], "“1 more goes forward: 17.”", [NT(10, 20, marks=[16], jumps=[[16, 17, "+1"]]), RK(16)]),
        S(["Put 8 crayons in a line.", "Move each one as you count: 8."], ["Draw 8 lines for the crayons.", "Check off each one."], "“Touch each crayon once. The last number is 8.”", [{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}]),
        S(ARROW(10, 13), ARROWV(10, 13), "“From 10: 11, 12, 13.”", [NT(10, 20, marks=[13]), RK(13)]),
        S(["Put 14 crayons in rows: 10 and 4.", "Count the 10, then count on: 11, 12, 13, 14."], ["Draw 2 ten frames: 10 dots and 4 dots.", "Count on from 10: 14."], "“A ten and 4 more is 14.”", [{"k": "tenframe", "count": 14, "frames": 2}, {"k": "counters", "n": 14}]),
        S(["Put a counter on 19 on a floor number line.", "Step 1 back: 18."], ["Draw 1 jump back from 19.", "Write 18."], "“1 less goes back: 18.”", [NT(10, 20, marks=[19], jumps=[[19, 18, "-1"]]), RK(19)]),
        S(["Put a counter on 13 on a 10 to 20 track.", "Jump to 10: 3 jumps. Jump to 20: 7 jumps."], ["Draw the line.", "Draw the jumps to each end. Count them."], "“Fewer jumps is closer: 13 is closer to 10.”", [TRKT(10, 20, marker=13)]),
        S(ARROW(10, 17), ["Draw the line. Find 15 in the middle.", "Count on 2 marks: 16, 17."], "“The arrow is on 17, not 16.”", [NT(10, 20, marks=[15, 17]), RK(17)]),
    ],
    "exit": [
        S(["Put 9 crayons in a line.", "Move each one as you count: 9."], ["Draw 9 lines for the crayons.", "Check off each one."], "“The last number is how many: 9.”", [{"k": "counters", "n": 9}]),
        S(["Put a counter on 14 on a floor number line.", "Step 1 forward: 15. Go back to 14, step 1 back: 13."], ["Draw the line.", "Draw 1 jump forward and 1 jump back from 14."], "“1 more is 15. 1 less is 13.”", [NT(10, 20, marks=[14], jumps=[[14, 15, "+1"], [14, 13, "-1"]]), RK(14)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count counters.", ["Touch each counter.", "Say one number for each.", "Write 9."], "The last number we say is how many: 9. 1 box is empty.",
       "Frame: “There are 9 counters.”", "Put real counters on a ten frame.", "Writing 10. Response: “Count the counters, not the boxes.”", [{"k": "tenframe", "count": 9}],
       S(["Put 9 counters on a ten frame.", "Say 5 for the full row, then 6 to 9."], ["Draw 9 dots on a ten frame.", "Check off each one."], "“1 box is empty: 9.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we find what comes next.", ["Say 11, 12, 13.", "Say the next number: 14.", "Write 14."], "Each box is 1 more: 13, then 14.",
       "Frame: “After 13 comes 14.”", "Point along a number track.", "Writing 41. Response: “1 ten and 4 ones: 14.”", [TRKT(10, 15, hide=[14])],
       S(["Build 13: a ten frame and 3 more.", "Add 1 counter: 14."], ["Draw the track 11 to 14.", "Jump 1 box from 13."], "“1 more than 13 is 14.”", [{"k": "tenframe", "count": 14, "frames": 2}])),
    WG("In this box we find the greater number.", ["Build 8 cubes and 5 cubes.", "Which tower is taller?", "Circle 8."], "8 is greater than 5: 8 cubes make a taller tower.",
       "Frame: “8 is greater than 5.”", "Build the two cube towers.", "Circling 5. Response: “Which has more?”", [{"k": "compare", "a": 8, "b": 5}],
       S(["Build towers of 8 and 5 cubes.", "Stand them side by side."], ["Draw 8 dots and 5 dots in rows.", "Match them. 8 has more."], "“8 is greater than 5.”", [{"k": "compare", "a": 8, "b": 5}])),
    WG("In this box we add 4 and 3.", ["Show 4 fingers.", "Show 3 more.", "Count on from 4: 5, 6, 7."], "Add means put together: 4 and 3 make 7.",
       "Frame: “4 and 3 make 7.”", "Use 4 red and 3 yellow counters.", "Writing 43. Response: “Put them together and count.”", [{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}],
       S(["Put 4 red and 3 yellow counters on a ten frame.", "Count all: 7."], ["Draw 4 dots and 3 dots.", "Count on from 4: 7."], "“4 and 3 make 7.”", [{"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Using a number line to 20: the problem's line with the arrow (or the jump for 1 more / 1 less, the "?" boxes for
# hidden numbers; the lesson's model) first; the 20 bead rekenrek (where the number sits: 10 and some more) or the number
# track (a box for each number, the step before the line) second; counting on from a known mark third.
# Counting crayons: one-to-one counting (planned countmat) and the ten frame.
from lessons import set_best, set_support_tools  # noqa: E402
NL = lambda lo, hi, **k: dict({"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all"}, **k)
Q = lambda *v: [{"at": x, "show": "?", "answer": x} for x in v]
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
TR = lambda lo, hi, **k: dict({"k": "numbertrack", "from": lo, "to": hi}, **k)
ARROW = lambda n, lo=10, hi=20: [dict(NL(lo, hi, marks=Q(n)), labels=[lo, hi]), RK(n), TR(lo, hi, marker=n)]
MORE = lambda n, d: [NL(10, 20, marks=[n] + Q(n + d), jumps=[[n, n + d, "+1" if d > 0 else "−1"]]), RK(n), TR(10, 20, marker=n, hide=[n + d])]
HID = lambda lo, hi, *h: [NL(lo, hi, marks=Q(*h)), TR(lo, hi, hide=list(h)), {"k": "numcards", "from": lo, "to": hi, "hide": list(h)}]
CNT = lambda n: [{"k": "countmat", "n": n, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": n, **({"frames": 2} if n > 10 else {})}, {"k": "counters", "n": n, "rows": 5}]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 9}],
        [TR(10, 15, hide=[14], marker=13), {"k": "tenframe", "count": 14, "frames": 2}, RK(14)],
        [{"k": "compare", "a": 8, "b": 5}, {"k": "cube", "towers": [8, 5]}, NL(0, 10, marks=[5, 8])],
        [{"k": "tenframe", "count": 4, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}, {"k": "fingers", "n": 7}],
    ],
    "prereq": [[TR(10, 14, hide=[12, 14]), NL(10, 14, marks=Q(12, 14)), {"k": "numcards", "from": 10, "to": 14, "hide": [12, 14]}],
               [TR(12, 18, marker=15, hide=[16]), RK(15), NL(10, 20, jumps=[[15, 16, "+1"]])],
               [TR(12, 18, marker=15, hide=[14]), RK(15), NL(10, 20, jumps=[[15, 14, "−1"]])]],
    "ido": [ARROW(8, 0, 10), MORE(12, 1), HID(10, 20, 15, 16, 17)],
    "wedo": [MORE(12, -1), ARROW(18), HID(10, 20, 12, 15, 18), [dict(NL(0, 10, marks=Q(9)), labels=[0, 10]), TR(0, 10, marker=9), {"k": "cube", "n": 9}]],
    "youdo": [HID(0, 10, 3, 6, 8), MORE(16, 1), CNT(8), ARROW(13), CNT(14), MORE(19, -1),
              [NL(10, 20, marks=[10, 13, 20], jumps=[[13, 12, ""], [12, 11, ""], [11, 10, ""]]), TR(10, 20, marker=13), RK(13)],
              [dict(NL(10, 20, marks=[15] + Q(17)), labels=[10, 15, 20]), RK(17), TR(10, 20, marker=17)]],
    "exit": [CNT(9), [NL(10, 20, marks=[14] + Q(13, 15), jumps=[[14, 15, "+1"], [14, 13, "−1"]]), RK(14), TR(10, 20, marker=14, hide=[13, 15])]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "tenframe", "count": 9}),
        ({"k": "tenframe", "count": 14, "frames": 2}, TR(10, 15, hide=[14])),
        ({"k": "cube", "towers": [8, 5]}, {"k": "compare", "a": 8, "b": 5}),
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}),
    ],
    "prereq": [({"k": "numcards", "from": 10, "to": 14, "hide": [12, 14]}, TR(10, 14, hide=[12, 14])), (RK(15), TR(12, 18, marker=15, hide=[16])), (RK(15), TR(12, 18, marker=15, hide=[14]))],
    "ido": [(TR(0, 10), NL(0, 10, marks=[8])), (RK(12), NL(10, 20, marks=[12], jumps=[[12, 13, "+1"]])), (TR(10, 20, hide=[15, 16, 17]), NL(10, 20, marks=Q(15, 16, 17)))],
    "wedo": [(RK(12), NL(10, 20, marks=[12], jumps=[[12, 11, "−1"]])), (RK(18), NL(10, 20, marks=[18])), (TR(10, 20, hide=[12, 15, 18]), NL(10, 20, marks=Q(12, 15, 18))), (TR(0, 10, marker=9), NL(0, 10, marks=[9]))],
    "youdo": [(TR(0, 10, hide=[3, 6, 8]), NL(0, 10, marks=Q(3, 6, 8))), (RK(16), NL(10, 20, marks=[16], jumps=[[16, 17, "+1"]])), ({"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}),
              (RK(13), NL(10, 20, marks=[13])), ({"k": "counters", "n": 14}, {"k": "tenframe", "count": 14, "frames": 2}), (RK(19), NL(10, 20, marks=[19], jumps=[[19, 18, "−1"]])),
              (TR(10, 20, marker=13), NL(10, 20, marks=[10, 13, 20])), (RK(17), NL(10, 20, marks=[15, 17]))],
    "exit": [({"k": "counters", "n": 9}, {"k": "tenframe", "count": 9}), (RK(14), NL(10, 20, marks=[14], jumps=[[14, 15, "+1"], [14, 13, "−1"]]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[13, 14, 15], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'numbertrack', 'from': 10, 'to': 15, 'hide': [14], 'marker': 13}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 5], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'compare', 'a': 8, 'b': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Say the numbers.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 12, 14', tool={'k': 'numbertrack', 'from': 10, 'to': 14, 'hide': [12, 14]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'numbertrack', 'from': 12, 'to': 18, 'marker': 15, 'hide': [16]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'numbertrack', 'from': 12, 'to': 18, 'marker': 15, 'hide': [14]}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': [0, 10], 'marks': [{'at': 8, 'show': '?', 'answer': 8}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[12, 13, 14], answer=13, correct_when='Shows the 13 card: 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [12, {'at': 13, 'show': '?', 'answer': 13}], 'jumps': [[12, 13, '+1']]}),
        dict(mode='say', prompt='Say the answer.', frame='15, 16, ___', correct_when='Says it (or points while the adult says it): 15, 16, 17', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 15, 'show': '?', 'answer': 15}, {'at': 16, 'show': '?', 'answer': 16}, {'at': 17, 'show': '?', 'answer': 17}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [12, {'at': 11, 'show': '?', 'answer': 11}], 'jumps': [[12, 11, '−1']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 18, 19], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': [10, 20], 'marks': [{'at': 18, 'show': '?', 'answer': 18}]}),
        dict(mode='say', prompt='Say the numbers.', frame='12, 15, ___', correct_when='Says it (or points while the adult says it): 12, 15, 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 12, 'show': '?', 'answer': 12}, {'at': 15, 'show': '?', 'answer': 15}, {'at': 18, 'show': '?', 'answer': 18}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It points to 9.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': [0, 10], 'marks': [{'at': 9, 'show': '?', 'answer': 9}]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='3, 6, ___', correct_when='Says it (or points while the adult says it): 3, 6, 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 3, 'show': '?', 'answer': 3}, {'at': 6, 'show': '?', 'answer': 6}, {'at': 8, 'show': '?', 'answer': 8}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [16, {'at': 17, 'show': '?', 'answer': 17}], 'jumps': [[16, 17, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many crayons with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': [10, 20], 'marks': [{'at': 13, 'show': '?', 'answer': 13}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many crayons.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'countmat', 'n': 14, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [19, {'at': 18, 'show': '?', 'answer': 18}], 'jumps': [[19, 18, '−1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [10, 13, 20], 'jumps': [[13, 12, ''], [12, 11, ''], [11, 10, '']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It points to 17.', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': [10, 15, 20], 'marks': [15, {'at': 17, 'show': '?', 'answer': 17}]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many crayons with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'countmat', 'n': 9, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='say', prompt='Say the answer.', frame='15; ___', correct_when='Says it (or points while the adult says it): 15; 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [14, {'at': 13, 'show': '?', 'answer': 13}, {'at': 15, 'show': '?', 'answer': 15}], 'jumps': [[14, 15, '+1'], [14, 13, '−1']]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_LINE = lambda lo, hi, **k: nline(lo, hi, 1, w=680, fs=34, **k)       # the lesson's big number line picture (NL above is now the tool)
_TAP = lambda n, lo, hi: dict(mode='tap', card='number', prompt='Point to the right number.', choices=[n - 1, n, n + 1], answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool=dict(NL(lo, hi, marks=Q(n)), labels=[lo, hi]))
# decision 7: a partly worked We Do 1 (the I Do 1 type): 0 to 4 are already counted (jumps and numbers); students count on to the arrow
add_problem(L, "wedo", dict(wide=True, prompt="What number is the arrow pointing to?", svg=_LINE(0, 10, arrows=[(6, "")], jumps=(0, 1, 4), label_list=[0, 1, 2, 3, 4, 10]),
                            work=fr("The arrow points to {B}."), a="6",
                            notes="Partly worked: 0 to 4 are counted (4 jumps, numbers written). Students count on: 5, 6."),
            dict(intro="In this problem we finish the last step.", point="Each mark is 1. The jumps from 0 to 4 are done. Count on 2 more marks: 5, 6.",
                 steps=["Read the jumps: 1, 2, 3, 4.", "Finger on 4. Count on: 5, 6.", "Students write 6."],
                 say="“We counted to 4. Finger on 4. Count on to the arrow.”", student="“The arrow points to 6.”",
                 ell="Frame: “The arrow points to ___.”", tier2="Put a counter on 4 on a floor number line and step to the arrow.",
                 watch="Writing 5 (counts the 4 mark again). Response: “4 is done. The next mark is 5.”",
                 stuck="Reteach the prerequisite: count on from a number. Put a counter on 4 on a number track and hop: 5, 6.",
                 tools=[NT(0, 10, marks=[6])]),
            S(ARROW(0, 6), ARROWV(0, 6), "“We counted to 4. Count on: 5, 6.”", [NT(0, 10, marks=[6]), TRKT(0, 10)]),
            best=ARROW(6, 0, 10), tools=(TR(0, 10), NL(0, 10, marks=[6])), nopencil=_TAP(6, 0, 10), at=0)
# decision 7: 3 ★ problems of one type in a row (the I Do 1 type: what number is the arrow pointing to?): a new 3 and 11, then 13
move(L, "youdo", 3, 0)
for _at, _n, _lo in ((0, 3, 0), (1, 11, 10)):
    add_problem(L, "youdo", dict(stars=1, wide=True, prompt="What number is the arrow pointing to?", svg=_LINE(_lo, _lo + 10, arrows=[(_n, "")], ends_only=True),
                                 work=fr("The arrow points to {B}."), a=str(_n)),
                dict(intro="In this problem we read an arrow.", point=f"★ From {_lo}, count the marks: {', '.join(str(v) for v in range(_lo + 1, _n + 1))}.",
                     steps=[f"Finger on {_lo}.", f"Count {_n - _lo} marks.", f"{_n}."], tell=f"“Start at {_lo}.”", ell="Frame: “The arrow points to ___.”",
                     tier2="Write the numbers on the marks.", watch=f"Writing {_n + 1} (counts the start mark). Response: “{_lo} is the start. The first jump is {_lo + 1}.”",
                     stuck="Reteach the prerequisite: 1 number for each mark. Put a counter on each mark of a number track and count.", tools=[NT(_lo, _lo + 10, marks=[_n])]),
                S(ARROW(_lo, _n), ARROWV(_lo, _n), f"“Each mark is 1. From {_lo}: {_n}.”", [NT(_lo, _lo + 10, marks=[_n]), RK(_n)]),
                best=ARROW(_n, _lo, _lo + 10), tools=(RK(_n) if _lo else TR(0, 10), NL(_lo, _lo + 10, marks=[_n])), nopencil=_TAP(_n, _lo, _lo + 10), at=_at)
set_stars(L["youdo"][2], 1)     # the arrow on 13 is the third ★
for _i in (3, 4, 5): set_stars(L["youdo"][_i], 2)     # missing numbers, 1 more than 16 and 8 crayons follow as ★★
_MK = "Reteach the prerequisite: 1 number for each mark. Put a counter on each mark of a number track and count."
_MO = "Reteach the prerequisite: 1 more and 1 less. Put a counter on a number track and jump 1 box forward, then 1 box back."
_ON = "Reteach the prerequisite: say the numbers to 20 in order. Walk a floor number track and say each number."
_CT = "Reteach the prerequisite: count objects to 10 with 1 touch each. Move each crayon as you count it."
fill_teacher(L, {
    "prereq": [("“Say the numbers. Which are missing?”", _ON), ("“What is the next number after 15?”", _MO), ("“What is the number before 15?”", _MO)],
    "ido": [(None, _MK), ("“Find 12. 1 jump forward. Where do you land?”", _MO), ("“Say the number before the boxes. Count on.”", _ON)],
    "wedo": [(None, None), ("“Find 12. 1 jump back. Where do you land?”", _MO), ("“It is near 20. Count back.”", _MK),
             ("“Say every number. Touch every mark.”", _ON), ("“Count the marks from 0 with me.”", _MK)],
    "youdo": [(None, None), (None, None), (None, _MK), (None, _ON), (None, _MO), (None, _CT), (None, _CT), (None, _MO), (None, _MK), (None, _MK)],
    "exit": [("“Read it yourself. Touch each crayon once.”", _CT), ("“Read it yourself. 1 jump forward, 1 jump back.”", _MO)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "What number is the arrow pointing to?" problems
