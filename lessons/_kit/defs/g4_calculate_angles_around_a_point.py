"""Grade 4 · Calculate angles around a point.
Sources: WRM Y5 Summer Block 1 (Shape) Step 6 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). All the angles around a point make one full turn, so they add up to 360°. A missing angle is 360°
minus the angles we know (add the known angles first); equal angles around a point share 360° (360° ÷ 3 = 120°). The
full-turn circle is the model; a bar model (whole 360, parts = the angles) links it to subtraction. Every angle is
drawn to its true size. CCSS 4.MD.C.7. CCSS test type practised (MD test Q10, 4.MD.C.7): find an unknown angle where
adjacent angles add up to a given total (155° − 75°, 70° − 30°). Test formats: circle all that apply, True / False
with "Explain", a 2-step item with a working grid (multistep=True). Simplified for Grade 4 (SPED / ELL).
Pictures are our own. Year build yb59. The site lists this title in G4 W27."""
from defs._yb59_ang import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, around, straight,
                            angle_split)

PR = lambda d: {"k": "protractor", "deg": d}
AN = lambda d: {"k": "angle", "deg": d}
NL = lambda a, b: {"k": "numberline", "from": a, "to": 360, "step": 10, "jumps": [[a, b, ""], [b, 360, ""]]}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Find the perimeter. The rectangle is 9 cm long and 4 cm wide.", None, "{B} cm"), "26", "Perimeter of a 9 cm by 4 cm rectangle?",
       "Perimeter", "last week"),
    Wm(wq("Complete.", None, "0.7 = {B} tenths"), "7", "0.7 = ___ tenths", "Decimals", "last month"),
    calc("502 − 148 =", "354", "Column subtraction", "last term"),
]

