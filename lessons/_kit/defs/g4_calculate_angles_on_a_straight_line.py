"""Grade 4 · Calculate angles on a straight line.
Sources: WRM Y5 Summer Block 1 (Shape) Step 7 teaching slides and its Guide D teaching guide (Curriculum Hub).
Angles on a straight line sum to 180° (a half turn). One known angle: 180 − known. Several known angles (a right
angle counts as 90°): add them first, then subtract from 180. Equal angles on a line: 180 ÷ the number of angles.
Model: a bar of 180 split into the angles. No protractor: we calculate. Test formats: 3-option multiple choice,
True / False, "Explain why", a 2-step problem with its own working grid. Pictures are our own. Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, sline, angle)

AN = lambda d, **k: {"k": "angle", "deg": d, **k}
BAR = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": parts}

WARM4 = [
    calc("6 × 8 =", "48", "Multiply", "fluency"),
    Wm(wq("Angles around a point add up to", None, "{B}°"), "360", "Angles around a point = ___°", "Angles", "last week"),
    Wm(wq("Find the perimeter of a square with sides of 7 cm.", None, "{B} cm"), "28", "Perimeter of a 7 cm square?", "Perimeter", "last month"),
    Wm(wq("Complete.", None, "0.6 = {B} tenths"), "6", "0.6 = ___ tenths", "Decimals", "last term"),
]

L = dict(
    id="G4_Calculate_angles_on_a_straight_line", warm_h=30, check_h=46,
    tools=["angle", "barmodel", "numberline", "grid"],
    grade="Grade 4",
    title="Calculate angles on a straight line",
    ican="I can find a missing angle on a straight line.",
    ccss="4.MD.C.7",
    wrm="WRM Year 5 · Summer Block 1 · Step 7",
    prereq=[
        dict(q=big("1 right angle = {B}°"), a="90", slide="A right angle is ___°"),
        dict(q=big("1 straight line = {B}°"), a="180", slide="1 straight line = ___°"),
        dict(q='<p class="big">180 − 60 =</p>', a="120", slide="180 − 60 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("straight line", "a half turn: 180°"), ("adjacent angles", "angles next to each other on one point"), ("sum", "the total when we add")],
        svg=sline([110, 70], ["a", "70°"]),
        rule="Angles on a straight line sum to 180°. Find the missing angle: 180 − the known angles.",
        stem="Angles on a straight line sum to 180°, so 180 − ___ = ___°.",
    ),
    ido=[
        dict(prompt="Find angle a.", svg=sline([110, 70], ["a", "70°"]), work=fr("a = 180° − 70° = {B}°"), a="110",
             notes="The 2 angles sit on one straight line, so they sum to 180°. 180 − 70 = 110. Check: 110 + 70 = 180."),
        dict(prompt="Find angle a.", svg=sline([90, 32, 58], ["", "32°", "a"], right=[0]), work=frs("90° + 32° = {B}°", "a = 180° − {B}° = {B}°"), a="122; 122, 58",
             notes="The square mark means 90°. Add the known angles first: 90 + 32 = 122. Then 180 − 122 = 58."),
        dict(prompt="The 3 angles are equal. Find angle a.", svg=sline([60, 60, 60], ["a", "a", "a"]), work=fr("a = 180° ÷ 3 = {B}°"), a="60",
             notes="3 equal angles share 180°: 180 ÷ 3 = 60. Check: 60 + 60 + 60 = 180."),
    ],
    wedo=[
        dict(prompt="Find angle a.", svg=sline([45, 135], ["a", "135°"]), work=fr("a = 180° − 135° = {B}°"), a="45"),
        dict(prompt="Find angle a.", svg=sline([40, 50, 90], ["40°", "a", ""], right=[2]), work=fr("a = 180° − 90° − 40° = {B}°"), a="50"),
        dict(prompt="Ebtisam says: “a = 360° − 100° = 260°.” Circle True or False.", svg=sline([80, 100], ["a", "100°"]), work=TF,
             a="False. Angles on a straight line sum to 180°. a = 80°."),
        dict(prompt="The 4 angles are equal. Find angle a.", svg=sline([45, 45, 45, 45], ["a", "a", "a", "a"]), work=fr("a = 180° ÷ 4 = {B}°"), a="45"),
    ],
    youdo=[
        dict(stars=1, prompt="Find angle a.", svg=sline([130, 50], ["a", "50°"]), work=fr("a = 180° − 50° = {B}°"), a="130"),
        dict(stars=1, prompt="Find angle a.", svg=sline([75, 105], ["75°", "a"]), work=fr("a = {B}°"), a="105"),
        dict(stars=1, prompt="Circle the size of angle a.", svg=sline([155, 25], ["a", "25°"]), work=mc(["25°", "155°", "335°"]), a="b) 155°"),
        dict(stars=2, prompt="Find angle a.", svg=sline([90, 65, 25], ["", "a", "25°"], right=[0]), work=fr("a = {B}°"), a="65"),
        dict(stars=2, prompt="Find angle a.", svg=sline([35, 85, 60], ["35°", "a", "60°"]), work=frs("35° + 60° = {B}°", "a = 180° − {B}° = {B}°"), a="95; 95, 85"),
        dict(stars=2, prompt="The 5 angles are equal. Find angle a.", svg=sline([36] * 5, ["a"] * 5), work=fr("a = {B}°"), a="36"),
        dict(stars=3, prompt="2 angles are on a straight line. One angle is 3 times the other. Find both angles.", work=True, multistep=True,
             a="4 equal parts make 180°. 180 ÷ 4 = 45. The angles are 45° and 135°."),
        dict(stars=3, prompt="Mo says: “a = 180° − 30° = 150°.” Explain why Mo is wrong.", svg=sline([90, 60, 30], ["", "a", "30°"], right=[0]),
             work=frs("Mo forgot the {B}° angle.", "a = {B}°"), a="90 (the right angle); 60"),
    ],
    exit=[
        dict(prompt="Find angle a.", svg=sline([115, 65], ["a", "65°"]), work=fr("a = {B}°"), a="115"),
        dict(prompt="Find angle a.", svg=sline([90, 48, 42], ["", "a", "42°"], right=[0]), work=fr("a = {B}°"), a="48"),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles on a straight line. We use: angles on a straight line sum to 180°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, an angle picture for box 2, a square drawn on grid paper for box 3 and a tenths strip for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 7 · Calculate angles on a straight line"
L["guide_url"] = "https://drive.google.com/file/d/1kzBjrKf6fnYpc7yYFeZEKFA2e86OtLVc/view"
L["guide"] = guide(
    one="Angles on a straight line sum to 180° (a half turn), so a missing angle is 180 − the known angles: “Angles on a straight line sum to 180°, so 180 − ___ = ___°.”",
    dnm="Add ALL the known angles first, and a right angle counts as 90°. Use 180, not 360. We calculate; we do not measure.",
    model="A bar of 180 split into parts: each part is one angle on the line; the empty part is the missing angle.",
    avoid="Using a protractor. Using 360 (that is a full turn, around a point). Forgetting the right-angle square.",
    strands=["multiply (fluency)", "angles (last week)", "perimeter (last month)", "fractions (last term)"],
    checks=["Right angle = 90°.", "Straight line = 180°.", "180 − 60 = 120."],
    gate="if students cannot say a straight line is 180° (2 right angles), fold paper twice and show 2 right angles on a line first.",
    vocab=[("straight line", "a half turn: 180°"), ("adjacent angles", "angles next to each other on one point"), ("sum", "the total when we add")],
    words=["“The angles are on a straight line. What do they sum to?”", "“What do we know? Add the known angles first.”", "“The square means 90°.”",
           "“Check: do all the angles add up to 180?”"],
    routine="Point to the straight line, say 180°, list the known angles, add them, subtract from 180, check the total is 180.",
    route=["A straight line is a half turn: 180° (2 right angles).", "The angles touch: they share the line and the point.", "One known angle: 180 − known.",
           "More than one: add the known angles first (right angle = 90°).", "Then 180 − the total.", "Equal angles: 180 ÷ how many."],
    ido_watch=["<b>Uses 360:</b> “Is it a full turn or a straight line? A straight line is half a turn: 180.”",
               "<b>Forgets the right angle:</b> “The square mark means 90°. Add it in.”"],
    talk="Partner A points and says “I know ___ and ___.” Partner B says “Angles on a straight line sum to 180°, so a = ___.”",
    wedo_watch=["<b>Agrees with Ebtisam:</b> “Is this a full turn? Look: the angles sit on one straight line.”",
                "<b>Divides by the wrong number:</b> “Count the angles on the line first.”"],
    stuck="Draw a bar of 180 and split it into the angles; use the angle tool with a split ray to see the 2 parts add to 180.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Remind: add the known angles first.",
    skip="Protect: one known angle, and a right angle plus one more. Leave the “3 times” and “Explain” ★★★ problems until the basic steps are secure.",
    exits=["180 − 65 = 115: one known angle.", "90 + 42 = 132, 180 − 132 = 48: includes the right angle."],
    show="“Mo wrote 180 − 42 = 138 for the second exit. What did Mo forget?” (The 90° right angle.)",
    stems="“Angles on a straight line sum to 180°, so 180 − ___ = ___°.” “I added ___ and ___ first.” “The square means 90°.”",
    support="The angle tool, a bar model of 180, paper to fold, a number line from 0 to 180.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: straight line, adjacent angles, sum.",
                      point="A straight line is half a full turn, so the angles on it always fill 180°: that is why we subtract from 180.",
                      ell="Draw a straight line with your arm: “half turn, 180°”. Point to two angles that touch: “adjacent”. Students copy and say it.",
                      student="“Angles on a straight line sum to 180°.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper circle in half: the fold is a straight line. Open it: 2 right angles fill it, 90 + 90 = 180.",
                      watch="Students who think the line is 360°. Response: “A full turn is 360. A straight line is half of it: 180.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a right angle.", "A right angle is a quarter turn: 90°.", ["Look for the square corner.", "Write 90."], "Frame: “A right angle is 90°.”",
          "Show the corner of a sheet of paper.", "Writing 100. Response: “A quarter turn is 90.”", tools=[AN(90)]),
        N("In this problem we recall a straight line.", "2 right angles side by side make a straight line: 90 + 90 = 180°.", ["90 + 90.", "Write 180."],
          "Frame: “A straight line is 180°.”", "Put 2 paper corners side by side.", "Writing 90. Response: “How many right angles fit on the line?”", tools=[AN(180)]),
        N("In this problem we subtract from 180.", "180 − 60: 18 tens − 6 tens = 12 tens = 120.", ["Think in tens: 18 − 6 = 12.", "12 tens = 120."], "Frame: “180 − 60 = 120.”",
          "Count back in 10s on a number line.", "Writing 140. Response: “Count back 6 tens from 180.”", tools=[{"k": "numberline", "from": 0, "to": 180, "step": 10}]),
    ],
    "ido": [
        N("In this problem we find one missing angle.", "The 2 angles fill the straight line, so they sum to 180°; the missing part is 180 − 70.", ["Point to the line: 180°.", "180 − 70 = 110.", "Check: 110 + 70 = 180."],
          "Frame: “Angles on a straight line sum to 180°, so 180 − 70 = 110°.”", "Bar of 180: one part 70, the other part empty.", "Writing 290 (360 − 70). Response: “Straight line: 180.”",
          say="“What do the angles on a straight line sum to?”", tools=[AN(180, split=110), BAR([110, "?"])]),
        N("In this problem the line has a right angle.", "The square mark is 90°; together with 32° that is 122°, and the rest of the 180° is 58°.", ["The square is 90.", "90 + 32 = 122.", "180 − 122 = 58."],
          "Frame: “I add 90 and 32 first. 180 − 122 = 58°.”", "Bar of 180 with parts 90, 32 and an empty part.", "Writing 148 (180 − 32). Response: “Did you use the right angle?”",
          tools=[BAR([90, 32, "?"])]),
        N("In this problem the angles are equal.", "3 equal angles share the half turn equally, so each is 180 ÷ 3 = 60°.", ["Count the angles: 3.", "180 ÷ 3 = 60.", "Check: 60 + 60 + 60 = 180."],
          "Frame: “3 equal angles: 180 ÷ 3 = 60°.”", "Bar of 180 in 3 equal parts.", "Writing 90. Response: “How many angles share the line?”", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?"}]),
    ],
    "wedo": [
        N("In this problem we find a small angle.", "180 − 135 = 45: the small gap left on the line.", ["Start with 180.", "Take away 135.", "Write 45."], "Frame: “180 − 135 = 45°.”",
          "Count on from 135 to 180 on a number line.", "Writing 55. Response: “Count on: 135 + 5 = 140, + 40 = 180.”", tools=[BAR([135, "?"])]),
        N("In this problem we take away 2 angles.", "The right angle (90) and 40 are known; 180 − 90 − 40 = 50.", ["180 − 90 = 90.", "90 − 40 = 50."], "Frame: “180 − 90 − 40 = 50°.”",
          "Bar of 180: parts 40, ?, 90.", "Writing 140. Response: “Take away the 90 too.”", tools=[BAR([40, "?", 90])]),
        N("In this problem we check Ebtisam.", "The angles are on a straight line, not around a point, so use 180: a = 80°.", ["Straight line: 180.", "180 − 100 = 80.", "Circle False."],
          "Frame: “False. It is a straight line, so 180 − 100 = 80°.”", "Compare a straight line and a full turn with the angle tool.", "Circling True. Response: “Is it a full turn?”", tools=[AN(180, split=80)]),
        N("In this problem 4 angles are equal.", "4 equal angles share 180: 180 ÷ 4 = 45.", ["Count: 4 angles.", "180 ÷ 4 = 45."], "Frame: “180 ÷ 4 = 45°.”",
          "Halve 180, then halve again: 90, 45.", "Writing 40. Response: “Check: 4 × 45 = 180?”", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?"}]),
    ],
    "youdo": [
        N("In this problem we find one angle.", "180 − 50 = 130.", ["Start at 180.", "180 − 50 = 130.", "Write 130."], "Frame: “180 − 50 = 130°.”", "Bar of 180.",
          "Writing 310. Response: “Use 180.”", tell="“Angles on a straight line sum to 180°.”", tools=[BAR(["?", 50])]),
        N("In this problem we find one angle.", "180 − 75 = 105.", ["180 − 75.", "Count on: 75 + 25 = 100, + 80 = 180.", "Write 105."], "Frame: “180 − 75 = 105°.”",
          "Number line from 75 to 180.", "Writing 115. Response: “Check: 75 + 115 = 190.”", tell="“Check your answer adds to 180.”", tools=[BAR([75, "?"])]),
        N("In this problem we choose the size.", "a is a big (obtuse) angle: 180 − 25 = 155.", ["Is a big or small? Big.", "180 − 25 = 155.", "Circle b."], "Frame: “a = 155°.”",
          "Cover the wrong options one at a time.", "Circling 335. Response: “That uses 360.”", tell="“Look: is a bigger than 90°?”", tools=[AN(180, split=155)]),
        N("In this problem there is a right angle.", "90 + 25 = 115; 180 − 115 = 65.", ["The square is 90.", "90 + 25 = 115.", "180 − 115 = 65."], "Frame: “180 − 90 − 25 = 65°.”",
          "Bar of 180 with 3 parts.", "Writing 155. Response: “Use the right angle too.”", tell="“Look for the square mark.”", tools=[BAR([90, "?", 25])]),
        N("In this problem we add first.", "35 + 60 = 95; 180 − 95 = 85.", ["Add the known angles.", "35 + 60 = 95.", "180 − 95 = 85."], "Frame: “I add first: 95. 180 − 95 = 85°.”",
          "Bar of 180: 35, ?, 60.", "Writing 145 (180 − 35). Response: “Add both known angles first.”", tell="“Add all the known angles first.”", tools=[BAR([35, "?", 60])]),
        N("In this problem 5 angles are equal.", "180 ÷ 5 = 36.", ["Count the angles: 5.", "180 ÷ 5 = 36."], "Frame: “180 ÷ 5 = 36°.”",
          "Count in 36s: 36, 72, 108, 144, 180.", "Writing 30. Response: “Check: 5 × 30 = 150, not 180.”", tell="“Count the angles first.”", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 5, "each": "?"}]),
        N("In this problem one angle is 3 times the other.", "Small = 1 part, big = 3 parts: 4 equal parts make 180, so 1 part is 45°: the angles are 45° and 135°.", ["Draw a bar: 1 part and 3 parts.", "4 parts = 180.", "180 ÷ 4 = 45.", "45 × 3 = 135."],
          "Frame: “4 parts make 180°. 1 part is 45°.”", "Bar model with 4 equal boxes.", "Writing 60 and 180. Response: “Do they add to 180?”",
          tell="“Draw a bar first.”", reveals="Reasons with parts of 180. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?"}]),
        N("In this problem Mo is wrong.", "There are 3 angles on the line: 90 + 30 = 120, so a = 60, not 150.", ["Find the square: 90.", "90 + 30 = 120.", "180 − 120 = 60."],
          "Frame: “Mo forgot the 90° angle. a = 60°.”", "Point to each angle and count them.", "Writing 150. Response: “How many angles are on the line?”",
          tell="“Count all the angles.”", reveals="Explains a missed right angle. Skip if overloaded.", tools=[BAR([90, "?", 30])]),
    ],
    "exit": [
        N("In this problem we find one angle.", "180 − 65 = 115.", ["180 − known."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 295. Note it.",
          reveals="Uses 180 for a straight line."),
        N("In this problem there is a right angle.", "90 + 42 = 132; 180 − 132 = 48.", ["Add, then subtract."], "Read the question aloud.", "Read aloud.", "Writing 138. Note it.",
          reveals="Includes the right angle."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


def _ln(known, ans):
    """support card: a missing angle on a straight line (folded paper, then a bar of 180)."""
    tot = sum(known)
    ks = " + ".join(str(x) for x in known)
    c = ["Fold a paper circle in half: the fold is a straight line, a half turn.", "Cut paper angles for the known angles" + (" (a square corner is 90°)" if 90 in known else "") + ". Lay them on the line from the center.",
         f"The gap that is left is the missing angle: 180 − {tot} = {ans}°."]
    v = ["Bar model: the whole bar is 180°.", f"Parts: {', '.join(str(x) + '°' for x in known)} and ?." + (f" Known parts: {ks} = {tot}." if len(known) > 1 else ""), f"? = 180 − {tot} = {ans}°."]
    return _sup(c, v, "“Angles on a straight line fill a half turn: 180°.”", [BAR(list(known) + ["?"]), AN(180, split=ans)])


def _eq(n, ans):
    return _sup([f"Fold a paper half circle into {n} equal parts.", f"Each part is 180 ÷ {n} = {ans}°."], [f"Bar of 180 in {n} equal parts.", f"Check: {n} × {ans} = 180."],
                f"“{n} equal angles share 180° equally.”", [{"k": "barmodel", "mode": "share", "total": 180, "groups": n, "each": "?", "answer": ans}])


_add_support(L, {
    "prereq": [
        _sup(["Fold a sheet of paper twice: the corner is a right angle.", "It is a quarter turn: 90°."], ["Draw a square corner with the square mark."], "“A quarter turn is 90°.”", [AN(90)]),
        _sup(["Put 2 paper right angles side by side.", "Their outer edges make a straight line: 90 + 90 = 180°."], ["Draw a line with 2 right angles on it."],
             "“2 right angles make a straight line: 180°.”", [AN(180, split=90)]),
        _sup(["Count back 6 tens from 180 with base 10 rods: 18 tens, take 6, 12 tens.", "12 tens = 120."], ["Number line 0 to 180: jump back 60 from 180."],
             "“18 tens take away 6 tens is 12 tens.”", [{"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": [0, 60, 120, 180], "jumps": [[180, 120, "− 60"]]}]),
    ],
    "ido": [_ln([70], 110), _ln([90, 32], 58), _eq(3, 60)],
    "wedo": [_ln([135], 45), _ln([90, 40], 50),
             _sup(["Fold a paper circle in half: the straight line is 180°, half of 360°.", "Lay the 100° angle on it: the gap is 80°.", "260° would go past the line."],
                  ["Bar of 180: 100 and ?. Bar of 360 is for a full turn."], "“A straight line is half a turn: 180°, not 360°.”", [BAR([100, "?"]), AN(180, split=80)]),
             _eq(4, 45)],
    "youdo": [_ln([50], 130), _ln([75], 105), _ln([25], 155), _ln([90, 25], 65), _ln([35, 60], 85), _eq(5, 36),
              _sup(["Take 4 equal paper angle pieces that fill the straight line.", "The small angle is 1 piece: 45°. The big angle is 3 pieces: 135°."],
                   ["Bar of 180 in 4 equal boxes: 1 box and 3 boxes.", "180 ÷ 4 = 45; 3 × 45 = 135."], "“1 part and 3 parts make 4 parts: 180°.”",
                   [{"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}, AN(180, split=45)]),
              _ln([90, 30], 60)],
    "exit": [_ln([65], 115), _ln([90, 42], 48)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 × 8.", steps=["Find 6 × 4 = 24.", "Double it: 48.", "Write 48."],
       point="8 is 2 fours, so 6 × 8 is double 6 × 4: 24 + 24 = 48.", ell="Frame: “6 groups of 8 is 48.”",
       tier2="Multiplication chart: row 6, column 8.", watch="Writing 46 or 54. Response: “Double 24.”",
       tools=[{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}],
       support=_sup(["Make 6 rows of 8 counters.", "Split each row: 4 and 4. 24 and 24.", "48."], ["Draw a 6 by 8 array split down the middle."],
                    "“6 eights is double 6 fours.”", [{"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}])),
    gd(intro="In this box we recall angles around a point.", steps=["Around a point is a full turn.", "A full turn is 360°.", "Write 360."],
       point="Angles around a point fill a full turn: 4 right angles, 4 × 90° = 360°.", ell="Frame: “Angles around a point add up to 360°.”",
       tier2="Show 4 paper corners around a dot.", watch="Writing 180. Response: “180° is a straight line, half a turn.”",
       tools=[{"k": "angle", "deg": 360}],
       support=_sup(["Put 4 paper right angles around a dot.", "They fill the turn: 90 + 90 + 90 + 90 = 360."], ["Draw a circle with 4 right angles."],
                    "“A full turn is 360°.”", [{"k": "turns", "turn": "full", "end": True}])),
    gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "7 + 7 + 7 + 7 = 28.", "Write 28 cm."],
       point="Perimeter is the distance around. A square has 4 sides of 7 cm: 4 × 7 = 28 cm.", ell="Frame: “The perimeter is 28 cm.”",
       tier2="Draw the square on grid paper; label each side 7 cm.", watch="Writing 49 (area). Response: “Around the edge, not inside.”",
       tools=[{"k": "grid", "cols": 9, "rows": 9}],
       support=_sup(["Make a square with 4 strips of 7 cubes.", "Count all the cubes around: 28."], ["Draw the square. Write 7 cm on each side. Add."],
                    "“Perimeter: walk all the way around.”", [{"k": "grid", "cols": 9, "rows": 9}])),
    gd(intro="In this box we count tenths in 0.6.", steps=["0.6 is 6 tenths.", "Write 6."],
       point="The first digit after the decimal point is the tenths: 0.6 is 6 tenths.", ell="Frame: “0.6 is 6 tenths.”",
       tier2="Shade 6 parts of a tenths strip.", watch="Writing 60. Response: “Tenths, not hundredths.”",
       tools=[{"k": "decimalgrid", "grid": 10, "shaded": 6}],
       support=_sup(["Take a strip cut into 10 equal parts.", "Shade 6 parts: 6 tenths."], ["Place value chart O . t with 0 and 6."],
                    "“Each part is 1 tenth.”", [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "8"}],
        [{"k": "angle", "deg": 360}, {"k": "protractor", "deg": 360}, {"k": "turns", "turn": "full", "end": True}],
        [{"k": "grid", "cols": 9, "rows": 9}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 9}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}, {"k": "fractionbar", "den": 10, "shaded": 6}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}],
        [{"k": "numberline", "from": 0, "to": 180, "step": 10}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, "?"], "answer": 120}, {"k": "pvchart", "digits": "180"}],
    ],
    "ido": [
        [{"k": "angle", "deg": 180, "split": 110}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [110, "?"]}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 32, "?"]}, {"k": "angle", "deg": 180, "split": 58}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?"}, {"k": "barbuilder", "story": "The 3 angles are equal. Find angle a.", "target": {"mode": "share", "total": 180, "groups": 3, "each": "?"}}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [135, "?"]}, {"k": "angle", "deg": 180, "split": 45}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [40, "?", 90]}, {"k": "angle", "deg": 180, "split": 50}, {"k": "protractor", "deg": 180}],
        [{"k": "angle", "deg": 180, "split": 80}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [100, "?"]}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?"}, {"k": "barbuilder", "story": "The 4 angles are equal. Find angle a.", "target": {"mode": "share", "total": 180, "groups": 4, "each": "?"}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": ["?", 50]}, {"k": "angle", "deg": 180, "split": 130}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [75, "?"]}, {"k": "angle", "deg": 180, "split": 105}, {"k": "protractor", "deg": 180}],
        [{"k": "angle", "deg": 180, "split": 155}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [25, "?"]}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, "?", 25]}, {"k": "angle", "deg": 180, "split": 65}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [35, "?", 60]}, {"k": "angle", "deg": 180, "split": 85}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "share", "total": 180, "groups": 5, "each": "?"}, {"k": "barbuilder", "story": "The 5 angles are equal. Find angle a.", "target": {"mode": "share", "total": 180, "groups": 5, "each": "?"}}],
        [{"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?"}, {"k": "angle", "deg": 180, "split": 45}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, "?", 30]}, {"k": "angle", "deg": 180, "split": 60}, {"k": "protractor", "deg": 180}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [65, "?"]}, {"k": "angle", "deg": 180, "split": 115}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 42, "?"]}, {"k": "angle", "deg": 180, "split": 48}, {"k": "protractor", "deg": 180}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "angle", "deg": 360}, {"k": "angle", "deg": 360}),
        ({"k": "grid", "cols": 9, "rows": 9}, {"k": "grid", "cols": 9, "rows": 9}),
        ({"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}),
        ({"k": "angle", "deg": 180, "split": 90}, {"k": "angle", "deg": 180, "split": 90}),
        ([{"k": "base10", "a": 180, "b": 60, "op": "-"}, {"k": "pvchart", "digits": "180"}], {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": [0, 60, 120, 180], "jumps": [[180, 120, "− 60"]]}),
    ],
    "ido": [
        ({"k": "angle", "deg": 180, "split": 110}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, "?"]}),
        ({"k": "angle", "deg": 180, "split": 58}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 32, "?"]}),
        ({"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 3, "each": "?", "answer": 60}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 180, "split": 45}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [135, "?"]}),
        ({"k": "angle", "deg": 180, "split": 50}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 40, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [100, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [100, "?"]}),
        ({"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 180, "split": 130}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [50, "?"]}),
        ({"k": "angle", "deg": 180, "split": 105}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [75, "?"]}),
        ({"k": "angle", "deg": 180, "split": 155}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [25, "?"]}),
        ({"k": "angle", "deg": 180, "split": 65}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 25, "?"]}),
        ({"k": "angle", "deg": 180, "split": 85}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [35, 60, "?"]}),
        ({"k": "barmodel", "mode": "share", "total": 180, "groups": 5, "each": "?", "answer": 36}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 5, "each": "?", "answer": 36}),
        ({"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}),
        ({"k": "angle", "deg": 180, "split": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 30, "?"]}),
    ],
    "exit": [
        ({"k": "angle", "deg": 180, "split": 115}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [65, "?"]}),
        ({"k": "angle", "deg": 180, "split": 48}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [90, 42, "?"]}),
    ],
})
# ---- end best tools ----
