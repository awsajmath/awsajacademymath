"""Kindergarten · Compare volume.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach, TA worksheet and its Guide D teaching guide (Curriculum Hub). Compare the water inside two or more
containers with more and less (no numbers or units), say it both ways, find a possible volume, half full, and the
width trap (same level, wider glass, more water). Test formats added: true or false (Eman), order, circle. Pictures
are our own: plain clear glasses, bottles and pitchers. Year build yb52 (24 Nov)."""
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, nc, svg, glass, eglass,
                        glasses_ab, cglass, JUG, CT, NT, cube_scale)
from defs._yb38 import domino, towers

ML = choices(["more", "less"])


def ab(*gl, gap=60):
    """glasses already drawn (cglass with labels) side by side."""
    return nc(svg.side_by_side(*gl, gap=gap))


def draw_pair(a, b):
    """glass A and glass B; None = an empty glass to draw the water in."""
    from defs._yb52 import lab_glass, W
    return W(svg.side_by_side(lab_glass(a or 0, "A", "glass", 1.2, 30), lab_glass(b or 0, "B", "glass", 1.2, 30), gap=70))


WARM4 = [
    Wm(wq("Add.", domino(3, 3), "3 + 3 = {B}"), "6", "3 + 3 = ___", "Add within 10", "fluency"),
    Wm(wq("Circle the words.", glass(0.92, "glass", 0.9)) + choices(["nearly empty", "nearly full"]), "nearly full",
       "Is the glass nearly empty or nearly full?", "Full and empty", "last week"),
    Wm(wq("Count the cubes.", cube_scale("ball", 6, s=70, lab=False, cube=22, W_=260), "{B} cubes"), "6", "The ball is ___ cubes.",
       "Compare mass", "last week"),
    Wm(wq("Find the difference.", towers(9, 6, s=22, nums=True), "{B}"), "3", "9 cubes and 6 cubes. The difference is ___.", "Difference", "last term"),
]