L = dict(
    id="G4_Calculate_angles_around_a_point", warm_h=30, check_h=46,
    tools=["angle", "protractor", "numberline", "barmodel"],
    grade="Grade 4",
    title="Calculate angles around a point",
    ican="I can find a missing angle around a point.",
    ccss="4.MD.C.7",
    wrm="WRM Year 5 · Summer Block 1 · Step 6",
    prereq=[
        dict(q=wq("A full turn is", None, "{B}°"), a="360", slide="A full turn is ___°"),
        dict(q=wq("Find the missing angle.", straight([70, 110], [70, "?"], R=150)) + big("{B}°"), a="110",
             slide="Angles on a straight line: 70° and ?"),
        dict(q='<p class="big">360 − 130 =</p>', a="230", slide="360 − 130 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("full turn", "all the way around: 360°"), ("angles around a point", "angles that meet at 1 point and fill a full turn"),
               ("sum", "the total when we add")],
        svg=around([90, 120, 150]),
        rule="Angles around a point add up to 360°. To find a missing angle: add the angles you know. Then subtract from 360°.",
        stem="Angles around a point sum to 360°. 360° − ___° = ___°.",
    ),
    ido=[
        dict(prompt="Find angle x.", svg=around([130, 230], [130, "x"]), work=fr("x = {B}°"), a="230",
             notes="All the angles around the point make a full turn: 360°. We know 130°, so x is the rest: 360 − 130 = 230."),
        dict(prompt="Find angle a.", svg=around([137, 157, 66], [137, 157, "a"]), work=fr("a = {B}°"),
             a="66 (137 + 157 = 294; 360 − 294 = 66)", notes="2 angles we know. Add them first: 294°. Then the rest of the full turn: 360 − 294 = 66."),
        dict(prompt="The 3 angles are equal. Find angle x.", svg=around([120, 120, 120], ["x", "x", "x"]), work=fr("x = {B}°"), a="120",
             notes="3 equal angles share the full turn: 360 ÷ 3 = 120."),
    ],
    wedo=[
        dict(prompt="Find angle y.", svg=around([75, 285], [75, "y"]), work=fr("y = {B}°"), a="285"),
        dict(prompt="Find angle x.", svg=around([100, 80, 110, 70], [100, 80, 110, "x"]), work=fr("x = {B}°"),
             a="70 (100 + 80 + 110 = 290; 360 − 290 = 70)"),
        dict(prompt="The whole angle is 155°. Find the missing angle.", svg=angle_split([75, 80], unknown=1, whole="155°", R=190),
             work=fr("? = {B}°"), a="80 (155 − 75 = 80)"),
        dict(prompt="Jassim says: “x is 50°.” Circle True or False. Explain.", svg=around([130, 230], [130, "x"]),
             work=TF + fr("360° − 130° = {B}°"), a="False. Jassim used 180°. 360 − 130 = 230, so x is 230°."),
    ],
    youdo=[
        dict(stars=1, prompt="Find angle a.", svg=around([60, 300], [60, "a"]), work=fr("a = {B}°"), a="300"),
        dict(stars=1, prompt="Find angle b.", svg=around([170, 190], [170, "b"]), work=fr("b = {B}°"), a="190"),
        dict(stars=1, prompt="Find angle c.", svg=around([90, 90, 90, 90], [90, 90, 90, "c"]), work=fr("c = {B}°"), a="90"),
        dict(stars=2, prompt="Find angle w.", svg=around([145, 70, 145], [145, 70, "w"]), work=fr("w = {B}°"), a="145 (145 + 70 = 215; 360 − 215 = 145)"),
        dict(stars=2, prompt="The whole angle is 70°. Find the missing angle.", svg=angle_split([30, 40], unknown=1, whole="70°", R=190),
             work=fr("{B}° − {B}° = {B}°"), a="70 − 30 = 40"),
        dict(stars=2, prompt="Circle all the sets of angles that can go around a point.",
             svg=None, work=choices(["90°, 90°, 180°", "100°, 100°, 100°", "200°, 160°", "120°, 120°, 120°"]),
             a="90°, 90°, 180° and 200°, 160° and 120°, 120°, 120° (each sum is 360°)"),
        dict(stars=3, prompt="Find angle y.", svg=around([190, 65, 57, 48], [190, 65, "y", 48]), work=True, multistep=True,
             a="190 + 65 + 48 = 303; 360 − 303 = 57"),
        dict(stars=3, prompt="The 2 angles marked c are equal. Find c. Explain.", svg=around([220, 70, 70], [220, "c", "c"]),
             work=frs("360° − 220° = {B}°", "{B}° ÷ 2 = {B}°"), a="140; 140, 70", multistep=True),
    ],
    exit=[
        dict(prompt="Find angle x.", svg=around([90, 90, 180], [90, 90, "x"]), work=fr("x = {B}°"), a="180"),
        dict(prompt="Find angle x.", svg=around([115, 95, 150], [115, 95, "x"]), work=fr("x = {B}°"), a="150"),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles around a point. All the angles make a full turn: 360°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a rectangle drawn on grid paper for box 2, a tenths strip for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 6 · Calculate angles around a point"
L["guide_url"] = "https://drive.google.com/file/d/1gMrGLW9jmogxEpLRJ7_gN-YNdebM7D5W/view"
L["guide"] = guide(
    one="All the angles around a point make one full turn, so they sum to 360°: “Angles around a point sum to 360°. 360° − ___° = ___°.”",
    dnm="use 360°, not 180°; add ALL the angles we know first, then subtract from 360°. Calculate: do not measure.",
    model="A full-turn circle split into angles, then a bar model: the whole bar is 360°, the parts are the angles.",
    avoid="Measuring with a protractor (the point is to calculate). Using 180° (that is a straight line). Forgetting one known angle.",
    strands=["multiplication facts (fluency)", "perimeter (last week)", "decimals (last month)", "column subtraction (last term)"],
    checks=["A full turn is 360°.", "Angles on a straight line: 180 − 70 = 110.", "360 − 130 = 230."],
    gate="if students cannot say “a full turn is 360°”, show 4 right angles around a point first: 4 × 90° = 360°.",
    vocab=[("full turn", "all the way around: 360°"), ("angles around a point", "they fill a full turn"), ("sum", "the total")],
    words=["“A full turn is 360°.”", "“Add the angles you know. Then take the total from 360°.”", "“Is your answer sensible? Check: do all the angles add to 360°?”"],
    routine="Point to the dot, trace the full turn with a finger, add the known angles, subtract from 360, check the sum is 360.",
    route=["A full turn: 4 right angles = 360°.", "One angle known: 360 − 130 = 230.", "Two angles known: add first (137 + 157 = 294), then 360 − 294 = 66.",
           "Equal angles share 360°: 360 ÷ 3 = 120.", "Angles that add to a whole: 155 − 75 = 80.", "Check: all the angles add to 360°."],
    ido_watch=["<b>Subtracts from 180°:</b> “Is this a straight line or a full turn? Trace it with your finger.”",
               "<b>Takes only one known angle from 360°:</b> “Add ALL the angles you know first.”"],
    talk="Partner A says the known angles and their sum; partner B says “360 − ___ = ___” and checks the total is 360.",
    wedo_watch=["<b>Agrees with Jassim (50°):</b> “x is a big angle: more than a straight line. Can it be 50°?”",
                "<b>Adds 155 + 75:</b> “155° is the whole. Is the ? a part or the whole?”"],
    stuck="Use friendlier numbers first (360 − 100), then a bar model: 360 on top, the known angles and ? below.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Number lines to 360 on the tables.",
    skip="Protect: one known angle, then two known angles. Leave the equal angles (★★★) until the 360 − sum method is secure.",
    exits=["180°: 90 + 90 = 180; 360 − 180 = 180.", "150°: 115 + 95 = 210; 360 − 210 = 150."],
    show="Show a point with 130° and x. “What is x? How do you know?” (Angles around a point sum to 360°, so 360 − 130 = 230°.)",
    stems="“Angles around a point sum to 360°.” “___° + ___° = ___°. 360° − ___° = ___°.” “I know because ___.”",
    support="A paper circle cut into angles, a number line from 0 to 360, the angle tool, a bar model card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: full turn, angles around a point, sum.",
                      point="A full turn is 4 right angles, so 360°: any angles that meet at a point and fill the turn add up to 360°.",
                      ell="Turn all the way around on the spot: “full turn, 360°”. Point to each angle and add aloud: “sum = total”.",
                      student="“Angles around a point sum to 360°.” Rehearse: choral, partner, on your own.",
                      tier2="Cut a paper circle into 3 angles; put them back together around the dot: they make the full circle.",
                      watch="Students who think angles around a point make 180°. Response: “A straight line is half a turn. Around a point is a full turn.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a full turn.", "A full turn is 4 right angles: 4 × 90° = 360°.", ["Turn all the way around.", "4 quarter turns.", "Write 360."],
          "Frame: “A full turn is 360°.”", "Show 4 right-angle corners around a dot.", "Writing 180. Response: “180° is a half turn.”", tools=[AN(360)]),
        N("In this problem we use a straight line.", "A straight line is 180°, so the missing angle is 180 − 70 = 110.", ["A straight line is 180°.", "180 − 70.", "Write 110."],
          "Frame: “Angles on a straight line sum to 180°.”", "Lay a ruler on the line.", "Writing 290. Response: “Is it a full turn or a straight line?”", tools=[AN(110)]),
        N("In this problem we subtract from 360.", "360 − 130 = 230: count on from 130 to 360.", ["130 + 70 = 200.", "200 + 160 = 360.", "70 + 160 = 230."],
          "Frame: “360 − 130 = 230.”", "Count on with a number line.", "Writing 330. Response: “Check: 130 + 330 is too big.”", tools=[NL(130, 200)]),
    ],
    "ido": [
        N("In this problem we find a missing angle around a point.", "The 2 angles fill a full turn, so x is the rest of 360°: 230°.",
          ["Trace the full turn: 360°.", "We know 130°.", "360 − 130 = 230."], "Frame: “360° − 130° = 230°.”", "Use a paper circle cut into 2 parts.",
          "Writing 50 (180 − 130). Response: “Is this a full turn or a straight line?”", say="“All the angles around the point make 360°.”", tools=[AN(230), NL(130, 200)]),
        N("In this problem we know 2 angles.", "Add the known angles: 294°. The rest of the turn is 360 − 294 = 66°.",
          ["Add 137 + 157 = 294.", "Subtract 360 − 294.", "Write 66."], "Frame: “The angles I know sum to 294°. 360° − 294° = 66°.”", "Bar model: 360 on top; 137, 157, ? below.",
          "Taking only 157 from 360. Response: “Add all the angles you know.”", say="“Add first, then subtract.”", tools=[AN(66), {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [137, 157, "?"], "answer": 66}]),
        N("In this problem the angles are equal.", "3 equal angles share 360°: 360 ÷ 3 = 120°.", ["Count the equal angles: 3.", "360 ÷ 3.", "Write 120."],
          "Frame: “3 equal angles. 360° ÷ 3 = 120°.”", "Fold a paper circle into 3 equal parts.", "Writing 180. Response: “How many parts share the full turn?”",
          tools=[AN(120)]),
    ],
    "wedo": [
        N("In this problem we find a big angle.", "y is the rest of the full turn: 360 − 75 = 285°. It is bigger than a straight line.",
          ["We know 75°.", "360 − 75.", "Write 285."], "Frame: “360° − 75° = 285°.”", "Count on from 75 to 360 on a number line.", "Writing 105 (180 − 75). Response: “Look: y goes past a straight line.”",
          tools=[AN(285), NL(75, 100)]),
        N("In this problem we know 3 angles.", "100 + 80 + 110 = 290; 360 − 290 = 70°.", ["Add the 3 angles: 290.", "360 − 290.", "Write 70."],
          "Frame: “The angles I know sum to 290°.”", "Add 2 angles, then the third.", "Writing 360 − 110. Response: “Add ALL the angles you know.”", tools=[AN(70)]),
        N("In this problem 2 angles make a whole.", "The whole angle is 155°. The parts add to 155, so the missing part is 155 − 75 = 80°.",
          ["Find the whole: 155°.", "The part we know: 75°.", "155 − 75 = 80."], "Frame: “155° − 75° = 80°.”", "Put 2 paper angle pieces together.",
          "Writing 230 (155 + 75). Response: “Is the ? a part or the whole?”", tools=[{"k": "angle", "deg": 155, "split": 75}]),
        N("In this problem we check Jassim.", "Jassim used 180°. Around a point it is 360°: x = 230°, a big angle.", ["Is it a full turn? Yes.", "360 − 130 = 230.", "Circle False."],
          "Frame: “It is false because angles around a point sum to 360°.”", "Trace the turn with a finger.", "Circling True. Response: “Can x be smaller than a right angle? Look at it.”",
          tools=[AN(230)]),
    ],
    "youdo": [
        N("In this problem we find a missing angle.", "360 − 60 = 300°.", ["1. Trace the full turn.", "2. 360 − 60.", "3. Write 300."], "Frame: “360° − 60° = 300°.”",
          "Number line from 60 to 360.", "Writing 120 (180 − 60). Response: “Full turn: 360.”", tell="“Around a point means 360°.”", tools=[AN(300)]),
        N("In this problem we find a missing angle.", "360 − 170 = 190°.", ["1. We know 170°.", "2. 360 − 170.", "3. Write 190."], "Frame: “360° − 170° = 190°.”",
          "Count on from 170 to 360.", "Writing 10. Response: “Use 360, not 180.”", tell="“Check: 170 + 190 = 360.”", tools=[AN(190)]),
        N("In this problem 3 right angles are known.", "90 + 90 + 90 = 270; 360 − 270 = 90°: 4 right angles make a full turn.",
          ["1. Add 3 right angles: 270.", "2. 360 − 270.", "3. Write 90."], "Frame: “4 right angles make 360°.”", "Show 4 square corners.", "Writing 360. Response: “c is one angle.”",
          tell="“The square marks mean 90°.”", tools=[AN(90)]),
        N("In this problem we know 2 angles.", "145 + 70 = 215; 360 − 215 = 145°.", ["1. Add 145 + 70.", "2. 360 − 215.", "3. Write 145."],
          "Frame: “The angles I know sum to 215°.”", "Bar model: 360 on top.", "Writing 215 (the sum). Response: “Now take it from 360.”", tell="“Add first, then subtract.”",
          tools=[AN(145)]),
        N("In this problem 2 angles make a whole.", "The whole is 70°. 70 − 30 = 40°.", ["1. Find the whole: 70°.", "2. The part: 30°.", "3. 70 − 30 = 40."],
          "Frame: “70° − 30° = 40°.”", "Paper angle pieces.", "Writing 100. Response: “The whole is 70: subtract.”", tell="“The dashed arc shows the whole.”", tools=[{"k": "angle", "deg": 70, "split": 30}]),
        N("In this problem we circle all that apply.", "A set goes around a point when its sum is 360°: 90 + 90 + 180, 200 + 160 and 120 + 120 + 120. 300 is not 360.",
          ["1. Add each set.", "2. Is it 360?", "3. Circle every set that makes 360."], "Frame: “___ + ___ + ___ = 360, so yes.”", "Give a number line from 0 to 360.",
          "Circling just one. Response: “Circle all: check every set.”", tell="“Circle all. Add each set.”", tools=[AN(360)]),
        N("In this problem we know 3 angles.", "190 + 65 + 48 = 303; 360 − 303 = 57°.", ["1. Add the 3 angles on the grid.", "2. 360 − 303.", "3. Write 57."],
          "Frame: “The angles I know sum to 303°.”", "Add 2 angles, then the third.", "Forgetting the 48. Response: “Check off each angle when you add it.”",
          tell="“Check off each angle you add.”", reveals="Adds 3 known angles, then subtracts. Skip if overloaded.", tools=[AN(57)]),
        N("In this problem 2 angles are equal.", "360 − 220 = 140 is shared by 2 equal angles: 140 ÷ 2 = 70°.", ["1. 360 − 220 = 140.", "2. 2 equal angles share 140.", "3. 140 ÷ 2 = 70."],
          "Frame: “The 2 angles share 140°, so each is 70°.”", "Fold the paper part in half.", "Writing 140. Response: “There are 2 angles marked c.”",
          tell="“Same letter means same size.”", reveals="Shares the rest equally. Skip if overloaded.", tools=[AN(70)]),
    ],
    "exit": [
        N("In this problem we find a missing angle.", "90 + 90 = 180; 360 − 180 = 180°.", ["Add, then subtract from 360."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 0 (180 − 180). Note it.", reveals="Uses 360° and a right-angle sum."),
        N("In this problem we find a missing angle.", "115 + 95 = 210; 360 − 210 = 150°.", ["Add, then subtract from 360."], "Read the question aloud.",
          "Read aloud.", "Taking only one angle from 360. Note it.", reveals="Adds the known angles first."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
import re as _re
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
                if isinstance(kw.get("steps"), list): kw["steps"] = [_re.sub(r"^\d+\. ", "", t) for t in kw["steps"]]
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


BM = lambda whole, parts, ans: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "°", "answer": ans}


def _pt(known, ans):
    """support card: a missing angle around a point (paper circle, then a bar model of 360)."""
    k = " + ".join(str(x) for x in known)
    tot = sum(known)
    c = ["Cut out a paper circle. Draw the angles from the center dot.", "Fold or turn it: all the angles fill the circle, a full turn, 360°."]
    c.append(f"Known angles: {k}" + (f" = {tot}°." if len(known) > 1 else "°.") + f" The rest of the circle: 360 − {tot} = {ans}°.")
    v = ["Bar model: the whole bar is 360°.", f"Parts: {', '.join(str(x) + '°' for x in known)} and ?.", f"? = 360 − {tot} = {ans}°."]
    return _sup(c, v, "“All the angles around a point make a full turn: 360°.”", [BM(360, list(known) + ["?"], ans), AN(ans)])


def _ln(whole, part, ans):
    return _sup([f"Make a {whole}° angle with 2 paper strips and a split fastener.", f"Mark the {part}° part. The other part is the gap: {ans}°."],
                [f"Bar model: whole {whole}°, parts {part}° and ?.", f"{whole} − {part} = {ans}."], "“The 2 parts make the whole angle.”",
                [{"k": "angle", "deg": whole, "split": part}, BM(whole, [part, "?"], ans)])


_add_support(L, {
    "prereq": [
        _sup(["Stand up. Make a full turn: 4 quarter turns.", "Put 4 square corners around a dot: 4 × 90° = 360°."], ["Draw a circle split into 4 right angles."],
             "“A full turn is 4 right angles: 360°.”", [AN(360), {"k": "turns", "turn": "full", "end": True}]),
        _sup(["Lay a ruler: a straight line is half a turn, 180°.", "Put the 70° piece on it. The gap is 110°."], ["Bar model: whole 180°, parts 70° and ?."],
             "“A straight line is 180°.”", [{"k": "angle", "deg": 180, "split": 70}, BM(180, [70, "?"], 110)]),
        _sup(["Count on from 130 with base 10: 70 to 200, then 160 to 360.", "70 + 160 = 230."], ["Number line 130 to 360: jump 70, then 160."],
             "“Count on from 130 to 360.”", [{"k": "numberline", "from": 100, "to": 360, "step": 10, "open": True, "jumps": [[130, 200, "+ 70"], [200, 360, "+ 160"]]}]),
    ],
    "ido": [_pt([130], 230), _pt([137, 157], 66),
            _sup(["Fold a paper circle into 3 equal parts.", "Each part is a third of 360°: 120°."], ["Bar model: 360° in 3 equal parts.", "360 ÷ 3 = 120."],
                 "“3 equal angles share the full turn.”", [{"k": "barmodel", "mode": "share", "total": 360, "groups": 3, "each": "?", "answer": 120}, AN(120)])],
    "wedo": [_pt([75], 285), _pt([100, 80, 110], 70), _ln(155, 75, 80),
             _sup(["Paper circle: mark the 130° angle.", "The rest of the circle is much bigger than a right angle: 230°.", "50° is the rest of a straight line, not of a full turn."],
                  ["Bar model: 360°, parts 130° and ?.", "Compare with a 180° bar: Jassim's 50° comes from 180."], "“Around a point is 360°, not 180°.”",
                  [BM(360, [130, "?"], 230), AN(230)])],
    "youdo": [_pt([60], 300), _pt([170], 190), _pt([90, 90, 90], 90), _pt([145, 70], 145), _ln(70, 30, 40),
              _sup(["For each set, cut paper angles of those sizes (or use the angle tool).", "Put them around a dot. Do they fill the circle exactly?"],
                   ["Add each set: 360, 300, 360, 360.", "Circle the sets that make 360."], "“Around a point means the sum is 360°.”",
                   [{"k": "angle", "deg": 180, "split": 90}, AN(300), {"k": "angle", "deg": 360, "split": 200}]),
              _pt([190, 65, 48], 57),
              _sup(["Paper circle: mark the 220° angle. The rest is 140°.", "Fold the rest in half: 2 equal angles of 70°."],
                   ["Bar model: 360°: 220° and 140°.", "Split 140 into 2 equal parts: 70 and 70."], "“Same letter, same size: share the rest equally.”",
                   [BM(360, [220, "?", "?"], 70), AN(70)])],
    "exit": [_pt([90, 90], 180), _pt([115, 95], 150)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 7.", steps=["Find 8 × 5 = 40.", "Add 8 × 2 = 16.", "40 + 16 = 56."],
       point="7 is 5 and 2, so 8 × 7 is 8 fives and 8 twos: 40 + 16 = 56.", ell="Frame: “8 groups of 7 is 56.”",
       tier2="Multiplication chart: row 8, column 7.", watch="Writing 54 or 64. Response: “8 fives and 8 twos.”",
       tools=[{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
       support=_sup(["Make 8 rows of 7 counters.", "Split each row: 5 and 2. 40 and 16.", "56."], ["Draw an 8 by 7 array split after 5 columns."],
                    "“8 sevens is 8 fives and 8 twos.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the perimeter of a rectangle.", steps=["The sides are 9, 4, 9, 4.", "9 + 4 + 9 + 4 = 26.", "Write 26 cm."],
       point="Perimeter is the distance all the way around: 2 long sides and 2 short sides.", ell="Frame: “The perimeter is 26 cm.”",
       tier2="Draw the rectangle on grid paper and label all 4 sides.", watch="Writing 13 (2 sides) or 36 (area). Response: “All 4 sides.”",
       tools=[{"k": "grid", "cols": 11, "rows": 6}],
       support=_sup(["Make the rectangle with cubes: 9 along, 4 up.", "Walk a finger around and count: 26."], ["Draw it. Write 9, 4, 9, 4 on the sides. Add."],
                    "“Perimeter: all the way around.”", [{"k": "grid", "cols": 11, "rows": 6}])),
    gd(intro="In this box we count tenths in 0.7.", steps=["0.7 is 7 tenths.", "Write 7."],
       point="The first digit after the decimal point is the tenths: 0.7 is 7 tenths.", ell="Frame: “0.7 is 7 tenths.”",
       tier2="Shade 7 parts of a tenths strip.", watch="Writing 70. Response: “Tenths, not hundredths.”",
       tools=[{"k": "decimalgrid", "grid": 10, "shaded": 7}],
       support=_sup(["Take a strip cut into 10 equal parts.", "Shade 7 parts: 7 tenths."], ["Place value chart O . t with 0 and 7."],
                    "“Each part is 1 tenth.”", [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}])),
    gd(intro="In this box we subtract 502 − 148.", steps=["Exchange: 502 is 4 hundreds, 9 tens, 12 ones.", "Ones 12 − 8 = 4. Tens 9 − 4 = 5. Hundreds 4 − 1 = 3.", "Write 354."],
       point="502 has 0 tens, so we exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ell="Frame: “I exchange 1 hundred for 10 tens.”",
       tier2="Count on from 148: 2 to 150, 350 to 500, 2 to 502: 354.", watch="Writing 446 (8 − 2). Response: “Top number first: 2 − 8, exchange.”",
       tools=[{"k": "column", "op": "-", "a": 502, "b": 148}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}],
       support=_sup(["Build 502 with base 10.", "Swap 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 148: 354 left."],
                    ["Number line: 148 jump 2 to 150, 350 to 500, 2 to 502.", "2 + 350 + 2 = 354."], "“Find the difference: count up from 148.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}, {"k": "numberline", "from": 100, "to": 520, "step": 20, "open": True, "jumps": [[148, 150, "+ 2"], [150, 500, "+ 350"], [500, 502, "+ 2"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "7"}],
        [{"k": "grid", "cols": 11, "rows": 6}, {"k": "array", "rows": 6, "cols": 11, "showTotal": True}, {"k": "areatiles", "cols": 11, "rows": 6}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "column", "op": "-", "a": 502, "b": 148}, {"k": "base10", "a": 502, "b": 148, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}],
    ],
    "prereq": [
        [{"k": "angle", "deg": 360}, {"k": "protractor", "deg": 360}, {"k": "turns", "turn": "full", "end": True}],
        [{"k": "angle", "deg": 110}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, "?"], "unit": "°", "answer": 110}, {"k": "protractor", "deg": 110}],
        [{"k": "numberline", "from": 130, "to": 360, "step": 10, "jumps": [[130, 200, ""], [200, 360, ""]]}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, "?"], "answer": 230}, {"k": "pvchart", "digits": "360"}],
    ],
    "ido": [
        [{"k": "angle", "deg": 230}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, "?"], "unit": "°", "answer": 230}, {"k": "protractor", "deg": 230}],
        [{"k": "angle", "deg": 66}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [137, 157, "?"], "answer": 66}, {"k": "protractor", "deg": 66}],
        [{"k": "angle", "deg": 120}, {"k": "barmodel", "mode": "share", "total": 360, "groups": 3, "each": "?", "answer": 120}, {"k": "protractor", "deg": 120}],
    ],
    "wedo": [
        [{"k": "angle", "deg": 285}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [75, "?"], "unit": "°", "answer": 285}, {"k": "protractor", "deg": 285}],
        [{"k": "angle", "deg": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [100, 80, 110, "?"], "unit": "°", "answer": 70}, {"k": "protractor", "deg": 70}],
        [{"k": "angle", "deg": 155, "split": 75}, {"k": "barmodel", "mode": "partwhole", "whole": 155, "parts": [75, "?"], "unit": "°", "answer": 80}, {"k": "protractor", "deg": 155}],
        [{"k": "angle", "deg": 230}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, "?"], "unit": "°", "answer": 230}, {"k": "protractor", "deg": 230}],
    ],
    "youdo": [
        [{"k": "angle", "deg": 300}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [60, "?"], "unit": "°", "answer": 300}, {"k": "protractor", "deg": 300}],
        [{"k": "angle", "deg": 190}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [170, "?"], "unit": "°", "answer": 190}, {"k": "protractor", "deg": 190}],
        [{"k": "angle", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, 90, "?"], "unit": "°", "answer": 90}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 145}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [145, 70, "?"], "unit": "°", "answer": 145}, {"k": "protractor", "deg": 145}],
        [{"k": "angle", "deg": 70, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [30, "?"], "unit": "°", "answer": 40}, {"k": "protractor", "deg": 70}],
        [{"k": "angle", "deg": 360}, {"k": "protractor", "deg": 360}, {"k": "turns", "start": "up", "turn": "full", "dir": "clockwise"}],
        [{"k": "angle", "deg": 57}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [190, 65, 48, "?"], "unit": "°", "answer": 57}, {"k": "protractor", "deg": 57}],
        [{"k": "angle", "deg": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [220, "?", "?"], "unit": "°", "answer": 70}, {"k": "protractor", "deg": 70}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, "?"], "unit": "°", "answer": 180}, {"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [115, 95, "?"], "unit": "°", "answer": 150}, {"k": "angle", "deg": 150}, {"k": "protractor", "deg": 150}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "grid", "cols": 11, "rows": 6}, {"k": "grid", "cols": 11, "rows": 6}),
        ({"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}),
        ([{"k": "base10", "a": 502, "b": 148, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "502"}], {"k": "numberline", "from": 100, "to": 520, "step": 20, "open": True, "jumps": [[148, 150, "+ 2"], [150, 500, "+ 350"], [500, 502, "+ 2"]]}),
    ],
    "prereq": [
        ({"k": "angle", "deg": 360}, {"k": "angle", "deg": 360}),
        ({"k": "angle", "deg": 180, "split": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, "?"], "unit": "°", "answer": 110}),
        ([{"k": "base10", "a": 360, "b": 130, "op": "-"}, {"k": "pvchart", "digits": "360"}], {"k": "numberline", "from": 100, "to": 360, "step": 10, "open": True, "jumps": [[130, 200, "+ 70"], [200, 360, "+ 160"]]}),
    ],
    "ido": [
        ({"k": "angle", "deg": 230}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, "?"], "unit": "°", "answer": 230}),
        ({"k": "angle", "deg": 66}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [137, 157, "?"], "unit": "°", "answer": 66}),
        ({"k": "barmodel", "mode": "share", "total": 360, "groups": 3, "each": "?", "answer": 120}, {"k": "barmodel", "mode": "share", "total": 360, "groups": 3, "each": "?", "answer": 120}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 285}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [75, "?"], "unit": "°", "answer": 285}),
        ({"k": "angle", "deg": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [100, 80, 110, "?"], "unit": "°", "answer": 70}),
        ({"k": "angle", "deg": 155, "split": 75}, {"k": "barmodel", "mode": "partwhole", "whole": 155, "parts": [75, "?"], "unit": "°", "answer": 80}),
        ({"k": "angle", "deg": 230}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, "?"], "unit": "°", "answer": 230}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 300}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [60, "?"], "unit": "°", "answer": 300}),
        ({"k": "angle", "deg": 190}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [170, "?"], "unit": "°", "answer": 190}),
        ({"k": "angle", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, 90, "?"], "unit": "°", "answer": 90}),
        ({"k": "angle", "deg": 145}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [145, 70, "?"], "unit": "°", "answer": 145}),
        ({"k": "angle", "deg": 70, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [30, "?"], "unit": "°", "answer": 40}),
        ({"k": "angle", "deg": 180, "split": 90}, {"k": "angle", "deg": 300}),
        ({"k": "angle", "deg": 57}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [190, 65, 48, "?"], "unit": "°", "answer": 57}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [220, "?", "?"], "unit": "°", "answer": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [220, "?", "?"], "unit": "°", "answer": 70}),
    ],
    "exit": [
        ({"k": "angle", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, "?"], "unit": "°", "answer": 180}),
        ({"k": "angle", "deg": 150}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [115, 95, "?"], "unit": "°", "answer": 150}),
    ],
})
# ---- end best tools ----
