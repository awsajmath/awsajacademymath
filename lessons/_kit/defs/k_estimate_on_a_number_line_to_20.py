"""Kindergarten · Estimate on a number line to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 10 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Estimate = a good guess of where a number goes. Read the 2
ends, find halfway first (10 to 20: 15), then decide which end the number is closer to. A 0 to 10 line above the 10 to
20 line shows 13 sits like 3 and 19 like 9. Estimates may differ: accept a range. Pictures are our own: big number
lines, halfway marks, arrows, a paint spill. Test formats practiced: circle 1 answer, True / False.
K rules: at most 2 frame lines a problem, 4-page sheet. Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, W, choices, pick, kline, kdraw, spill, stack2
from defs._yb18 import wshapes
from defs._yb40 import frames
from defs._k_w09 import tfn, trk

NL = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "labels": "ends"}, **k)
TRK = lambda vals, **k: trk(vals, cell=70, h=66, fs=34, **k)
H = 15  # halfway on 10 to 20

WARM4 = [
    Wm(wq("Circle the triangle.", wshapes("circle", "square", "tri")), "the triangle (on the right)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("Count the counters.", nc(tfn(7, cell=52)), "{B}"), "7", "Count the counters.", "Counting", "fluency"),
    Wm(wq("What is 1 more than 6?", TRK([5, 6, None])), "7", "What is 1 more than 6?", "1 more", "last month"),
    Wm(fr("5 + 3 = {B}"), "8", "5 + 3 = ___", "Addition", "last term"),
]

L = dict(
    id="K_Estimate_on_a_number_line_to_20", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "tenframe", "numcards"],
    grade="Kindergarten",
    title="Estimate on a number line to 20",
    ican="I can estimate where a number goes on a number line to 20.",
    ccss="K.CC.A.3",
    wrm="WRM Year 1 · Spring Block 1 · Step 10",
    prereq=[
        dict(q=wq("Write the missing number.", kline(0, 10, 1, label_list=[0, 5, 10], boxes=(7,), w=420, fs=32)), a="7",
             slide="0, 1, 2, 3, 4, 5, 6, ___, 8, 9, 10"),
        dict(q=wq("Write the number halfway.", kline(0, 10, 1, boxes=(5,), w=420, fs=32)), a="5", slide="What number is halfway between 0 and 10?"),
        dict(q=wq("Is 2 closer to 0 or to 10? Circle.", kline(0, 10, 1, label_list=[0, 2, 10], w=420, fs=32)) + fr(pick("0", "10")), a="0",
             slide="Is 2 closer to 0 or to 10?"),
    ],
    intro=dict(
        vocab=[("estimate", "a good guess"), ("halfway", "the middle of the line"), ("closer to", "nearer to")],
        svg=kline(10, 20, 1, label_list=[10, 15, 20], mid=H, arrows=[(13, "13")]),
        rule="Read the 2 ends. Find halfway. Is the number before or after halfway? Then draw the arrow.",
        stem="___ is halfway. ___ is closer to ___ than ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find halfway on the 10 to 20 line.", svg=kline(10, 20, 1, boxes=(H,)), a="15",
             notes="Read the ends: 10 and 20. Count the marks from each end to the middle: 15. “15 is halfway.”"),
        dict(wide=True, prompt="3 is like 13. 9 is like 19. Draw arrows for 13 and 19 on the bottom line.",
             svg=stack2(kline(0, 10, 1, label_list=[0, 3, 5, 9, 10], arrows=[(3, ""), (9, "")]), kdraw(10, 20, 10, label_list=[10, 15, 20], room=72)),
             a="13 goes under the 3. 19 goes under the 9, close to 20.",
             notes="The lines are the same length. 3 is before halfway, so 13 is before 15. 9 is next to 10, so 19 is next to 20."),
        dict(wide=True, prompt="Draw an arrow to estimate 17.", svg=kdraw(10, 20, 10, label_list=[10, 15, 20], mid=H), a="just after 15, between 15 and 20",
             notes="17 is more than 15, so it is after halfway. It is closer to 15 than to 20."),
    ],
    wedo=[
        dict(wide=True, prompt="Which arrow shows 12? Circle.", svg=kline(10, 20, 10, label_list=[10, 15, 20], mid=H, arrows=[(18.5, "A"), (12, "B")]),
             work=choices(["A", "B"]), a="B"),
        dict(wide=True, prompt="Write 2 numbers between 10 and 15.", svg=kline(10, 20, 1, label_list=[10, 15, 20]), work=fr("{B} and {B}"),
             a="any 2 of 11, 12, 13, 14"),
        dict(wide=True, prompt="Amna says: “The arrow shows 15.” Circle True or False.", svg=kline(10, 20, 10, label_list=[10, 20], arrows=[(12.8, "")]),
             work=TF, a="False. 15 is halfway. The arrow is before halfway: about 13."),
        dict(wide=True, prompt="The arrow is close to 20. What number could it be?", svg=kline(10, 20, 10, label_list=[10, 20], arrows=[(19, "")]),
             work=fr("It could be {B}."), a="about 19 (accept 18 or 19)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Is 19 closer to 10 or to 20? Circle.", svg=kline(10, 20, 1, label_list=[10, 19, 20], mid=H),
             work=fr(pick("10", "20")), a="20"),
        dict(stars=1, wide=True, prompt="Write 2 numbers between 15 and 20.", svg=kline(10, 20, 1, label_list=[10, 15, 20]), work=fr("{B} and {B}"),
             a="any 2 of 16, 17, 18, 19"),
        dict(stars=1, wide=True, prompt="Is 12 closer to 10 or to 20? Circle.", svg=kline(10, 20, 1, label_list=[10, 12, 20], mid=H),
             work=fr(pick("10", "20")), a="10"),
        dict(stars=2, wide=True, prompt="Draw an arrow to estimate 16.", svg=kdraw(10, 20, 10, label_list=[10, 15, 20], mid=H),
             a="just after 15 (between 15 and 20, near 15)"),
        dict(stars=2, wide=True, prompt="Which arrow shows 18? Circle.", svg=kline(10, 20, 10, label_list=[10, 15, 20], mid=H, arrows=[(11, "A"), (14, "B"), (18, "C")]),
             work=choices(["A", "B", "C"]), a="C"),
        dict(stars=2, wide=True, prompt="Estimate the number at the arrow.", svg=kline(10, 20, 10, label_list=[10, 15, 20], mid=H, arrows=[(11, "")]),
             work=fr("It is about {B}."), a="about 11 (accept 11 or 12)"),
        dict(stars=3, wide=True, prompt="Paint covers a number. What could it be?", svg=spill(10, 20, 15.4, 19.6, label_list=[10, 20]),
             work=fr("It could be {B}."), a="16, 17, 18 or 19 (the paint is after halfway, near 20)"),
        dict(stars=3, wide=True, prompt="This line is 0 to 20. Write the number halfway.", svg=kline(0, 20, 1, label_list=[0, 20], boxes=(10,)),
             a="10 (the ends are 0 and 20, so halfway is 10, not 15)"),
    ],
    exit=[
        dict(wide=True, prompt="Which arrow shows 14? Circle.", svg=kline(10, 20, 10, label_list=[10, 15, 20], mid=H, arrows=[(14, "A"), (17.5, "B")]),
             work=choices(["A", "B"]), a="A"),
        dict(wide=True, prompt="Draw an arrow to estimate 18.", svg=kdraw(10, 20, 10, label_list=[10, 15, 20], mid=H),
             a="after 15, close to 20"),
    ],
)
L["student_intro"] = "In this lesson we will estimate where a number goes on a number line. We find halfway first."

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 10 · Estimate on a number line to 20"
L["guide_url"] = "https://drive.google.com/file/d/14vvULQuOQgRFPXNrD-WEKr7ueqNIdq_-/view"
L["guide"] = guide(
    one="We estimate where a number goes by finding halfway first, then the end it is closer to: “15 is halfway. 13 is closer to 10 than 20.”",
    dnm="Find halfway first (10 to 20: 15), then decide which end is closer. An estimate is a good guess: close answers are all right.",
    model="A 10 to 20 line under a matching 0 to 10 line: 13 sits under 3, 19 sits under 9. Halfway marked with a blue dashed line.",
    avoid="Counting every mark (estimate instead). Asking for one exact answer. Saying halfway of 10 to 20 is 5.",
    strands=["shape (last term)", "counting (fluency)", "1 more (last month)", "addition within 10 (last term)"],
    checks=["7 on a 0 to 10 line.", "Halfway on 0 to 10 is 5.", "2 is closer to 0."],
    gate="if children cannot find halfway or say “closer to” on a 0 to 10 line, run the instructional assistant pre-teach first: children in a line, “Who is closer to the door?”",
    vocab=[("estimate", "a good guess"), ("halfway", "the middle of the line"), ("closer to", "nearer to")],
    words=["“What is the start? What is the end?”", "“What number is halfway? How do you know?”", "“Is it closer to 10 or to 20?”",
           "“Use the 0 to 10 line to help you.”"],
    routine="Point to both ends and say them. Find halfway and mark it. Say “before halfway” or “after halfway”. Draw the arrow. Say the stem.",
    route=["Halfway on 0 to 10 is 5.", "Halfway on 10 to 20 is 15: read the ends first.", "Put a 0 to 10 line above: 13 sits under 3, 19 under 9.",
           "Before or after halfway? Closer to which end?", "Draw the arrow and say the stem.", "Only then: what could a hidden number be? (a range)"],
    ido_watch=["<b>Says halfway is 5:</b> “Read the ends: 10 and 20. What is in the middle?”", "<b>Counts every mark:</b> “Estimate. Is it before or after halfway?”"],
    talk="Partner A finds halfway with a finger. Partner B says “before” or “after” and points to the closer end. Swap.",
    wedo_watch=["<b>Says Amna is right:</b> “Where is 15? Is the arrow there?”", "<b>Writes exactly 20:</b> “Close to 20, a little less.”"],
    stuck="Mark only 10, 15 and 20. Ask: “Is it more or less than 15?” Then: “Closer to 10 or 20?”",
    indep="Check every child's first ★ problem within 2 minutes. Read each problem aloud. A 0 to 20 number line on every table.",
    skip="Protect: find halfway, say before or after, draw the arrow. Leave the paint spill and the 0 to 20 line (★★★) until 10 to 20 is secure.",
    exits=["14: picks the arrow just before halfway.", "18: an arrow after 15, close to 20."],
    show="Show an arrow at about 13. “Amna says the arrow shows 15. True or false? How do you know?” False: 15 is halfway and the arrow is before it.",
    stems="“___ is halfway.” “___ is closer to ___ than ___.” “My estimate is about ___.”",
    support="A 0 to 10 line strip, a 0 to 20 number line, number cards, ten frames.",
)
finish_warm(L, WARM4, "Trace each shape with a finger; touch each counter once; say 6, then 1 more on the track; show 5 fingers and 3 more.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, halfway and closer to.",
                      point="We do not count every mark. We find halfway, then see which end the number is closer to. 13 is less than 15, so it is before halfway, closer to 10.",
                      ell="Halfway: 2 hands meet in the middle. Closer to: 1 hand near the other. Echo: “13 is closer to 10.”",
                      student="“15 is halfway. 13 is closer to 10 than 20.” Choral, partner, alone.",
                      tier2="Lay a 0 to 10 strip above the 10 to 20 line. Point to 3, then straight down: 13.",
                      watch="Children who think there is one right answer. Response: “It is a good guess. Close answers are right.”")

attach(L, {
    "prereq": [
        N("In this problem we find a missing number.", "The marks go up by 1: 6, then 7, then 8.", ["Touch each mark from 0.", "Say the numbers.", "Write 7."],
          "Frame: “After 6 comes 7.”", "Put a finger on each mark.", "Writing 8. Response: “Touch every mark. What comes after 6?”", tools=[NL(0, 10, labels="all")]),
        N("In this problem we find halfway.", "Halfway is the middle: 5 steps from 0 and 5 steps from 10.", ["Find both ends.", "Find the middle mark.", "Write 5."],
          "Halfway: 2 hands meet in the middle.", "Fold a 0 to 10 paper strip in half.", "Writing 10. Response: “10 is the end. Where is the middle?”",
          stuck="Gate: run the instructional assistant pre-teach midpoint game first.", tools=[NL(0, 10)]),
        N("In this problem we say which end is closer.", "2 is 2 steps from 0 and 8 steps from 10, so 2 is closer to 0.", ["Find 2.", "Look at 0. Look at 10.", "Circle 0."],
          "Frame: “2 is closer to 0.”", "Jump a finger from 2 to each end and count the jumps.", "Circling 10. Response: “Which end did you reach first?”", tools=[NL(0, 10)]),
    ],
    "ido": [
        N("In this problem we find halfway on 10 to 20.", "The ends are 10 and 20. The middle is 15, not 5: halfway depends on the ends.",
          ["Read the ends: 10 and 20.", "Find the middle mark.", "Write 15."], "Frame: “15 is halfway.”", "Count 5 marks from each end to the middle.",
          "Writing 5. Response: “Read the ends: 10 and 20. What is in the middle?”", say="“What is the start? What is the end?”", tools=[NL(10, 20, labels="all")]),
        N("In this problem we use a 0 to 10 line.", "The 2 lines are the same length. 13 sits under 3 and 19 sits under 9, so 19 is close to 20.",
          ["Find 3 on the top line.", "Go straight down: 13.", "Find 9. Go down: 19."], "Point to 3, then 13: “same place”.",
          "Lay a ruler from the top arrow straight down.", "Putting 19 in the middle. Response: “Where is 9 on the top line?”", tools=[NL(10, 20)]),
        N("In this problem we draw an arrow for 17.", "17 is more than 15, so it goes after halfway. It is closer to 15 than to 20.",
          ["Find halfway: 15.", "17 is more: go right.", "Draw the arrow just after 15."], "Frame: “17 is after halfway.”",
          "Forced choice: before or after 15?", "Drawing the arrow at 20. Response: “Is 17 at the end? It is a little after 15.”", tools=[NL(10, 20, marks=[15])]),
    ],
    "wedo": [
        N("In this problem we choose the arrow for 12.", "12 is less than 15, so it is before halfway, close to 10. That is B.",
          ["Find halfway: 15.", "12 is less: look left.", "Circle B."], "Frame: “12 is closer to 10.”", "Forced choice: near 10 or near 20?",
          "Circling A. Response: “Is 12 more than 15?”", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we write numbers between 10 and 15.", "Between means after 10 and before 15: 11, 12, 13 or 14.",
          ["Find 10 and 15.", "Count the marks in between.", "Write 2 numbers."], "Between: 2 hands, the numbers in the gap.",
          "Count on from 10 on a number track.", "Writing 10 or 15. Response: “Between means in the gap, not the ends.”", tools=[{"k": "numbertrack", "from": 10, "to": 15}]),
        N("In this problem we check Amna.", "15 is halfway. The arrow is before halfway, so it is less than 15: about 13.",
          ["Find halfway in your head: 15.", "Is the arrow there?", "Circle False."], "Frame: “The arrow is before halfway.”",
          "Mark 15 with a finger first.", "Circling True. Response: “Where is 15? Is the arrow there?”", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we estimate near 20.", "The arrow is just before 20, so the number is a little less than 20: about 19.",
          ["Which end is it near? 20.", "A little less than 20.", "Write 19 (or 18)."], "Frame: “It could be 19.”",
          "Count back from 20: 19, 18.", "Writing 20. Response: “Is the arrow on 20? A little less.”", tools=[NL(10, 20)]),
    ],
    "youdo": [
        N("In this problem we say which end is closer.", "19 is after halfway (15) and 1 step from 20, so it is closer to 20.", ["Find 19.", "Is it after 15?", "Circle 20."],
          "Frame: “19 is closer to 20.”", "Jump from 19 to each end and count the jumps.", "Circling 10. Response: “Which end do you reach first?”",
          tell="“Look at halfway first.”", tools=[NL(10, 20, marks=[15, 19])]),
        N("In this problem we write numbers between 15 and 20.", "Between 15 and 20: 16, 17, 18 or 19.", ["Find 15 and 20.", "Look at the gap.", "Write 2 numbers."],
          "Frame: “16 is between 15 and 20.”", "Number track from 15 to 20.", "Writing 15 or 20. Response: “Not the ends: in between.”",
          tell="“Between means in the gap.”", tools=[{"k": "numbertrack", "from": 15, "to": 20}]),
        N("In this problem we say which end is closer.", "12 is before halfway (15), so it is closer to 10.", ["Find 12.", "Is it before 15?", "Circle 10."],
          "Frame: “12 is closer to 10.”", "Jump from 12 to each end and count.", "Circling 20. Response: “Is 12 more than 15?”",
          tell="“Look at halfway first.”", tools=[NL(10, 20, marks=[12, 15])]),
        N("In this problem we draw an arrow for 16.", "16 is just after 15, so the arrow goes just right of halfway.", ["Find 15.", "16 is 1 more.", "Draw the arrow just after 15."],
          "Frame: “16 is just after halfway.”", "Forced choice: before or after 15?", "Drawing it at 20. Response: “16 is just 1 more than 15.”",
          tell="“Find 15 first.”", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we choose the arrow for 18.", "18 is after 15 and close to 20, so it is C.", ["Find halfway.", "18 is after it.", "Circle C."],
          "Frame: “18 is closer to 20.”", "Cover the arrows before 15.", "Circling B. Response: “Is 18 more or less than 15?”",
          tell="“Look at halfway first.”", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we estimate the arrow.", "The arrow is just after 10, so it is about 11.", ["Which end is it near? 10.", "A little more.", "Write 11."],
          "Frame: “It is about 11.”", "Count on from 10: 11, 12.", "Writing 10. Response: “Is it on 10? A little more.”",
          tell="“Which end is the arrow near?”", tools=[NL(10, 20)]),
        N("In this problem we find a hidden number.", "The paint is after halfway, near 20, so the number could be 16, 17, 18 or 19.",
          ["Find halfway: 15.", "The paint is after it.", "Write a number from 16 to 19."], "Frame: “It could be 17.”",
          "Mark 15 first, then count on.", "Writing 12. Response: “Is the paint before or after halfway?”", tell="“Many answers are right.”",
          reveals="Gives a range using halfway.", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we use a 0 to 20 line.", "The ends are 0 and 20 now, so halfway is 10, not 15.", ["Read the ends: 0 and 20.", "Find the middle.", "Write 10."],
          "Frame: “10 is halfway.”", "Fold a 0 to 20 strip in half.", "Writing 15. Response: “Read the ends. What is in the middle of 0 and 20?”",
          tell="“Read the ends first.”", reveals="Halfway depends on the ends.", tools=[NL(0, 20)]),
    ],
    "exit": [
        N("In this problem we choose the arrow for 14.", "14 is less than 15, so it is just before halfway: A.", ["Find halfway: 15.", "14 is 1 less: just before it.", "Circle A."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling B. Note it.", reveals="Uses halfway to place a number.", tools=[NL(10, 20, marks=[15])]),
        N("In this problem we estimate 18.", "18 is after halfway and close to 20.", ["Find 15.", "18 is more: go right.", "Draw the arrow near 20."], "Read the question aloud.", "Read aloud.",
          "Arrow before 15. Note it.", reveals="Uses halfway to estimate.", tools=[NL(10, 20, marks=[15])]),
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

RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
NTR = lambda a, b, **k: dict({"k": "numbertrack", "from": a, "to": b}, **k)
FOLD = "Fold a 10 to 20 paper strip in half. The fold is 15."
add_support(L, {
    "prereq": [
        S(["Lay number cards 0 to 10 in a line; turn 7 face down.", "Count along the cards: 6, then 7."], ["Draw the line 0 to 10.", "Touch each mark from 0. Write 7."], "“Each mark is 1 more.”", [NTR(0, 10, hide=[7])]),
        S(["Fold a 0 to 10 paper strip in half.", "Open it. The fold is on 5."], ["Draw the line 0 to 10.", "Count 5 marks from each end. They meet at 5."], "“Halfway is the middle: 5 steps from each end.”", [NL(0, 10, labels="all"), RK(5)]),
        S(["Put a counter on 2 on a 0 to 10 track.", "Jump to 0: 2 jumps. Jump to 10: 8 jumps."], ["Draw the line.", "Draw the jumps to each end. Count them."], "“Fewer jumps means closer: 2 is closer to 0.”", [NTR(0, 10, marker=2)]),
    ],
    "ido": [
        S([FOLD, "Lay number cards 10 to 20 under it."], ["Draw the line 10 to 20.", "Count 5 marks from each end. They meet at 15."], "“The ends are 10 and 20. The middle is 15.”", [NL(10, 20, labels="all"), RK(15)]),
        S(["Lay a 0 to 10 strip on top of a 10 to 20 strip, same length.", "Put a finger on 3, slide down: 13. Do it for 9: 19."], ["Draw both lines, one under the other.", "Draw a straight line down from 3 and from 9."],
          "“13 sits like 3. 19 sits like 9, next to the end.”", [NL(0, 10, marks=[3, 9]), NL(10, 20, marks=[13, 19])]),
        S([FOLD, "Put a counter just right of the fold for 17."], ["Draw the line with 15 in the middle.", "17 is more: draw the arrow just after 15."], "“17 is more than 15, so it goes after halfway.”", [NL(10, 20, marks=[15, 17]), RK(17)]),
    ],
    "wedo": [
        S(["Slide 12 beads on a 20-bead rekenrek.", "See: 10 and 2, near the 10 end."], ["Draw the line with 15 in the middle.", "12 is less: look before 15."], "“12 is before halfway, close to 10: B.”", [RK(12), NL(10, 20, marks=[15])]),
        S(["Lay cards 10 and 15 with a gap.", "Fill the gap with cards 11, 12, 13, 14."], ["Draw the line 10 to 15.", "Write a number on 2 marks in the gap."], "“Between means in the gap, not the ends.”", [NTR(10, 15, hide=[11, 12, 13, 14])]),
        S([FOLD, "Put a counter where the arrow is: before the fold."], ["Draw the line. Mark 15 in the middle.", "Is the arrow on 15? No: before it."], "“The arrow is before 15, so it is less: about 13.”", [NL(10, 20, marks=[15, 13])]),
        S(["Slide 19 beads on a rekenrek.", "See: 1 short of 20."], ["Draw the line.", "Count back 1 mark from 20: 19."], "“Close to 20, a little less: about 19.”", [RK(19), NL(10, 20, marks=[19])]),
    ],
    "youdo": [
        S(["Put a counter on 19 on a 10 to 20 track.", "Jump to 20: 1 jump. Jump to 10: 9 jumps."], ["Draw the line with 15 in the middle.", "19 is after 15, next to 20."], "“1 jump to 20, so 19 is closer to 20.”", [NTR(10, 20, marker=19)]),
        S(["Lay cards 15 and 20 with a gap.", "Fill the gap: 16, 17, 18, 19."], ["Draw the line 15 to 20.", "Write a number on 2 marks in the gap."], "“Between 15 and 20 means 16, 17, 18 or 19.”", [NTR(15, 20, hide=[16, 17, 18, 19])]),
        S(["Put a counter on 12 on a 10 to 20 track.", "Jump to 10: 2 jumps. Jump to 20: 8 jumps."], ["Draw the line with 15 in the middle.", "12 is before 15."], "“12 is before halfway, so it is closer to 10.”", [NTR(10, 20, marker=12)]),
        S([FOLD, "Put a counter just right of the fold: 16."], ["Mark 15 in the middle.", "16 is 1 more: draw the arrow just after 15."], "“16 is just 1 more than halfway.”", [NL(10, 20, marks=[15, 16])]),
        S(["Slide 18 beads on a rekenrek: 10 and 8.", "8 of the second 10: near the end."], ["Draw the line. Mark 15.", "Look after 15 near 20: C."], "“18 is after 15, close to 20.”", [RK(18), NL(10, 20, marks=[15])]),
        S(["Slide 11 beads on a rekenrek: 10 and 1.", "Just 1 past 10."], ["Draw the line.", "Count on 1 mark from 10: 11."], "“The arrow is near 10, a little more: about 11.”", [RK(11), NL(10, 20, marks=[11])]),
        S([FOLD, "Cover 16 to 19 with paper: the paint."], ["Draw the line. Mark 15.", "The paint is after 15: write a number from 16 to 19."], "“Many answers are right: 16, 17, 18 or 19.”", [NL(10, 20, marks=[15])]),
        S(["Fold a 0 to 20 strip in half.", "The fold is 10, not 15."], ["Draw the line 0 to 20.", "Count 10 marks from each end. They meet at 10."], "“Halfway depends on the ends: 0 and 20 meet at 10.”", [NL(0, 20, labels="all"), RK(10)]),
    ],
    "exit": [
        S([FOLD, "Put a counter just before the fold: 14."], ["Draw the line. Mark 15.", "14 is 1 less: just before 15."], "“14 is just before halfway.”", [NL(10, 20, marks=[15, 14])]),
        S(["Slide 18 beads on a rekenrek.", FOLD], ["Mark 15.", "Draw the arrow after 15, near 20."], "“18 is more than 15 and close to 20.”", [RK(18), NL(10, 20, marks=[15])]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we find the triangle.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 3 sides."], "A triangle has 3 straight sides and 3 corners.",
       "Frame: “This is a triangle.”", "Trace each shape with a finger.", "Circling the square. Response: “Count the sides: 3 or 4?”",
       [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
       S(["Hold a circle, square and triangle block.", "Count the sides of each."], ["Draw a triangle.", "Number its 3 sides."], "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    WG("In this box we count counters.", ["Touch each counter.", "Say one number for each.", "Write 7."], "The last number we say is how many: 7. A full row is 5, and 2 more.",
       "Frame: “There are 7 counters.”", "Put real counters on a ten frame.", "Counting the empty boxes. Response: “Count only the counters.”", [{"k": "tenframe", "count": 7}],
       S(["Put 7 counters on a ten frame.", "Say 5 for the full row, then 6, 7."], ["Draw 7 dots on a ten frame.", "Check off each one."], "“5 and 2 more is 7.”", [{"k": "tenframe", "count": 7}])),
    WG("In this box we find 1 more than 6.", ["Find 6 on the track.", "Step on 1 box.", "Write 7."], "1 more is the next number: 7.",
       "Frame: “1 more than 6 is 7.”", "Add 1 cube to a tower of 6.", "Writing 5. Response: “More is bigger. Step on.”", [NTR(4, 8, marker=6, hide=[7])],
       S(["Build a tower of 6 cubes.", "Add 1. Count: 7."], ["Draw 6 dots and 1 more.", "Count all: 7."], "“1 more makes 1 bigger.”", [{"k": "objects", "kind": "cube", "n": 6}])),
    WG("In this box we add 5 and 3.", ["Show 5 fingers.", "Show 3 more.", "Count on from 5: 6, 7, 8."], "Add means put together: 5 and 3 make 8.",
       "Frame: “5 and 3 make 8.”", "Use 5 red and 3 yellow counters on a ten frame.", "Writing 53. Response: “Put them together and count.”",
       [{"k": "tenframe", "count": 8}, {"k": "fingers", "n": 8}],
       S(["Put 5 red and 3 yellow counters on a ten frame.", "Count all: 8."], ["Draw 5 dots and 3 dots.", "Count all: 8."], "“5 and 3 make 8 in all.”", [{"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}, {"k": "tenframe", "count": 6}],
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 7}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "ends"}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "ends"}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 2}, {"k": "rekenrek", "beads": 20, "show": 2}],
    ],
    "ido": [
        [{"k": "numberline", "from": 10, "to": 20, "labels": "all"}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends"}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 13}, {"k": "rekenrek", "beads": 20, "show": 13}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 17}, {"k": "rekenrek", "beads": 20, "show": 17}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "numbertrack", "from": 10, "to": 15}, {"k": "numberline", "from": 10, "to": 15, "labels": "all"}, {"k": "numcards", "from": 10, "to": 15}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends"}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": "?", "at": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15, 19]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 19}, {"k": "rekenrek", "beads": 20, "show": 19}],
        [{"k": "numbertrack", "from": 15, "to": 20}, {"k": "numberline", "from": 15, "to": 20, "labels": "all"}, {"k": "numcards", "from": 15, "to": 20}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [12, 15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 16}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 18}, {"k": "rekenrek", "beads": 20, "show": 18}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends"}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": "?", "at": 11}, {"k": "rekenrek", "beads": 20, "show": 11}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 16}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "ends"}, {"k": "estimateline", "from": 0, "to": 20, "half": True, "ticks": "none", "n": 0}, {"k": "rekenrek", "beads": 20, "show": 0}],
    ],
    "exit": [
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 18}, {"k": "rekenrek", "beads": 20, "show": 18}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}),
        ({"k": "cube", "n": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "tenframe", "count": 5, "count2": 3}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 3]}),
    ],
    "prereq": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}),
        ({"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "labels": "ends"}),
        ({"k": "numbertrack", "from": 0, "to": 10}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 2}),
    ],
    "ido": [
        ({"k": "numcards", "from": 9, "to": 21}, {"k": "numberline", "from": 10, "to": 20, "labels": "all"}),
        ({"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 13}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends"}),
        ({"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
    ],
    "wedo": [
        ({"k": "rekenrek", "beads": 20, "show": 12}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "numcards", "from": 10, "to": 15}, {"k": "numbertrack", "from": 10, "to": 15}),
        ({"k": "countmat", "n": 10, "kind": "counter", "layout": "line"}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "rekenrek", "beads": 20, "show": 20}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends"}),
    ],
    "youdo": [
        ({"k": "numbertrack", "from": 10, "to": 20}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15, 19]}),
        ({"k": "numcards", "from": 15, "to": 20}, {"k": "numbertrack", "from": 15, "to": 20}),
        ({"k": "numbertrack", "from": 10, "to": 20}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [12, 15]}),
        ({"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "rekenrek", "beads": 20, "show": 18}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "rekenrek", "beads": 20, "show": 11}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends"}),
        ({"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 16}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "estimateline", "from": 0, "to": 20, "half": True, "ticks": "none", "n": 0}, {"k": "numberline", "from": 0, "to": 20, "labels": "ends"}),
    ],
    "exit": [
        ({"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
        ({"k": "rekenrek", "beads": 20, "show": 18}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the triangle.', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 3, 'to': 10, 'hide': [7], 'marker': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'ends'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[0, 10], answer=0, correct_when='Points to or taps 0: 0', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'ends'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'all'}),
        dict(mode='point', prompt='Point to where 13 and 19 go on the line.', correct_when='Points to 13 just after 10 and 19 close to 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends'}),
        dict(mode='build', prompt='Put a counter on the line to show 17.', correct_when='Builds it: just after 15, between 15 and 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the arrow that shows 12.', at=2, correct_when='Points to B', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='say', prompt='Say the numbers.', frame='any 2 of 11, 12, 13, ___', correct_when='Says it (or points while the adult says it): any 2 of 11, 12, 13, 14', tool={'k': 'numbertrack', 'from': 10, 'to': 15}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 15 is halfway. The arrow is before halfway: about 13.', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: about 19 (accept 18 or 19)', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15, 19]}),
        dict(mode='say', prompt='Say the numbers.', frame='any 2 of 16, 17, 18, ___', correct_when='Says it (or points while the adult says it): any 2 of 16, 17, 18, 19', tool={'k': 'numbertrack', 'from': 15, 'to': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [12, 15]}),
        dict(mode='build', prompt='Put a counter on the line to show 16.', correct_when='Builds it: just after 15 (between 15 and 20, near 15)', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='point', prompt='Point to the arrow that shows 18.', at=3, correct_when='Points to C', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: about 11 (accept 11 or 12)', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends'}),
        dict(mode='say', prompt='Tell me: what could it be?', frame='16, 17, 18 or ___', correct_when='Says it (or points while the adult says it): 16, 17, 18 or 19 (the paint is after halfway, near 20)', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 (the ends are 0 and 20, so halfway is 10, not 15)', tool={'k': 'numberline', 'from': 0, 'to': 20, 'labels': 'ends'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the arrow that shows 14.', at=1, correct_when='Points to A', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
        dict(mode='build', prompt='Put a counter on the line to show 18.', correct_when='Builds it: after 15, close to 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 3 type, draw an arrow to estimate): halfway and "before or after" are done; students draw the arrow
add_problem(L, "wedo", dict(wide=True, prompt="Draw an arrow to estimate 13.", svg=kdraw(10, 20, 10, label_list=[10, 15, 20], mid=H),
                            work=fr("15 is halfway.") + fr("13 is less than 15. It goes before halfway."), a="before 15, between 10 and 15",
                            notes="Partly worked: halfway (15) is found, and 13 is before halfway. Students draw the arrow between 10 and 15."),
            dict(intro="In this problem we finish the last step.", point="15 is halfway. 13 is less than 15, so the arrow goes before halfway, between 10 and 15.",
                 steps=["Read the first line: 15 is halfway.", "Read the second line: 13 goes before halfway.", "Students draw the arrow between 10 and 15."],
                 say="“15 is halfway. 13 is less. Before or after 15? Draw your arrow.”", student="“13 is closer to 10 than 20.”",
                 ell="Frame: “___ is before halfway.”", tier2="Lay a 0 to 10 strip on top: 3 on the top line, straight down to 13.",
                 watch="Drawing the arrow after 15. Response: “Is 13 more or less than 15?”",
                 stuck="Reteach the prerequisite: halfway on 0 to 10. Fold a 0 to 10 strip in half: the fold is 5.", tools=[NL(10, 20, marks=[15])]),
            S([FOLD, "Put a counter before the fold for 13."], ["Draw the line with 15 in the middle.", "13 is less: draw the arrow before 15."],
              "“13 is less than 15, so it goes before halfway.”", [NL(10, 20, marks=[15, 13]), RK(13)]),
            best=[{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 13}, {"k": "rekenrek", "beads": 20, "show": 13}],
            tools=({"k": "rekenrek", "beads": 20, "show": 13}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15]}),
            nopencil=dict(mode='build', prompt='Put a counter on the line to show 13.', correct_when='Builds it: before 15, between 10 and 15',
                          tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15]}),
            at=0)
# decision 7: 3 ★ of one type in a row ("Is ___ closer to 10 or to 20? Circle."): 19, 12 and a new 17
move(L, "youdo", 2, 1)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Is 17 closer to 10 or to 20? Circle.", svg=kline(10, 20, 1, label_list=[10, 17, 20], mid=H),
                             work=fr(pick("10", "20")), a="20"),
            dict(intro="In this problem we say which end is closer.", point="★ 17 is after halfway (15), so it is closer to 20.", steps=["Find 17.", "Is it after 15?", "Circle 20."],
                 tell="“Look at halfway first.”", ell="Frame: “17 is closer to 20.”", tier2="Jump from 17 to each end and count the jumps.",
                 watch="Circling 10. Response: “Is 17 before or after 15?”",
                 stuck="Reteach the prerequisite: closer on 0 to 10. Jump from 2 to each end: 2 jumps to 0, 8 jumps to 10. Fewer jumps is closer.",
                 tools=[NL(10, 20, marks=[15, 17])]),
            S(["Put a counter on 17 on a 10 to 20 track.", "Jump to 20: 3 jumps. Jump to 10: 7 jumps."], ["Draw the line with 15 in the middle.", "17 is after 15."],
              "“3 jumps to 20, so 17 is closer to 20.”", [NTR(10, 20, marker=17)]),
            best=[{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15, 17]}, {"k": "estimateline", "from": 10, "to": 20, "half": True, "ticks": "none", "n": 17}, {"k": "rekenrek", "beads": 20, "show": 17}],
            tools=({"k": "numbertrack", "from": 10, "to": 20, "marker": 17}, {"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [15, 17]}),
            nopencil=dict(mode='tap', card='number', prompt='Point to the closer end.', choices=[10, 20], answer=20, correct_when='Points to or taps 20: 20',
                          tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [15, 17]}),
            at=2)
_H = "Reteach the prerequisite: halfway on 0 to 10. Fold a 0 to 10 strip in half: the fold is 5."
_C = "Reteach the prerequisite: closer on 0 to 10. Jump from 2 to each end: 2 jumps to 0, 8 jumps to 10. Fewer jumps is closer."
_O = "Reteach the prerequisite: count 10 to 20 on a number track, finger on each box."
fill_teacher(L, {
    "prereq": [("“Touch each mark. What comes after 6?”", _O), ("“Where do the 2 halves meet?”", None), ("“Jump to each end. Which is fewer jumps?”", _H)],
    "ido": [(None, _H), ("“3 on the top line. Go straight down. What is under it?”", _H), ("“Is 17 before or after halfway?”", _C)],
    "wedo": [(None, None), ("“Is 12 more or less than 15?”", _C), ("“Between means in the gap.”", _O), ("“Where is 15? Is the arrow there?”", _H),
             ("“Which end is the arrow near?”", _C)],
    "youdo": [(None, _C), (None, _C), (None, None), (None, _O), (None, _H), (None, _C), (None, _C), (None, _H), (None, _H)],
    "exit": [("“Read it yourself. Find halfway first.”", _H), ("“Read it yourself. Find halfway first.”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "closer to 10 or to 20" problems