L = dict(
    id="K_Compare_volume", warm_h=30, check_h=48,
    tools=["jug", "cube", "counters"],
    grade="Kindergarten",
    title="Compare volume",
    ican="I can compare the water in 2 glasses. I can say more and less.",
    ccss="K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 5 · Step 5",
    prereq=[
        dict(q=wq("Circle the word.", glass(1, "glass", 0.8)) + choices(["empty", "full"]), a="full", slide="Is the glass empty or full?"),
        dict(q=wq("Circle the words.", glass(0.15, "glass", 0.8)) + choices(["nearly empty", "nearly full"]), a="nearly empty",
             slide="Is the glass nearly empty or nearly full?"),
        dict(q=wq("Circle the bigger number.") + choices(["4", "7"]), a="7", slide="Which is bigger: 4 or 7?"),
    ],
    intro=dict(
        vocab=[("more", "a bigger amount"), ("less", "a smaller amount"), ("half full", "water halfway up")],
        svg=glasses_ab([0.8, 0.3], s=1.1, gap=70),
        rule="Look at the water inside. The glass with more water has a greater volume.",
        stem="Glass A has more water than glass B. Glass B has less water than glass A.",
    ),
    ido=[
        dict(prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.85, 0.3]), work=ML, a="more",
             notes="Same glasses. A's water is higher, so A has more water. Say it the other way: B has less."),
        dict(prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.2, 0.7]), work=ML, a="less",
             notes="A's water is lower: A has less water than B."),
        dict(prompt="Circle the glass that is half full.", svg=glasses_ab([0.15, 0.5, 1], s=1.05, gap=40), work=choices(["A", "B", "C"]), a="B",
             notes="Half full: the water is halfway up the glass."),
    ],
    wedo=[
        dict(prompt="Bottle A has ___ water than bottle B. Circle the word.", svg=glasses_ab([0.3, 0.9], ["bottle", "bottle"]), work=ML, a="less"),
        dict(prompt="Circle the glass with the most water.", svg=glasses_ab([0.5, 0.9, 0.2, 0], s=0.95, gap=32), work=choices(["A", "B", "C", "D"]), a="B"),
        dict(prompt="Eman says: “They have the same water. The water is at the same height.” Circle True or False.",
             svg=ab(cglass(0.5, w=60, h=150, label="A"), cglass(0.5, w=150, h=150, label="B")), work=TF,
             a="False. B is wider, so B has more water."),
        dict(prompt="Glass A has more water than glass B. Draw the water in glass B.", svg=draw_pair(0.8, None), a="any water lower than A's"),
    ],
    youdo=[
        dict(stars=1, prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.9, 0.2]), work=ML, a="more"),
        dict(stars=1, prompt="Glass A has ___ water than glass B. Circle the word.", svg=glasses_ab([0.1, 0.6]), work=ML, a="less"),
        dict(stars=1, prompt="Circle the glass that is half full.", svg=glasses_ab([1, 0.5, 0.1], s=1.05, gap=40), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Circle the glass with the least water.", svg=glasses_ab([0.6, 0.15, 0.9, 0.4], s=0.95, gap=32),
             work=choices(["A", "B", "C", "D"]), a="B"),
        dict(stars=2, prompt="Pitcher B has ___ water than pitcher A. Circle the word.", svg=glasses_ab([0.75, 0.35], ["jug", "jug"], s=1.0), work=ML, a="less"),
        dict(stars=2, prompt="Order from least to most water. Write the letters. Least first.", svg=glasses_ab([0.6, 0.2, 0.9], s=1.0, gap=40),
             work=fr("{S} {S} {S}"), a="B, A, C"),
        dict(stars=3, prompt="Tariq says: “They have the same water.” Circle True or False.",
             svg=ab(cglass(0.6, w=150, h=140, label="A"), cglass(0.6, w=60, h=140, label="B")), work=TF, a="False. A is wider, so A has more water."),
        dict(stars=3, prompt="Glass A has less water than glass B. Draw the water in glass A.",
             svg=draw_pair(None, 0.7), a="any water lower than B's"),
    ],
    exit=[
        dict(wide=True, prompt="A is nearly full. B is nearly empty. A has ___ water than B. Circle the word.", svg=glasses_ab([0.88, 0.12]),
             work=ML, a="more"),
        dict(wide=True, prompt="Draw the water. Make the glass half full.", svg=eglass("glass", 1.2), a="water halfway up"),
    ],
)
L["student_intro"] = "In this lesson we will compare the water in glasses. We will say more and less."
finish_warm(L, WARM4, "Give cubes for boxes 1, 3 and 4; show a real nearly full glass for box 2.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 5 · Compare volume"
L["guide_url"] = "https://drive.google.com/file/d/1fF59-YK3vnLND2sUQFmW_Q2klF6Rlr3m/view"
L["guide"] = guide(
    one="We compare the water inside containers and say “Glass A has more / less water than glass B”, using the amount inside, not the size of the glass.",
    dnm="say it both ways (A has more, B has less). Same height of water in a wider glass is more water. Half full means halfway up.",
    model="Two identical clear glasses side by side with different amounts of water, then two glasses of different widths.",
    avoid="Numbers, mL and L, measuring pitchers.",
    strands=["add within 10 (fluency)", "full and empty (last week)", "compare mass (last week)", "difference (last term)"],
    checks=["Is the glass empty or full?", "Nearly empty or nearly full?", "Which is bigger, 4 or 7?"],
    gate="if a child cannot describe one glass as empty, nearly empty, nearly full or full, stay there: run the instructional assistant pre-teach (2 identical glasses, fill one, “What do you notice?”).",
    vocab=[("more", "a bigger amount"), ("less", "a smaller amount"), ("half full", "water halfway up")],
    words=["“Which glass has more water? Which has less?”", "“Say it the other way.”", "“How much water could be in glass B?”",
           "“Same height of water, but look at the width.”"],
    routine="See the 2 levels, point to the higher one, say more, say it the other way with less.",
    route=["Describe one glass (empty to full).", "Compare 2 glasses: more or less?", "Say it both ways.", "Find the most and the least of 4.",
           "Half full: halfway up.", "Width: same level, wider glass has more.", "Draw a possible volume."],
    ido_watch=["<b>Mixes up more and less:</b> point to the higher water: “This one has more.”",
               "<b>Says half full for any middle level:</b> “Is the water halfway up?”"],
    talk="Partner A says “Glass A has more water than glass B.” Partner B says it the other way: “Glass B has less water than glass A.”",
    wedo_watch=["<b>Agrees with Eman (same level, same water):</b> pour both into 2 identical glasses: “Different widths, different volume.”",
                "<b>Draws B fuller than A:</b> “B has less. Draw lower than A.”"],
    stuck="Forced choice: “Which has more?” Then: “So the other one has ...?” (less).",
    indep="Check every student's first ★ problem within 2 minutes. Clear glasses and water at the front. Read each sentence aloud.",
    skip="Protect: compare a pair with more and less. Leave Tariq's width problem and ordering until the pair is secure.",
    exits=["More: compares nearly full and nearly empty.", "Half full: draws the water halfway up."],
    show="Two same-height glasses of different widths, filled to the same level. “Same volume? How do you know?” Listen for “different widths”.",
    stems="“Glass A has more water than glass B.” “Glass B has less water than glass A.” “The glass is half full.” “They have different widths, so the volume is different.”",
    support="Two identical clear glasses, one wide and one thin glass, a pitcher of water, word cards: more, less, half full.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: more, less, half full.",
                      point="When the glasses are the same, the higher water is more water. Volume is the amount inside, not the size of the glass.",
                      ell="Point to the higher water and say “more”; point to the lower water and say “less”. Students copy with hands high and low.",
                      student="“Glass A has more water than glass B.” Rehearse: choral, partner, on your own.",
                      tier2="Use 2 identical clear glasses and pour different amounts while students watch.",
                      watch="Students who say more for the taller glass. Response: “Look at the water inside.”")

attach(L, {
    "prereq": [
        N("In this problem we describe a glass.", "Water to the top is full.", ["Look at the water.", "Circle full."], "Frame: “The glass is full.”",
          "Real full glass.", "Circling empty. Response: “Is there water?”", tools=[JUG(1)]),
        N("In this problem we describe a glass.", "A little water at the bottom is nearly empty.", ["Find the level.", "Circle nearly empty."],
          "Frame: “The glass is nearly empty.”", "Real glass with a little water.", "Circling nearly full. Response: “Is the water high or low?”", tools=[JUG(0.15)],
          stuck="Gate: if the 4 words are not secure, stay on describing one glass."),
        N("In this problem we find the bigger number.", "7 comes after 4: 7 is bigger.", ["Count to 7.", "Circle 7."], "Frame: “7 is bigger than 4.”",
          "Towers of 4 and 7.", "Circling 4. Response: “Which tower is taller?”", tools=[{"k": "compare", "a": 4, "b": 7}, NT(0, 10)]),
    ],
    "ido": [
        N("In this problem we compare 2 glasses.", "The glasses are the same, so the higher water is more: A has more.", ["Find each level.", "A is higher.", "Circle more."],
          "Frame: “Glass A has more water than glass B.”", "Pour into 2 identical glasses.", "Circling less. Response: “Which water is higher?”",
          say="“Which glass has more water? Say it the other way.”", tools=[JUG(0.85, 0.3)]),
        N("In this problem we compare 2 glasses.", "A's water is lower: A has less.", ["Find each level.", "A is lower.", "Circle less."],
          "Frame: “Glass A has less water than glass B.”", "Point low then high.", "Circling more. Response: “Is A's water higher or lower?”", tools=[JUG(0.2, 0.7)]),
        N("In this problem we find half full.", "Half full is halfway up the glass.", ["Find the middle of each glass.", "B is halfway.", "Circle B."],
          "Frame: “Glass B is half full.”", "Fold a paper glass in half to see halfway.", "Circling C (full). Response: “Halfway, not the top.”", tools=[JUG(0.15, 0.5, 1)]),
    ],
    "wedo": [
        N("In this problem we compare 2 bottles.", "Bottle A's water is lower: less.", ["Find each level.", "Circle less."], "Partner says it both ways.",
          "Real bottles.", "Circling more. Response: “Which is lower?”", tools=[JUG(0.3, 0.9)]),
        N("In this problem we find the most water.", "The highest water in the same glasses is the most: B.", ["Look at all 4.", "Find the highest water.", "Circle B."],
          "Frame: “Glass B has the most water.”", "Line up 4 real glasses.", "Circling D (empty). Response: “Most water is the highest.”", tools=[JUG(0.5, 0.9, 0.2)]),
        N("In this problem Eman thinks the same height means the same water.", "B is wider, so the same height holds more water in B.",
          ["The water is the same height.", "B is wider.", "B has more.", "Circle False."], "Frame: “False. B is wider, so B has more.”",
          "Pour each into 2 identical glasses to check.", "Circling True. Response: “Look at the width too.”", tools=[JUG(0.5, 0.5)]),
        N("In this problem we draw water in glass B.", "B has less than A, so B's water is lower: many answers work.", ["Look at A's water.", "Draw B's water lower.", "Color under it."],
          "Frame: “B has less water than A.”", "Point to A's level first.", "Drawing B higher. Response: “Less is lower.”", tools=[JUG(0.8, 0.3)]),
    ],
    "youdo": [
        N("In this problem we compare 2 glasses.", "A's water is higher: more.", ["Find each level.", "Circle more."], "Frame: “Glass A has more water.”",
          "Point high and low.", "Circling less. Response: “Which is higher?”", tell="“Higher water is more water.”", tools=[JUG(0.9, 0.2)]),
        N("In this problem we compare 2 glasses.", "A's water is lower: less.", ["Find each level.", "Circle less."], "Frame: “Glass A has less water.”",
          "Point high and low.", "Circling more. Response: “Which is lower?”", tell="“Look at A first.”", tools=[JUG(0.1, 0.6)]),
        N("In this problem we find half full.", "Halfway up: B.", ["Find the middle.", "Circle B."], "Frame: “Glass B is half full.”",
          "Paper glass folded in half.", "Circling A. Response: “Halfway, not the top.”", tell="“Half full is halfway up.”", tools=[JUG(1, 0.5, 0.1)]),
        N("In this problem we find the least water.", "The lowest water is the least: B.", ["Look at all 4.", "Find the lowest.", "Circle B."],
          "Frame: “Glass B has the least water.”", "Line up real glasses.", "Circling C (most). Response: “Least is the lowest.”",
          tell="“Least: the lowest water.”", tools=[JUG(0.6, 0.15, 0.9)]),
        N("In this problem we compare 2 pitchers.", "Pitcher B's water is lower: B has less.", ["Read: pitcher B.", "B is lower.", "Circle less."], "Frame: “Pitcher B has less water than pitcher A.”",
          "Point to B first.", "Answering for A (more). Response: “The sentence starts with B.”", tell="“Read which pitcher comes first.”", tools=[JUG(0.75, 0.35)]),
        N("In this problem we order 3 glasses.", "Least to most: B, A, C.", ["Find the lowest: B.", "Then A.", "Then C."], "Frame: “B has the least. C has the most.”",
          "Line up real glasses.", "Starting with the most. Response: “Least first.”", tell="“Start with the lowest water.”", tools=[JUG(0.6, 0.2, 0.9)]),
        N("In this problem Tariq thinks the same height is the same water.", "A is wider, so A has more water.", ["Same height.", "A is wider.", "Circle False."],
          "Frame: “False. A is wider, so A has more.”", "Real wide and thin glasses.", "Circling True. Response: “Look at the width.”",
          tell="“Look at how wide the glass is.”", reveals="Uses width, not only the level. Skip if overloaded.", tools=[JUG(0.6, 0.6)]),
        N("In this problem we draw water in glass A.", "A has less than B, so A's water is lower than B's.", ["Look at B's water.", "Draw A's water lower.", "Color under it."],
          "Frame: “A has less water than B.”", "Point to B's level first.", "Drawing A higher. Response: “Less is lower.”",
          tell="“There is more than 1 answer.”", reveals="Draws a possible volume. Skip if overloaded.", tools=[JUG(0.3, 0.7)]),
    ],
    "exit": [
        N("In this problem we compare nearly full and nearly empty.", "Nearly full has more.", ["Circle more."], "Read the sentence aloud.",
          "Read aloud; no prompting.", "Circling less. Note it.", reveals="Compares volume with more and less.", tools=[JUG(0.88, 0.12)]),
        N("In this problem we draw half full.", "Water halfway up.", ["Draw the water."], "Read the words aloud.", "Read aloud.",
          "Drawing full. Note it.", reveals="Shows half full.", tools=[JUG(0.5)]),
    ],
})
finish(L)

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _two(a, b, la="glass A", lb="glass B", ask="A"):
    """Support: compare the water in 2 same containers."""
    hi, lo = (la, lb) if a > b else (lb, la)
    return dict(concrete=[f"Fill 2 same clear cups: {la} {'high' if a > b else 'low'}, {lb} {'low' if a > b else 'high'}.",
                          "Put them side by side on the table.", f"Touch the water tops. The higher water is more: {hi}."],
                visual=["Draw a line at each water top.", f"Color under the lines. {hi} has more color."],
                say=f"“The cups are the same, so higher water is more water. {hi} has more. {lo} has less.”",
                tools=[JUG(a, b)])


def _half(*lv):
    i = lv.index(0.5)
    L_ = "ABC"[i]
    return dict(concrete=["Fold a paper cup shape in half: the fold is halfway.", "Fill a clear cup to the fold line.", f"Find the cup that looks the same: {L_}."],
                visual=["Draw a line across the middle of each glass.", f"The water that stops at the line is half full: {L_}."],
                say="“Half full: the water stops halfway up. Not the top, not the bottom.”", tools=[JUG(*lv)])


_SUP = {
    "prereq": [dict(concrete=["Fill a clear cup to the top.", "Can we add more? No: it is full."], visual=["Color the glass all the way up.", "Full: no empty space."],
                    say="“Water to the top: the glass is full.”", tools=[JUG(1, 0)]),
               dict(concrete=["Pour a little water in a clear cup.", "Point: water low at the bottom.", "It is nearly empty."],
                    visual=["Color only the bottom of the glass.", "Most of the glass is empty."], say="“A little water at the bottom: nearly empty.”", tools=[JUG(0.15, 0.9)]),
               dict(concrete=["Build towers of 4 and 7 cubes.", "Stand them side by side: 7 is taller."], visual=["Draw 4 dots and 7 dots in rows.", "Match them: 7 has dots left over."],
                    say="“7 has more. 7 is bigger than 4.”", tools=[{"k": "compare", "a": 4, "b": 7}, NT(0, 10)])],
    "ido": [_two(0.85, 0.3), _two(0.2, 0.7), _half(0.15, 0.5, 1)],
    "wedo": [_two(0.3, 0.9, "bottle A", "bottle B"),
             dict(concrete=["Fill 4 same cups to different heights, 1 empty.", "Line them up.", "Find the highest water: B."],
                  visual=["Draw a line at each water top.", "Ring the highest line: B."], say="“Same glasses: the highest water is the most water.”",
                  tools=[JUG(0.5, 0.9, 0.2)]),
             dict(concrete=["Fill a thin glass and a wide bowl to the same height.", "Pour each into 2 same cups.", "The wide one fills more: B has more."],
                  visual=["Draw both glasses. Color the water.", "The wide glass has more color inside."], say="“Same height, but B is wider. Wider holds more water.”",
                  tools=[JUG(0.5, 0.5)]),
             dict(concrete=["Fill cup A nearly to the top.", "Pour less into cup B: stop below A's water.", "Compare: B is lower."],
                  visual=["Draw a dotted line at A's water top across to B.", "Draw B's water below the dotted line."], say="“B has less, so its water is lower than A's.”",
                  tools=[JUG(0.8, 0.3)])],
    "youdo": [_two(0.9, 0.2), _two(0.1, 0.6), _half(1, 0.5, 0.1),
              dict(concrete=["Fill 4 same cups to different heights.", "Line them up.", "Find the lowest water: B."],
                   visual=["Draw a line at each water top.", "Ring the lowest line: B."], say="“Same glasses: the lowest water is the least water.”",
                   tools=[JUG(0.6, 0.15, 0.4)]),
              _two(0.75, 0.35, "pitcher A", "pitcher B"),
              dict(concrete=["Fill 3 same cups like A, B and C.", "Move the lowest (B) to the left.", "Then A, then the highest (C)."],
                   visual=["Draw a line at each water top.", "Number them 1, 2, 3 from lowest to highest: B, A, C."], say="“Least first: B, then A, then C.”",
                   tools=[JUG(0.6, 0.2, 0.9)]),
              dict(concrete=["Fill a wide bowl and a thin glass to the same height.", "Pour each into 2 same cups.", "The wide one fills more: A has more."],
                   visual=["Draw both glasses. Color the water.", "The wide glass A has more color inside."], say="“Same height, but A is wider. Wider holds more water.”",
                   tools=[JUG(0.6, 0.6)]),
              dict(concrete=["Fill cup B to the B line.", "Pour less into cup A: stop below B's water.", "Compare: A is lower."],
                   visual=["Draw a dotted line at B's water top across to A.", "Draw A's water below the dotted line."], say="“A has less, so its water is lower than B's.”",
                   tools=[JUG(0.3, 0.7)])],
    "exit": [_two(0.88, 0.12),
             dict(concrete=["Fold a paper glass in half.", "Fill a clear cup to the fold height."], visual=["Draw a line across the middle of the glass.", "Color the water up to the line."],
                  say="“Half full: water up to the middle.”", tools=[JUG(0.5)])],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 3 and 3.", steps=["Count the dots on each side: 3 and 3.", "Count on: 4, 5, 6.", "Write 6."],
        point="3 and 3 make 6: we put both parts together.", ell="Frame: “3 and 3 make 6.”", tier2="Use 3 red and 3 yellow counters.",
        watch="Writing 3 (one side). Say: “Count both sides.”", tools=[{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
        support=dict(concrete=["Put 3 red and 3 yellow counters on a ten frame.", "Count all: 6."], visual=["Draw a part-whole: parts 3 and 3.", "Count all the dots: 6."],
                     say="“3 and 3 more make 6.”", tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}])),
    _gd(intro="In this box we describe 1 glass.", steps=["Look at the water.", "It is near the top.", "Circle nearly full."],
        point="Water near the top, but not at the top, is nearly full.", ell="Frame: “The glass is nearly full.”", tier2="Show a real nearly full glass.",
        watch="Circling nearly empty. Say: “Is the water high or low?”", tools=[JUG(0.85)],
        support=dict(concrete=["Fill a clear cup almost to the top.", "Can it take a little more? Yes: nearly full."],
                     visual=["Color the glass almost to the top.", "Leave a small gap at the top."], say="“Almost to the top: nearly full.”", tools=[JUG(0.85, 1)])),
    _gd(intro="In this box we count the cubes that balance the ball.", steps=["Touch each cube once.", "Count: 1 to 6.", "Write 6."],
        point="The ball balances 6 cubes, so the ball has the mass of 6 cubes.", ell="Frame: “The ball is 6 cubes.”", tier2="Use a real balance and cubes.",
        watch="Counting a cube twice. Say: “Touch each one once.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube"] * 6}],
        support=dict(concrete=["Put a ball on a balance.", "Add cubes to the other side until it is level.", "Count the cubes: 6."],
                     visual=["Cross out each cube in the picture as you count.", "Write 6."], say="“Level means the same mass: the ball is 6 cubes.”",
                     tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube"] * 6}])),
    _gd(intro="In this box we find the difference between 9 and 6.", steps=["Line up the towers.", "Count the extra cubes on 9: 3.", "Write 3."],
        point="The difference is how many more: 9 is 3 more than 6.", ell="Frame: “The difference is 3.”", tier2="Build towers of 9 and 6 cubes.",
        watch="Writing 9 or 15. Say: “Only count the cubes that stick up.”", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 9}, {"label": "B", "value": 6}], "diff": "?", "answer": 3}],
        support=dict(concrete=["Build towers of 9 and 6 cubes side by side.", "Snap off the cubes that are taller: 3."],
                     visual=["Draw 9 dots and 6 dots in rows.", "Match them 1 to 1.", "Count the dots left over: 3."], say="“9 has 3 more than 6. The difference is 3.”",
                     tools=[{"k": "compare", "a": 9, "b": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "flashdots", "n": 6, "style": "tenframe", "seconds": 2, "parts": [3, 3]}, {"k": "tenframe", "count": 6}],
        [{"k": "jug", "scale": False, "jugs": [0.85]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}],
        [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 6}, {"k": "sorter", "items": ["ball", "cube"], "groups": ["heavier", "lighter"]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 9}, {"label": "B", "value": 6}], "diff": "?", "answer": 3}, {"k": "tenframe", "count": 3}],
    ],
    "prereq": [
        [{"k": "jug", "scale": False, "jugs": [1]}, {"k": "jug", "value": 10, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [0.15]}, {"k": "jug", "value": 2, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}],
        [{"k": "compare", "a": 4, "b": 7}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [4, 7]}],
    ],
    "ido": [
        [{"k": "jug", "scale": False, "jugs": [0.85, 0.3]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.85, 0.3], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.2, 0.7]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.2, 0.7], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 2, "color": "blue"}, {"name": "B", "len": 7, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.15, 0.5, 1]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.15, 0.5, 1], "mode": "pour"}, {"k": "jug", "value": 5, "max": 10, "step": 1, "unit": "cups"}],
    ],
    "wedo": [
        [{"k": "jug", "scale": False, "jugs": [0.3, 0.9]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.9], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "blue"}, {"name": "B", "len": 9, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.5, 0.9, 0.2]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.5, 0.9, 0.2], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 5, "color": "blue"}, {"name": "B", "len": 9, "color": "blue"}, {"name": "C", "len": 2, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.5, 0.5]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 0.5], "mode": "pour"}, {"k": "jug", "value": 5, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.8, 0.3], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "blue"}]}],
    ],
    "youdo": [
        [{"k": "jug", "scale": False, "jugs": [0.9, 0.2]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.2], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 9, "color": "blue"}, {"name": "B", "len": 2, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.1, 0.6]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.1, 0.6], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 1, "color": "blue"}, {"name": "B", "len": 6, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [1, 0.5, 0.1]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.5, 0.1], "mode": "pour"}, {"k": "jug", "value": 5, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.15, 0.9]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.6, 0.15, 0.9], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "blue"}, {"name": "B", "len": 2, "color": "blue"}, {"name": "C", "len": 9, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.75, 0.35]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.75, 0.35], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 4, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.2, 0.9]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.6, 0.2, 0.9], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "blue"}, {"name": "B", "len": 2, "color": "blue"}, {"name": "C", "len": 9, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.6, 0.6]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.6, 0.6], "mode": "pour"}, {"k": "jug", "value": 6, "max": 10, "step": 1, "unit": "cups"}],
        [{"k": "jug", "scale": False, "jugs": [0.3, 0.7]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.7], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "blue"}, {"name": "B", "len": 7, "color": "blue"}]}],
    ],
    "exit": [
        [{"k": "jug", "scale": False, "jugs": [0.88, 0.12]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.88, 0.12], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 9, "color": "blue"}, {"name": "B", "len": 1, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.5]}, {"k": "jug", "value": 5, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.5], "mode": "scoops", "holds": [5], "scoop": "cup"}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 3, "count2": 3}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}),
        ({"k": "jug", "scale": False, "jugs": [0.85]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 3, "color": "red"}]}),
        ({"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 6}),
        ({"k": "cube", "towers": [9, 6]}, {"k": "compare", "a": 9, "b": 6}),
    ],
    "prereq": [
        ({"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [1]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.15]}),
        ({"k": "cube", "towers": [4, 7]}, {"k": "compare", "a": 4, "b": 7}),
    ],
    "ido": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.85, 0.3], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.85, 0.3]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.2, 0.7], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.2, 0.7]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.15, 0.5, 1], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.15, 0.5, 1]}),
    ],
    "wedo": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.9]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.5, 0.9, 0.2], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.9, 0.2]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.5, 0.5], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.5, 0.5]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.8, 0.3], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
    ],
    "youdo": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.9, 0.2], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.9, 0.2]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.1, 0.6], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.1, 0.6]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.5, 0.1], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0.5, 0.1]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.6, 0.15, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.6, 0.15, 0.9]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.75, 0.35], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.75, 0.35]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.6, 0.2, 0.9], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.6, 0.2, 0.9]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.6, 0.6], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.6, 0.6]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.3, 0.7], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.3, 0.7]}),
    ],
    "exit": [
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.88, 0.12], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.88, 0.12]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.5], "mode": "scoops", "holds": [5], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.5]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
        dict(mode='hold_up', card='word', prompt='Show the nearly empty card or the nearly full card.', choices=['nearly empty', 'nearly full'], answer='nearly full', correct_when='Shows nearly full: nearly full', tool={'k': 'jug', 'scale': False, 'jugs': [0.85]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 9}, {'label': 'B', 'value': 6}], 'diff': '?', 'answer': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the empty card or the full card.', choices=['empty', 'full'], answer='full', correct_when='Shows full: full', tool={'k': 'jug', 'scale': False, 'jugs': [1]}),
        dict(mode='hold_up', card='word', prompt='Show the nearly empty card or the nearly full card.', choices=['nearly empty', 'nearly full'], answer='nearly empty', correct_when='Shows nearly empty: nearly empty', tool={'k': 'jug', 'scale': False, 'jugs': [0.15]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'compare', 'a': 4, 'b': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='more', correct_when='Shows more: more', tool={'k': 'jug', 'scale': False, 'jugs': [0.85, 0.3]}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: less', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.7]}),
        dict(mode='point', prompt='Point to the glass that is half full.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.15, 0.5, 1]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: less', tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.9]}),
        dict(mode='point', prompt='Point to the glass with the most water.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0.9, 0.2]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Eman right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. B is wider, so B has more water.', tool={'k': 'jug', 'scale': False, 'jugs': [0.5, 0.5]}),
        dict(mode='build', prompt='Use water in the pitcher to show the water in glass B.', correct_when="Builds it: any water lower than A's", tool={'k': 'jug', 'scale': False, 'jugs': [0.8, 0.3]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='more', correct_when='Shows more: more', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.2]}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: less', tool={'k': 'jug', 'scale': False, 'jugs': [0.1, 0.6]}),
        dict(mode='point', prompt='Point to the glass that is half full.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.5, 0.1]}),
        dict(mode='point', prompt='Point to the glass with the least water.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.15, 0.9]}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: less', tool={'k': 'jug', 'scale': False, 'jugs': [0.75, 0.35]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.2, 0.9]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A is wider, so A has more water.', tool={'k': 'jug', 'scale': False, 'jugs': [0.6, 0.6]}),
        dict(mode='build', prompt='Use water in the pitcher to show the water in glass A.', correct_when="Builds it: any water lower than B's", tool={'k': 'jug', 'scale': False, 'jugs': [0.3, 0.7]}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the more card, the fewer card or the same card.', choices=['more', 'fewer', 'same'], answer='more', correct_when='Shows more: more', tool={'k': 'jug', 'scale': False, 'jugs': [0.88, 0.12]}),
        dict(mode='build', prompt='Use water in the pitcher to make the glass half full.', correct_when='Builds it: water halfway up', tool={'k': 'jug', 'scale': False, 'jugs': [0.5]}),
    ],
})
