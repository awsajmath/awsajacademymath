"""Kindergarten · Count in 5s.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 3 teaching slides, worksheet, TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). A group of 5 is counted as one “5”: 5, 10, 15, 20 ... Each new
group adds 5 more; numbers we say when counting in 5s end in 5 or 0. Count on and back in 5s on tracks and a hundred
square window. No × symbol and no word "times". Test formats: circle 1 answer (a, b, c), True / False, Yes / No.
Pictures are our own: hands of 5 fingers, ten frames filled in 5s, groups of 5 objects, number tracks, hundred square
windows with the 5s shaded. Year build yb63."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, ringed, rows_of, mc, fin, N, guide,
                        learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w09 import tfn, trk, hwin
from defs._yb57 import ring_rows
from defs._k_picfix import hands_row


def hands(n, s=0.62, gap=14, per=None, nums=None, fs=26):
    """picture fixes (4 Dec): n open hands (5 fingers each) from the approved hand set, the thumb clearly out to
    the side, light, brown and dark brown mixed."""
    return hands_row([5] * n, s=150 * s, gap=gap, nums=nums, fs=fs)

TRK = lambda vals: trk(vals, cell=70, h=62, fs=30)
HS = lambda a, b: {"k": "hundred", "window": [a, b], "multiples": 5}
FING = lambda n: {"k": "fingers", "n": n}
NL5 = lambda a, b: {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[x, x + 5, "+5"] for x in range(a, b, 5)]}
STEM = "There are ___ groups of 5. There are ___ in all."
GRP = lambda: fr("{B} in all")

W4, WARM = w4([
    dict(q=f'Count in 2s.{vis(TRK([2, 4, 6, None]))}', a="8", slide="Count in 2s: 2, 4, 6, ___", strand="Count in 2s", when="last week"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (in the middle)"),
    wcmp("greater", [17, 13], 17),
    wtrack("Count in 10s.", [10, 20, 30, None], 40, strand="Count in 10s", when="fluency"),
])

L = dict(
    id="K_Count_in_5s", warm_h=30, check_h=48,
    tools=["fingers", "hundred", "tenframe", "numberline"],
    grade="Kindergarten",
    title="Count in 5s",
    ican="I can count in 5s.",
    ccss="2.NBT.A.2",
    wrm="WRM Year 1 · Summer Block 1 · Step 3",
    student_intro="In this lesson we will count in 5s: 5, 10, 15, 20.",
    warm4=W4, warm=WARM, warm_domains=["Count in 2s", "Shape", "Compare", "Count in 10s"],
    prereq=[
        dict(q=f'Count the fingers.{vis(hands(1, s=0.9))}{big("{B}")}', a="5", slide="How many fingers on 1 hand?"),
        dict(q=f'Count in 10s.{vis(TRK([10, 20, None]))}', a="30", slide="Count in 10s: 10, 20, ___"),
        dict(q=f'Count the dots.{vis(tfn(10, cell=40))}{big("{B}")}', a="10", slide="Count the dots in the ten frame."),
    ],
    intro=dict(
        vocab=[("count in 5s", "say 5, 10, 15, 20: one 5 at a time"), ("groups of 5", "sets with 5 in each"),
               ("in all", "all of them, the whole amount")],
        svg=hands(4, s=0.8, nums=["5", "10", "15", "20"], fs=30),
        rule="Do not count 1 by 1. Count each group of 5: 5, 10, 15, 20.",
        stem=STEM,
    ),
    ido=[
        dict(prompt="Count the fingers in 5s.", svg=hands(3, s=0.85, nums=["5", None, None], fs=32), a="10, 15",
             notes="1 hand is 5. 2 hands: 10. 3 hands: 15. Point to each hand as you say the number."),
    ],
    wedo=[
        dict(prompt="Count the counters in 5s.", svg=tfn(15, cell=44, per=2), work=GRP(), a="15",
             notes="Each row of a ten frame is 5. Count the rows: 5, 10, 15."),
        dict(prompt="Write the missing numbers.", svg=TRK([5, 10, None, 20, None]), a="15, 25",
             notes="Count in 5s along the track: 5, 10, 15, 20, 25."),
        dict(prompt="Count back in 5s.", svg=TRK([30, 25, None, 15, None]), a="20, 10",
             notes="Counting back, each number is 5 less: 30, 25, 20, 15, 10."),
        dict(prompt="Jassim counts in 5s: 5, 10, 15, 21. Circle True or False: Jassim is right.", work=TF,
             a="False. After 15 comes 20. 5s end in 5 or 0.", notes="Show the hundred square with the 5s shaded. 21 is not shaded."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the fingers in 5s.", svg=hands(4, s=0.75, nums=["5", None, None, None], fs=30), a="10, 15, 20"),
        dict(stars=1, prompt="Write the missing numbers.", svg=TRK([5, 10, 15, None, None]), a="20, 25"),
        dict(stars=1, prompt="Count the apples in 5s.", svg=ring_rows([5, 5, 5], "apple", s=56, vgap=16), work=GRP(), a="15"),
        dict(stars=2, prompt="Count the counters in 5s.", svg=tfn(25, cell=34, per=3), work=GRP(), a="25"),
        dict(stars=2, prompt="Count back in 5s.", svg=TRK([50, 45, None, None, 30]), a="40, 35"),
        dict(stars=2, prompt="Which number do we say when we count in 5s? Circle 1 answer.", work=mc(["23", "30", "34"]), a="b) 30"),
        dict(stars=3, prompt="Color the 5s.", svg=hwin(1, rows=3, cols=10, cell=46, fs=22), a="5, 10, 15, 20, 25, 30"),
        dict(stars=3, prompt="5 hands. How many fingers? Count in 5s.", svg=hands(5, s=0.6), work=GRP(), a="25"),
    ],
    exit=[
        dict(wide=True, prompt="Write the missing numbers.", svg=TRK([10, 15, None, 25, None]), a="20, 30"),
        dict(wide=True, prompt="Count the stars in 5s.", svg=ring_rows([5, 5, 5, 5], "star", s=54, vgap=16), work=GRP(), a="20"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 3 · Count in 5s"
L["guide_url"] = "https://drive.google.com/file/d/1J1aHu6R09CA6bCIHTYCTdiQmK-4YAI0B/view"
L["guide"] = guide(
    one="A group of 5 is counted as one “5”: 5, 10, 15, 20, and every number we say ends in 5 or 0: “There are ___ groups of 5. There are ___ in all.”",
    dnm="count the groups of 5, not 1 by 1. Each new group adds 5 more.",
    model="Hands (5 fingers), ten frame rows of 5, then a hundred square with the 5s shaded.",
    avoid="The × symbol and the word “times” (later).",
    strands=["count in 2s (last week)", "shapes (last term)", "compare numbers (last month)", "count in 10s (fluency)"],
    checks=["1 hand is 5 fingers.", "Count in 10s: 10, 20, 30.", "A full ten frame is 10."],
    gate="if a child cannot count in 2s or 10s, do the WRM starter first (2, 4, 6 ... and 10, 20, 30 ...) before 5s.",
    vocab=[("count in 5s", "say 5, 10, 15, 20: one 5 at a time"), ("groups of 5", "sets with 5 in each"),
           ("in all", "all of them, the whole amount")],
    words=["“How many in each group? Yes, 5.”", "“Don't count them all. Count in 5s: 5, 10, 15.”",
           "“One more group of 5. How many now?”", "“What do all these numbers end in?”"],
    routine="See the group, touch it, say the 5s number, write it.",
    route=["Hold up 1 hand: 5. 2 hands: 10.", "Point to each group and count in 5s.", "Say the stem: groups of 5, in all.",
           "Shade the 5s on a hundred square: they end in 5 or 0.", "Fill missing numbers forwards, then backwards."],
    ido_watch=["<b>Counts 1 by 1:</b> “Count the whole hand: 5.”", "<b>Says 16 after 15:</b> “One more GROUP of 5.”"],
    talk="Partner A taps each group; partner B says the 5s number. Swap.",
    wedo_watch=["<b>Counting back adds 5:</b> “Back means 5 less.”", "<b>Agrees with Jassim:</b> “Look at the last digit. Does 21 end in 5 or 0?”"],
    stuck="Count 3 hands to 15 together, then carry on.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: count on in 5s to 25 with hands and tracks. Leave counting back and the hundred square until counting on is secure.",
    exits=["10, 15, 20, 25, 30: counts on in 5s.", "4 groups of 5 is 20: counts groups."],
    show="Show Jassim's count 5, 10, 15, 21. “What went wrong?” (After 15 comes 20.)",
    stems=STEM + " “The numbers end in 5 or 0.”",
    support="Hands, ten frames, a hundred square, number tracks, counters.",
)
L["warm_guide"] = warm_guide(["count in 2s", "shapes", "compare numbers", "count in 10s"],
                             "Use a number track for boxes 1 and 4; trace each shape for box 2; find both numbers on a track for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will count in 5s.",
    point="Each hand is one group of 5, so we count the hands, not the fingers: 5, 10, 15, 20. Each group adds 5 more.",
    ell="Pre-teach count in 5s, groups of 5, in all. Hold up a hand: “a group of 5”. Chorus 5, 10, 15, 20.",
    student="“There are 4 groups of 5. There are 20 in all.” Choral, partner, alone.",
    tier2="Real hands first (students hold up hands in a line), then the picture, then the numbers.",
    watch="Students who count every finger. Response: “Count the whole hand: 5.”")

fin(L, {
    "prereq": [
        N("In this problem we count fingers.", "1 hand has 5 fingers.", ["Touch each finger.", "Say 5.", "Write 5."], "Hold up a hand: “5”.",
          "Students count their own fingers.", "Writing 4 (missing the thumb). Response: “Touch the thumb too.”", tools=[FING(5)]),
        N("In this problem we count in 10s.", "Each jump is 10 more: 10, 20, 30.", ["Say 10, 20.", "Next: 30.", "Write 30."], "Chorus the 10s.",
          "Hundred square column.", "Writing 21. Response: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10, "window": [1, 30]}]),
        N("In this problem we count a ten frame.", "A full ten frame is 10: 5 on top, 5 below.", ["Count the top row: 5.", "The bottom row: 5 more.", "Write 10."],
          "Frame: “There are 10.”", "Ten frame tool.", "Counting 1 by 1 and losing count. Response: “5 on top, 5 below.”",
          stuck="Gate: if counting in 2s and 10s is not secure, do those first.", tools=[{"k": "tenframe", "count": 10}]),
    ],
    "ido": [
        N("In this problem we count hands in 5s.", "Each hand is a group of 5, so each hand adds 5: 5, 10, 15.",
          ["Point to hand 1: 5.", "Hand 2: 10.", "Hand 3: 15."], "Students hold up hands in a line and count in 5s.", "Real hands first.",
          "Saying 6 for the second hand. Response: “A whole hand is 5 more.”", say="“Don't count them all. Count in 5s.”",
          student="“There are 3 groups of 5. There are 15 in all.”", tools=[EQG(3, 5, "fingers"), FING(10)]),
    ],
    "wedo": [
        N("In this problem we count ten frame rows.", "Each row is 5: 5, 10, 15.", ["Top row of frame 1: 5.", "Bottom row: 10.", "Next row: 15."],
          "Partner A points; B counts.", "Cover each row as you count.", "Counting 1 by 1. Response: “A row is 5.”", tools=[{"k": "tenframe", "count": 15}]),
        N("In this problem we fill a track.", "5, 10, 15, 20, 25: each number is 5 more.", ["Say 5, 10.", "Next 15.", "After 20: 25."],
          "Chorus the 5s.", "Hundred square with 5s shaded.", "Writing 11. Response: “5 more.”", tools=[HS(1, 30)]),
        N("In this problem we count back.", "30, 25, 20, 15, 10: each is 5 less.", ["Say 30, 25.", "5 less: 20.", "After 15: 10."],
          "Frame: “Counting back, 5 less.”", "Fold fingers down 5 at a time.", "Writing 35. Response: “Back means less.”", tools=[NL5(10, 30)]),
        N("In this problem we check Jassim.", "Numbers in the 5s end in 5 or 0, so 21 is wrong. After 15 comes 20.", ["Say 5, 10, 15.", "Next is 20.", "Circle False."],
          "Frame: “Jassim is wrong. After 15 comes 20.”", "Hundred square with 5s shaded.", "Circling True. Response: “Does 21 end in 5 or 0?”", tools=[HS(1, 30)]),
    ],
    "youdo": [
        N("In this problem we count hands.", "4 hands: 5, 10, 15, 20.", ["Point to each hand.", "Say the 5s.", "Write 10, 15, 20."],
          "Frame: “4 groups of 5.”", "Real hands.", "Writing 6, 7, 8. Response: “A whole hand is 5.”", tell="“Count each hand, not each finger.”", tools=[EQG(4, 5, "fingers"), FING(10)]),
        N("In this problem we fill a track.", "5, 10, 15, 20, 25.", ["Say the 5s.", "Write 20.", "Write 25."], "Chorus the 5s.", "Hundred square.",
          "Writing 16. Response: “5 more.”", tell="“5s end in 5 or 0.”", tools=[HS(1, 30)]),
        N("In this problem we count apples.", "3 rings of 5: 15.", ["Touch each ring.", "Say 5, 10, 15.", "Write 15."], "Frame: “3 groups of 5.”",
          "Cover each ring.", "Writing 3. Response: “How many in all?”", tell="“Count the rings in 5s.”", tools=[EQG(3, 5, "apples")]),
        N("In this problem we count ten frame rows.", "★★ 5 rows of 5: 25.", ["Count each row in 5s.", "Say 5, 10, 15, 20, 25.", "Write 25."],
          "Frame: “25 in all.”", "Cover each row.", "Writing 5. Response: “How many in all?”", tell="“Each row is 5.”", tools=[{"k": "tenframe", "count": 25}]),
        N("In this problem we count back.", "★★ 50, 45, 40, 35, 30.", ["Say 50, 45.", "5 less: 40.", "5 less: 35."], "Frame: “5 less each time.”",
          "Number line in 5s.", "Writing 55. Response: “Back means less.”", tell="“Check: the last box is 30.”", tools=[NL5(30, 50)]),
        N("In this problem we circle 1 answer.", "★★ 30 ends in 0, so we say it in the 5s.", ["Say the 5s to 35.", "Find 30.", "Circle b)."], "Read the choices aloud.",
          "Hundred square.", "Circling 23. Response: “Does it end in 5 or 0?”", tell="“5s end in 5 or 0.”", tools=[HS(21, 40)]),
        N("In this problem we color the 5s.", "★★★ Color every 5th number: 5, 10, 15, 20, 25, 30.", ["Count 5 squares.", "Color 5.", "Keep going."],
          "Frame: “The 5s end in 5 or 0.”", "Count on fingers to each 5th square.", "Coloring 6. Response: “Count 5 more.”", tell="“Look at the last digit.”",
          reveals="Sees the 5 and 0 pattern. Skip if overloaded.", tools=[HS(1, 30)]),
        N("In this problem we count 5 hands.", "★★★ 5, 10, 15, 20, 25.", ["Point to each hand.", "Count in 5s.", "Write 25."], "Frame: “5 groups of 5.”",
          "5 students hold up a hand.", "Writing 5. Response: “How many fingers in all?”", tell="“Count each hand in 5s.”", reveals="Counts groups to 25. Skip if overloaded.", tools=[EQG(5, 5, "fingers")]),
    ],
    "exit": [
        N("In this problem we fill a track.", "10, 15, 20, 25, 30.", ["Count in 5s.", "Fill the boxes."], "Read the problem aloud.", "No prompting.",
          "Writing 11. Note it for tomorrow.", reveals="20, 30. Counts on in 5s."),
        N("In this problem we count groups of 5.", "4 rings: 20.", ["Touch each ring.", "Write 20."], "Read the problem aloud.", "No prompting.",
          "Counting 1 by 1. Note it for tomorrow.", reveals="20. Counts groups of 5."),
    ],
})
wide3(L)

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd
TRT = lambda a, b, **k: dict(k="numbertrack", **{"from": a, "to": b}, **k)


def _grp(n, what="counters", tool=None):
    """Support: count n groups of 5."""
    seq = ", ".join(str(5 * i) for i in range(1, n + 1))
    return dict(concrete=[f"Make {n} cube sticks of 5 (or {n} hands).", "Touch each stick and say the 5s.", f"Say: {seq}."],
                visual=[f"Draw {n} rings of 5 dots.", f"Write the 5s under the rings: {seq}."],
                say=f"“Each group is 5. We count the groups in 5s: {seq}. There are {5 * n} in all.”",
                tools=[tool or EQG(n, 5, what), HS(1, 30)])


def _trk(vals, ans, back=False):
    lo, hi = min(v for v in vals if v), max(v for v in vals if v)
    return dict(concrete=[f"Make cube sticks of 5. Lay out {'and take away' if back else 'and add'} 1 stick at a time.",
                          f"Count the cubes in 5s: {', '.join(map(str, sorted([v for v in vals if v] + ans, reverse=back)))}."],
                visual=[f"Draw a number line {min(lo, *ans)} to {max(hi, *ans)}.", f"Draw jumps of 5 {'back' if back else 'on'}.", f"Write {' and '.join(map(str, ans))} in the boxes."],
                say=f"“Each jump is 5 {'less' if back else 'more'}. The 5s end in 5 or 0.”",
                tools=[{"k": "numberline", "from": min(lo, *ans) - 5 if back else 0, "to": max(hi, *ans), "step": 5, "labels": "all"}, HS(1, 50)])


_SUP = {
    "prereq": [dict(concrete=["Hold up 1 hand.", "Touch each finger and count: 1 to 5."], visual=["Draw a hand. Put a dot on each finger.", "Count the dots: 5."],
                    say="“1 hand has 5 fingers. Remember: 1 hand is 5.”", tools=[FING(5)]),
               dict(concrete=["Give 3 rods of 10.", "Touch each rod: 10, 20, 30."], visual=["Draw 3 sticks.", "Write 10, 20, 30 under them."],
                    say="“Each rod is 10. We count in 10s: 10, 20, 30.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 30]}]),
               dict(concrete=["Put 10 counters on a ten frame.", "Count the top row: 5. The bottom row: 10."], visual=["Draw a ten frame with 10 dots.", "Ring each row of 5."],
                    say="“5 on top and 5 below is 10. A full frame is 10.”", tools=[{"k": "tenframe", "count": 10}])],
    "ido": [_grp(3, "fingers", FING(10))],
    "wedo": [_grp(3, "counters", {"k": "tenframe", "count": 15}), _trk([5, 10, None, 20, None], [15, 25]), _trk([30, 25, None, 15, None], [20, 10], back=True),
             dict(concrete=["Make 4 cube sticks of 5.", "Count in 5s: 5, 10, 15, 20.", "Is it 21? No: 4 sticks is 20."], visual=["Shade the 5s on a hundred square 1 to 30.", "21 is not shaded. 20 is."],
                  say="“The 5s end in 5 or 0. 21 ends in 1, so Jassim is wrong.”", tools=[HS(1, 30), EQG(4, 5, "cubes")])],
    "youdo": [_grp(4, "fingers", EQG(4, 5, "fingers")), _trk([5, 10, 15, None, None], [20, 25]), _grp(3, "apples"),
              _grp(5, "counters", {"k": "tenframe", "count": 25}), _trk([50, 45, None, None, 30], [40, 35], back=True),
              dict(concrete=["Make cube sticks of 5.", "Count in 5s to 35: 5, 10, 15, 20, 25, 30, 35.", "Did we say 23, 30 or 34? 30."],
                   visual=["Shade the 5s on a hundred square 21 to 40.", "Only 30 is shaded."], say="“We say 30. It ends in 0.”", tools=[HS(21, 40)]),
              dict(concrete=["Put a counter on 1 on a 1 to 30 square.", "Move 5 squares. Color 5. Move 5 more. Color 10.", "Keep going to 30."],
                   visual=["Color every 5th square.", "Look: they make 2 columns, ending in 5 and 0."], say="“Every 5th number: 5, 10, 15, 20, 25, 30.”", tools=[HS(1, 30)]),
              _grp(5, "fingers", EQG(5, 5, "fingers"))],
    "exit": [_trk([10, 15, None, 25, None], [20, 30]), _grp(4, "stars")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "Say the next number: 8.", "Write 8."],
        point="Counting in 2s, each number is 2 more.", ell="Frame: “After 6 comes 8.”", tier2="Count pairs of socks or cubes: 2, 4, 6, 8.",
        watch="Writing 7. Say: “2 more, not 1 more.”", tools=[TRT(1, 10, hide=[8])],
        support=dict(concrete=["Make 4 pairs of cubes.", "Touch each pair: 2, 4, 6, 8."], visual=["Draw a track 1 to 10.", "Jump 2 at a time from 2: 4, 6, 8."],
                     say="“Each pair is 2 more: 2, 4, 6, 8.”", tools=[{"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "cubes"}, TRT(1, 10, marker=6)])),
    _gd(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace a real triangle block.",
        watch="Circling the square. Say: “Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        support=dict(concrete=["Give a circle, triangle and square block.", "Trace each side with a finger and count."], visual=["Put a dot on each side.", "3 dots: the triangle."],
                     say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd(intro="In this box we find the greater number: 17 or 13.", steps=["Find 13 and 17 on a track.", "The one further on is greater.", "Circle 17."],
        point="17 comes after 13 when we count, so 17 is greater.", ell="Frame: “17 is greater than 13.”", tier2="Count on a 0 to 20 track with a finger.",
        watch="Circling 13. Say: “Which do we say later?”", tools=[{"k": "compare", "a": 17, "b": 13}],
        support=dict(concrete=["Build towers of 17 and 13 cubes.", "Stand them side by side: 17 is taller."], visual=["Draw a track 10 to 20.", "Ring 13 and 17. 17 is further along."],
                     say="“17 has more. 17 is greater than 13.”", tools=[{"k": "compare", "a": 17, "b": 13}, TRT(10, 20)])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next number: 40.", "Write 40."],
        point="Counting in 10s, each number is 10 more.", ell="Frame: “After 30 comes 40.”", tier2="Count rods of 10.",
        watch="Writing 31. Say: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10, "window": [1, 40]}],
        support=dict(concrete=["Give 4 rods of 10.", "Touch each rod: 10, 20, 30, 40."], visual=["Draw 4 sticks.", "Write 10, 20, 30, 40 under them."],
                     say="“Each rod is 10 more: 40.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 40]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Skip-counting by 5s is Grade 2 (2.NBT.A.2); Kindergarten counts by 1s and 10s only (K.CC.A.1)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numbertrack", "from": 1, "to": 10, "hide": [8]}, {"k": "numberline", "from": 1, "to": 10, "labels": "all", "marks": [{"at": 8, "show": "?", "answer": 8}]}, {"k": "numcards", "from": 1, "to": 10, "hide": [8]}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "cube", "towers": [17, 13, 17]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [17, 13, 17]}, {"k": "compare", "a": 17, "b": 13}],
        [{"k": "hundred", "multiples": 10, "window": [1, 40]}, {"k": "numberline", "from": 1, "to": 40, "labels": "all"}],
    ],
    "prereq": [
        [{"k": "fingers", "n": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [1]}, {"k": "hundred", "window": [1, 20], "shade": [5]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 30]}, {"k": "numberline", "from": 1, "to": 30, "labels": "all"}],
        [{"k": "tenframe", "count": 10}, {"k": "countingstick", "step": 5, "from": 0, "ask": [2]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "fingers"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [2]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15]}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 15}, {"k": "countingstick", "step": 5, "from": 0, "ask": [3]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15]}],
        [{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [3]}, {"k": "numberline", "from": 0, "to": 25, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15, 20]}],
        [{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [3]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "fingers"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [2]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15, 20]}],
        [{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "numberline", "from": 0, "to": 25, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15, "item": "apples"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [3]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15]}],
        [{"k": "tenframe", "count": 25}, {"k": "countingstick", "step": 5, "from": 0, "ask": [5]}, {"k": "hundred", "window": [1, 30], "shade": [5, 10, 15, 20, 25]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [8]}, {"k": "hundred", "window": [1, 40], "shade": [5, 10, 15, 20, 25, 30, 35, 40]}],
        [{"k": "hundred", "window": [21, 40], "multiples": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [6]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "hundred", "window": [1, 30], "multiples": 5}, {"k": "countingstick", "step": 5, "from": 0, "ask": [1]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "equalgroups", "groups": 5, "each": 5, "total": "?", "answer": 25, "item": "fingers"}, {"k": "numberline", "from": 0, "to": 25, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [5]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "hundred", "window": [1, 30], "shade": [5, 10, 15, 20, 25, 30]}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "stars"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "hundred", "window": [1, 20], "shade": [5, 10, 15, 20]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 4}, {"k": "numbertrack", "from": 1, "to": 10}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "cube", "towers": [17, 13]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 40]}),
    ],
    "prereq": [
        ({"k": "fingers", "n": 1}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 30]}),
        ({"k": "tenframe", "count": 10}, {"k": "countingstick", "step": 5, "from": 0, "ask": [2]}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 0, "ones": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 0, "ones": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "numberline", "from": 0, "to": 25, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}),
        ({"k": "bundles", "tens": 0, "ones": 4}, {"k": "hundred", "window": [1, 30], "multiples": 5}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 0, "ones": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "numberline", "from": 0, "to": 25, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ({"k": "bundles", "tens": 0, "ones": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "hundred", "window": [21, 40], "multiples": 5}),
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "hundred", "window": [1, 30], "multiples": 5}),
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 0, "ones": 5}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}),
        ({"k": "bundles", "tens": 0, "ones": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'hide': [8]}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 13], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'cube', 'towers': [17, 13, 17]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 40]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many fingers with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[20, 30, 40], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 30]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
    ],
    "ido": [
        dict(mode='say', prompt='Count out loud.', frame='10, ___', correct_when='Says it (or points while the adult says it): 10, 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15, 'item': 'fingers'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 15, 20], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 15}),
        dict(mode='say', prompt='Say the numbers.', frame='15, ___', correct_when='Says it (or points while the adult says it): 15, 25', tool={'k': 'hundred', 'window': [1, 30], 'multiples': 5}),
        dict(mode='say', prompt='Count out loud.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 10', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'jumps': [[10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. After 15 comes 20. 5s end in 5 or 0.', tool={'k': 'hundred', 'window': [1, 30], 'multiples': 5}),
    ],
    "youdo": [
        dict(mode='say', prompt='Count out loud.', frame='10, 15, ___', correct_when='Says it (or points while the adult says it): 10, 15, 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'fingers'}),
        dict(mode='say', prompt='Say the numbers.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 25', tool={'k': 'hundred', 'window': [1, 30], 'multiples': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 15, 20], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15, 'item': 'apples'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[20, 25, 30], answer=25, correct_when='Shows the 25 card: 25', tool={'k': 'tenframe', 'count': 25}),
        dict(mode='say', prompt='Count out loud.', frame='40, ___', correct_when='Says it (or points while the adult says it): 40, 35', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'jumps': [[30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5'], [45, 50, '+5']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[25, 30, 35], answer=30, correct_when='Points to or taps 30: b) 30', tool={'k': 'hundred', 'window': [21, 40], 'multiples': 5}),
        dict(mode='build', prompt='Use a counter on the hundred square to show the 5s.', correct_when='Builds it: 5, 10, 15, 20, 25, 30', tool={'k': 'hundred', 'window': [1, 30], 'multiples': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many fingers.', choices=[20, 25, 30], answer=25, correct_when='Shows the 25 card: 25', tool={'k': 'equalgroups', 'groups': 5, 'each': 5, 'total': '?', 'answer': 25, 'item': 'fingers'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 30', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'stars'}),
    ],
})
