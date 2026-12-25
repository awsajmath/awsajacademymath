"""Kindergarten · Full and empty.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 4 teaching slides, worksheet, answers, true or false, TA
pre-teach, TA worksheet and its Guide D teaching guide (Curriculum Hub). Capacity is the most a container can hold;
volume is what is inside now, described in words only: empty, nearly empty, nearly full, full. No numbers or units.
Test formats added: circle all that apply, true or false (Faisal). Pictures are our own: plain clear containers with
water. Year build yb52 (24 Nov)."""
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, choices, TF, wq, Wm, cube_scale, balance, glass,
                        eglass, word_glasses, glasses_ab, JUG, CT, SC, NT)
from defs._yb38 import teen, domino
from defs._yb52 import lab_glass
import defs._k_picfix as _pf

W4 = ["empty", "nearly empty", "nearly full", "full"]
FOUR = choices(W4)
DRAW = '<div class="drawbox"></div>'

WARM4 = [
    Wm(wq("Add.", domino(4, 1), "4 + 1 = {B}"), "5", "4 + 1 = ___", "Add within 5", "fluency"),
    Wm(wq("Count the cubes.", cube_scale("pear", 4, s=70, lab=False, cube=24, W_=260), "{B} cubes"), "4", "The pear is ___ cubes.",
       "Compare mass", "last week"),
    Wm(wq("Write the number.", teen(18, cell=30, gap=20), "{B}"), "18", "10 and 8 make ___", "Teen numbers", "last month"),
    Wm(wq("Circle the heavier one.", balance("bucket", "spoon", "left", s=70, W=300)) + choices(["bucket", "spoon"]), "bucket",
       "Which is heavier: the bucket or the spoon?", "Heavier and lighter", "last term"),
]

L = dict(
    id="K_Full_and_empty", warm_h=30, check_h=48,
    tools=["jug", "cube", "counters"],
    grade="Kindergarten",
    title="Full and empty",
    ican="I can say which container holds more. I can say if it is full, nearly full, nearly empty or empty.",
    ccss="K.MD.A.1",
    wrm="WRM Year 1 · Spring Block 5 · Step 4",
    prereq=[
        dict(q=wq("Circle the biggest container.", glasses_ab([0, 0, 0], ["cup", "glass", "bucket"], s=0.8, gap=30)) + choices(["A", "B", "C"]), a="C",
             slide="Which container is the biggest?"),
        dict(q=wq("Circle the full glass.", glasses_ab([1, 0], s=0.8, gap=40)) + choices(["A", "B"]), a="A", slide="Which glass is full?"),
        dict(q=wq("Circle the empty glass.", glasses_ab([1, 0], s=0.8, gap=40)) + choices(["A", "B"]), a="B", slide="Which glass is empty?"),
    ],
    intro=dict(
        vocab=[("capacity", "the most it can hold"), ("full", "water to the top"), ("empty", "nothing inside")],
        svg=word_glasses([0, 0.15, 0.85, 1], W4, s=1.0, gap=20, fs=24),
        rule="Capacity is the most it can hold. Volume is the water inside now: empty, nearly empty, nearly full, full.",
        stem="The glass is ___. The ___ has a greater capacity.",
    ),
    ido=[
        dict(prompt="Which can hold more? Circle.", svg=_pf.nc(_pf.beside(lab_glass(0, "A", "bath", 1.4, 30), lab_glass(0, "B", "bottle", 0.62, 30), gap=80)), work=choices(["A", "B"]), a="A (the bath)",
             notes="The bath can hold much more water: it has a greater capacity."),
        dict(prompt="Circle the word.", svg=glass(1, "glass", 1.4), work=choices(["empty", "full"]), a="full",
             notes="The water goes right to the top: full."),
        dict(prompt="Circle the words.", svg=glass(0.82, "glass", 1.4), work=choices(["nearly empty", "nearly full"]), a="nearly full",
             notes="Close to the top, but not to the top: nearly full."),
    ],
    wedo=[
        dict(prompt="Which can hold more? Circle.", svg=glasses_ab([0, 0], ["cup", "jug"], s=1.1), work=choices(["A", "B"]), a="B (the pitcher)"),
        dict(prompt="Circle the words.", svg=glass(0.15, "glass", 1.4), work=FOUR, a="nearly empty"),
        dict(prompt="Faisal says: “They look different. They cannot both be nearly full.” Circle True or False.",
             svg=glasses_ab([0.85, 0.85], ["glass", "tall"], s=1.0), work=TF, a="False. Both are close to the top: both are nearly full."),
        dict(prompt="Draw the water. Make the glass nearly full.", svg=eglass("glass", 1.4), a="water close to the top, not to the top"),
    ],
    youdo=[
        dict(stars=1, prompt="Which can hold more? Circle.", svg=glasses_ab([0, 0], ["bucket", "spoon"], s=1.0), work=choices(["A", "B"]), a="A (the bucket)"),
        dict(stars=1, prompt="Circle the word.", svg=glass(0, "glass", 1.4), work=choices(["empty", "full"]), a="empty"),
        dict(stars=1, prompt="Circle the word.", svg=glass(1, "tall", 1.0), work=FOUR, a="full"),
        dict(stars=2, prompt="Circle the words.", svg=glass(0.85, "jug", 1.2), work=FOUR, a="nearly full"),
        dict(stars=2, prompt="Circle the glass that is nearly empty.", svg=glasses_ab([0.85, 0.12, 1]), work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Lulwa says: “The pitcher is bigger, so it has more water.” Circle True or False.",
             svg=glasses_ab([0, 0.6], ["jug", "glass"], s=1.0), work=TF, a="False. The pitcher is empty. The glass has more water."),
        dict(stars=3, prompt="Draw the water. Make the glass nearly empty.", svg=eglass("glass", 1.4), a="a little water at the bottom"),
        dict(stars=3, prompt="Circle all the full glasses.", svg=glasses_ab([1, 0.5, 1, 0], s=0.95, gap=34), work=choices(["A", "B", "C", "D"]), a="A and C"),
    ],
    exit=[
        dict(wide=True, prompt="Which can hold the most water? Circle.", svg=glasses_ab([0, 0], ["cup", "bucket"], s=1.0), work=choices(["A", "B"]),
             a="B (the bucket)"),
        dict(wide=True, prompt="Circle the glass that is nearly full.", svg=glasses_ab([1.04, 0.8, 0.15]), work=choices(["A", "B", "C"]), a="B"),   # A full to the brim (picture fixes, 4 Dec)
    ],
)
L["student_intro"] = "In this lesson we will find which container holds more. We will say full, nearly full, nearly empty or empty."
finish_warm(L, WARM4, "Give cubes for boxes 1, 2 and 3; act out box 4 with a real bucket and spoon.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 4 · Full and empty"
L["guide_url"] = "https://drive.google.com/file/d/1JLel7T-L8I3Y2FDL3hyRfnGagAFhqMij/view"
L["guide"] = guide(
    one="Capacity is how much a container can hold and volume is how much is inside now; we describe volume as “empty, nearly empty, nearly full, full”.",
    dnm="look at the water level, not the shape of the container. Full means right to the top. A big empty pitcher has less water than a small glass with some water.",
    model="Clear glasses and a pitcher of water: pour and watch the level rise; line up an empty, nearly empty, nearly full and full glass.",
    avoid="Numbers, mL and L, measuring pitchers.",
    strands=["add within 5 (fluency)", "compare mass (last week)", "teen numbers (last month)", "heavier and lighter (last term)"],
    checks=["Which container is the biggest?", "Show a full glass.", "Show an empty glass."],
    gate="if full and empty are not secure, run the instructional assistant pre-teach: pour water; the child shows a full glass, then an empty glass, and says “The glass is full because ...”.",
    vocab=[("capacity", "the most it can hold"), ("full", "water to the top"), ("empty", "nothing inside")],
    words=["“Which container can hold more? That one has the greater capacity.”", "“Capacity is the most it can hold. Volume is what is inside now.”",
           "“Is it empty, nearly empty, nearly full or full?”", "“Is it right to the top?”"],
    routine="See it, touch the level, say the word, write or circle it.",
    route=["Compare 2 containers: which can hold more? (capacity)", "Fill one: the water inside is the volume.", "Describe empty and full.",
           "Then nearly empty and nearly full.", "Lulwa: look, size and shape do not decide."],
    ido_watch=["<b>Says full for nearly full:</b> “Is it right to the top? No, so it is nearly full.”",
               "<b>Picks the taller container for capacity:</b> “Pour one into the other to check.”"],
    talk="Partner A points to the water level. Partner B says the word: empty, nearly empty, nearly full or full. Swap.",
    wedo_watch=["<b>Thinks different glasses cannot both be nearly full:</b> “Check each level: is it close to the top?”",
                "<b>Draws water to the very top for nearly full:</b> “Leave a little gap at the top.”"],
    stuck="Forced choice first: “Empty or full?” Then add the nearly words.",
    indep="Check every student's first ★ problem within 2 minutes. A pitcher, water and 4 clear glasses at the front. Read each word aloud.",
    skip="Protect: which holds more and empty or full. Leave Lulwa and the drawing until the 4 words are secure.",
    exits=["B: compares capacity (the bucket is bigger).", "B: tells nearly full from full and nearly empty."],
    show="Pour water to a middle level. “Nearly empty or nearly full? How do you know?” Check they look at the level.",
    stems="“The glass is empty / nearly empty / nearly full / full.” “The ___ has a greater capacity.” “There is more inside, so the volume is greater.”",
    support="A pitcher of water, clear glasses and cups, a bucket, a spoon, word cards: empty, nearly empty, nearly full, full.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, full, empty.",
                      point="Capacity is the most a container can hold. Volume is the water inside now, so the same glass can be empty or full.",
                      ell="Pour water while saying the word: “empty”, “nearly empty”, “nearly full”, “full”. Students hold up the matching word card.",
                      student="“The glass is full. The water is at the top.” Rehearse: choral, partner, on your own.",
                      tier2="Teach empty and full first; add nearly only when they are secure. Students pour water into a clear cup.",
                      watch="Students who mix up capacity and volume. Response: “Top of the glass is capacity. The water is volume.”")

attach(L, {
    "prereq": [
        N("In this problem we find the biggest container.", "The bucket is the biggest container.", ["Look at all 3.", "Circle C."],
          "Frame: “The bucket is the biggest.”", "Show a real cup, glass and bucket.", "Circling the glass (tall). Response: “Which is biggest?”", tools=[JUG(0, 0, 0)]),
        N("In this problem we find the full glass.", "Full means water to the top.", ["Look at the water.", "Which is at the top?", "Circle A."],
          "Frame: “Glass A is full.”", "Fill a real glass.", "Circling B. Response: “Where is the water?”", tools=[JUG(1, 0)]),
        N("In this problem we find the empty glass.", "Empty means nothing inside.", ["Look inside.", "Circle B."], "Frame: “Glass B is empty.”",
          "Empty a real glass.", "Circling A. Response: “Is there water inside?”", tools=[JUG(1, 0)],
          stuck="Gate: if full and empty are not secure, run the instructional assistant pre-teach."),
    ],
    "ido": [
        N("In this problem we compare the bath and the bottle.", "The bath can hold much more water: it has a greater capacity.",
          ["Look at the bath and the bottle.", "Which can hold more?", "Circle A."], "Frame: “The bath has a greater capacity.”",
          "Show a real bottle; talk about a bath at home.", "Circling the bottle. Response: “Which holds more water?”",
          say="“Which can hold more? That one has the greater capacity.”", tools=[JUG(0, 0)]),
        N("In this problem the water is at the top.", "Water right to the top is full.", ["Find the water level.", "Is it at the top? Yes.", "Circle full."],
          "Frame: “The glass is full.”", "Pour water to the top of a clear glass.", "Circling empty. Response: “Is there water inside?”", tools=[JUG(1)]),
        N("In this problem the water is close to the top.", "Close to the top but not at the top is nearly full.", ["Find the level.", "At the top? No.", "Close? Yes.", "Circle nearly full."],
          "Frame: “The glass is nearly full.”", "Pour almost to the top.", "Circling full. Response: “Is it right to the top?”", tools=[JUG(0.85)]),
    ],
    "wedo": [
        N("In this problem we compare a cup and a pitcher.", "The pitcher can hold more: greater capacity.", ["Look at both.", "Circle B."], "Partner says the frame.",
          "Pour a full cup into the pitcher: it does not fill it.", "Circling the cup. Response: “Pour to check.”", tools=[JUG(0, 0)]),
        N("In this problem the water is low.", "A little water at the bottom is nearly empty.", ["Find the level.", "Empty? No.", "A little? Yes.", "Circle nearly empty."],
          "Frame: “The glass is nearly empty.”", "Forced choice: “Empty or nearly empty?”", "Circling empty. Response: “Is there any water?”", tools=[JUG(0.15)]),
        N("In this problem Faisal thinks different glasses cannot both be nearly full.", "Both levels are close to the top, so both are nearly full.",
          ["Check glass A.", "Check glass B.", "Both nearly full.", "Circle False."], "Frame: “False. They are both nearly full.”",
          "Two different real glasses.", "Circling True. Response: “Check each level.”", tools=[JUG(0.85, 0.85)]),
        N("In this problem we draw nearly full.", "Nearly full: draw the water close to the top, leave a small gap.", ["Find the top.", "Go down a little.", "Draw a line.", "Color under it."],
          "Frame: “My glass is nearly full.”", "Look at a real nearly full glass.", "Drawing to the top. Response: “Leave a small gap.”", tools=[JUG(0.85)]),
    ],
    "youdo": [
        N("In this problem we compare a bucket and a spoon.", "The bucket holds more.", ["Look at both.", "Circle A."], "Frame: “The bucket has a greater capacity.”",
          "Real bucket and spoon.", "Circling B. Response: “Which holds more water?”", tell="“Which can hold more?”", tools=[JUG(0, 0)]),
        N("In this problem the glass has no water.", "Nothing inside is empty.", ["Look inside.", "Circle empty."], "Frame: “The glass is empty.”",
          "Real empty glass.", "Circling full. Response: “Is there water?”", tell="“Look at the water.”", tools=[JUG(0)]),
        N("In this problem the water is at the top.", "Right to the top is full.", ["Find the level.", "Circle full."], "Frame: “The glass is full.”",
          "Point to the top.", "Circling nearly full. Response: “Is it right to the top?”", tell="“Full is right to the top.”", tools=[JUG(1)]),
        N("In this problem the pitcher has water near the top.", "Close to the top is nearly full.", ["Find the level.", "Circle nearly full."], "Frame: “The pitcher is nearly full.”",
          "Word cards.", "Circling full. Response: “Is it right to the top?”", tell="“Check the top.”", tools=[JUG(0.85)]),
        N("In this problem we find nearly empty.", "B has a little water at the bottom.", ["Look at A, B, C.", "Which has a little?", "Circle B."],
          "Frame: “Glass B is nearly empty.”", "Point to each level.", "Circling A. Response: “A little water: nearly empty.”", tell="“Look for a little water.”",
          tools=[JUG(0.85, 0.12, 1)]),
        N("In this problem Lulwa thinks the bigger pitcher has more water.", "The pitcher is empty; the glass has water: the glass has more.",
          ["Look inside the pitcher: empty.", "Look inside the glass: water.", "Circle False."], "Frame: “False. The glass has more water.”",
          "A big empty pitcher and a small glass with water.", "Circling True. Response: “Look inside, not at the size.”",
          tell="“Bigger does not mean more water.”", tools=[JUG(0, 0.6)]),
        N("In this problem we draw nearly empty.", "Nearly empty: a little water at the bottom.", ["Find the bottom.", "Draw a low line.", "Color under it."],
          "Frame: “My glass is nearly empty.”", "Look at a real nearly empty glass.", "Drawing no water. Response: “Nearly empty has a little.”",
          tell="“Draw a little water.”", reveals="Shows the volume word in a picture. Skip if overloaded.", tools=[JUG(0.15)]),
        N("In this problem we find all the full glasses.", "A and C are right to the top: 2 answers.", ["Check each glass.", "Circle A.", "Circle C."],
          "Frame: “A and C are full.”", "Point to each top.", "Circling only A. Response: “Check every glass.”",
          tell="“Circle ALL the full glasses.”", reveals="Finds every full glass. Skip if overloaded.", tools=[JUG(1, 0.5, 1)]),
    ],
    "exit": [
        N("In this problem we compare a cup and a bucket.", "The bucket holds the most.", ["Circle B."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling A. Note it.", reveals="Compares capacity.", tools=[JUG(0, 0)]),
        N("In this problem we find nearly full.", "Close to the top, not to the top: B.", ["Look at each glass.", "Find water close to the top.", "Circle B."],
          "Read the words aloud.", "Read aloud.", "Circling A (full). Note it.", reveals="Tells nearly full from full.", tools=[JUG(1, 0.85, 0.15)]),
    ],
})
finish(L)

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd


def _cap(big_, small, lab):
    """Support: which container can hold more (capacity)."""
    return dict(concrete=[f"Show a real {small} and a real {big_} (or pictures of them).", f"Fill the {small} with water or rice. Pour it into the {big_}.",
                          f"The {big_} is not full yet: it can hold more."],
                visual=[f"Draw the {small} inside the {big_}.", f"The {small} fits inside many times: the {big_} holds more ({lab})."],
                say=f"“The {big_} can hold more. It has a greater capacity.”", tools=[JUG(0, 0)])


def _lvl(level, word):
    pos = {"empty": "No water at all.", "nearly empty": "A little water at the bottom.", "nearly full": "Water close to the top, with a small gap.",
           "full": "Water right to the top."}[word]
    return dict(concrete=["Use a clear cup and a pitcher of water.", f"Pour to make it {word}: {pos.lower()}", "Point to the top of the cup, then the water."],
                visual=["Draw a line at the top of the glass.", f"Look at the water. {pos}"],
                say=f"“{pos} The glass is {word}.”", tools=[JUG(level)])


_SUP = {
    "prereq": [dict(concrete=["Put a real cup, glass and bucket in a row.", "Stand the cup next to the bucket.", "The bucket is the biggest."],
                    visual=["Draw a box around each container.", "The biggest box is the bucket: C."], say="“The bucket is the biggest container.”", tools=[JUG(0, 0, 0)]),
               dict(concrete=["Fill one clear cup to the top. Leave one with no water.", "Point to the cup with water to the top."], visual=["Color the water.", "A is colored to the top: full."],
                    say="“Water right to the top: full.”", tools=[JUG(1, 0)]),
               dict(concrete=["Fill one cup. Leave one with no water.", "Point to the cup with nothing inside."], visual=["Color the water.", "B has no color: empty."],
                    say="“Nothing inside: empty.”", tools=[JUG(1, 0)])],
    "ido": [_cap("bath", "bottle", "A"), _lvl(1, "full"), _lvl(0.82, "nearly full")],
    "wedo": [_cap("jug", "cup", "B"), _lvl(0.15, "nearly empty"),
             dict(concrete=["Fill a short glass and a tall glass, each almost to the top.", "Look at each glass on its own: a small gap at the top."],
                  visual=["Draw a line at the top of each glass.", "Each water stops just under its line."], say="“Both are close to their own top. Both are nearly full.”",
                  tools=[JUG(0.85, 0.85)]),
             dict(concrete=["Pour water almost to the top of a clear cup.", "Stop with a small gap."], visual=["Draw a line just under the top.", "Color the water up to that line."],
                  say="“Nearly full: close to the top, not to the top.”", tools=[JUG(0.85)])],
    "youdo": [_cap("bucket", "spoon", "A"), _lvl(0, "empty"), _lvl(1, "full"), _lvl(0.85, "nearly full"),
              dict(concrete=["Fill 3 cups: nearly full, nearly empty, full.", "Find the one with a little water at the bottom: B."], visual=["Color the water in each glass.", "B has only a little color."],
                   say="“A little water at the bottom: nearly empty.”", tools=[JUG(0.85, 0.12, 1)]),
              dict(concrete=["Show a big empty pitcher and a glass with water.", "Pour the glass into a cup: there is water.", "Pour the pitcher: nothing comes out."],
                   visual=["Color the water in each.", "The pitcher has no color."], say="“Bigger is not more water. The pitcher is empty. The glass has more water.”", tools=[JUG(0, 0.6)]),
              dict(concrete=["Pour a little water into a clear cup.", "Stop when it just covers the bottom."], visual=["Draw a line near the bottom.", "Color the water up to that line."],
                   say="“Nearly empty: a little water at the bottom.”", tools=[JUG(0.15)]),
              dict(concrete=["Fill 4 cups: full, half, full, empty.", "Find every cup with water right to the top: A and C."], visual=["Put a tick mark on each glass colored to the top.", "Circle A and C."],
                   say="“Full is right to the top. A and C are full.”", tools=[JUG(1, 0.5, 1)])],
    "exit": [_cap("bucket", "cup", "B"),
             dict(concrete=["Fill 3 clear cups: full, nearly full, nearly empty.", "Find the one with a small gap at the top: B."], visual=["Draw a line at the top of each glass.", "Ring the water that stops just under its line."],
                  say="“Nearly full: close to the top, not to the top.”", tools=[JUG(1, 0.85, 0.15)])],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 4 and 1.", steps=["Count the dots: 4.", "1 more: 5.", "Write 5."],
        point="4 and 1 more make 5: the next number.", ell="Frame: “4 and 1 make 5.”", tier2="Use 4 counters and 1 more.",
        watch="Writing 4. Say: “Count both sides.”", tools=[{"k": "dotcards", "n": 5, "layout": "domino", "parts": [4, 1]}],
        support=dict(concrete=["Hold up 4 fingers.", "Put up 1 more.", "Count: 5."], visual=["Draw 4 dots and 1 dot.", "Count all: 5."],
                     say="“4 and 1 more is 5.”", tools=[{"k": "fingers", "n": 5}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}])),
    _gd(intro="In this box we count the cubes that balance the pear.", steps=["Touch each cube once.", "Count: 1 to 4.", "Write 4."],
        point="The scale is level, so the pear has the mass of 4 cubes.", ell="Frame: “The pear is 4 cubes.”", tier2="Use a real balance and cubes.",
        watch="Counting a cube twice. Say: “Touch each one once.”", tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"] * 4}],
        support=dict(concrete=["Put a fruit on a balance.", "Add cubes until it is level.", "Count the cubes."], visual=["Cross out each cube as you count.", "Write 4."],
                     say="“Level means the same mass: 4 cubes.”", tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube"] * 4}])),
    _gd(intro="In this box we write 10 and 8.", steps=["The full frame is 10.", "Count on 8: 11 to 18.", "Write 18."],
        point="10 and 8 make 18: 1 ten and 8 ones.", ell="Frame: “10 and 8 make 18.”", tier2="Fill a ten frame and put 8 more counters on a second frame.",
        watch="Writing 81. Say: “The ten comes first: 1, then 8.”", tools=[{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}],
        support=dict(concrete=["Fill a ten frame: 10.", "Put 8 counters on a second frame.", "Count on: 11 to 18."], visual=["Draw 1 stick and 8 dots.", "Write 18."],
                     say="“1 ten and 8 ones is 18.”", tools=[{"k": "bundles", "tens": 1, "ones": 8}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The low side is heavier.", "Circle bucket."],
        point="The heavier thing pulls its side down.", ell="Frame: “The bucket is heavier.”", tier2="Hold a bucket and a spoon, one in each hand.",
        watch="Circling the spoon (the side that is up). Say: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"]}],
        support=dict(concrete=["Hold a bucket in one hand and a spoon in the other.", "Which hand goes down? The bucket."], visual=["Draw an arrow down on the low side.", "The low side is heavier."],
                     say="“Heavier goes down. The bucket is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 5, "layout": "domino", "parts": [4, 1]}, {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2, "parts": [4, 1]}, {"k": "tenframe", "count": 5}],
        [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 4}, {"k": "sorter", "items": ["apple", "cube"], "groups": ["heavier", "lighter"]}],
        [{"k": "tenframe", "count": 10, "count2": 8, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 18}, {"k": "cube", "towers": [10, 8]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"]}, {"k": "sorter", "items": ["cup", "leaf"], "groups": ["heavier", "lighter"]}],
    ],
    "prereq": [
        [{"k": "pour", "containers": ["cup", "bottle", "bucket"], "levels": [0, 0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 5, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0, 0]}, {"k": "cube", "towers": [3, 5, 8]}],
        [{"k": "jug", "scale": False, "jugs": [1, 0]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [1, 0], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 10, "color": "blue"}, {"name": "B", "len": 0, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [1, 0]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [1, 0], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 10, "color": "blue"}, {"name": "B", "len": 0, "color": "blue"}]}],
    ],
    "ido": [
        [{"k": "pour", "containers": ["bucket", "bottle"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [8, 5]}, {"k": "jug", "scale": False, "jugs": [0, 0]}, {"k": "cube", "towers": [8, 5]}],
        [{"k": "jug", "scale": False, "jugs": [1]}, {"k": "jug", "value": 10, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [0.85]}, {"k": "jug", "value": 8, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}],
    ],
    "wedo": [
        [{"k": "pour", "containers": ["cup", "bucket"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0]}, {"k": "cube", "towers": [3, 8]}],
        [{"k": "jug", "scale": False, "jugs": [0.15]}, {"k": "jug", "value": 2, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [0.85, 0.85]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.85, 0.85], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 8, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.85]}, {"k": "jug", "value": 8, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}],
    ],
    "youdo": [
        [{"k": "pour", "containers": ["bucket", "bottle"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [8, 5]}, {"k": "jug", "scale": False, "jugs": [0, 0]}, {"k": "cube", "towers": [8, 5]}],
        [{"k": "jug", "scale": False, "jugs": [0]}, {"k": "jug", "value": 0, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0], "mode": "scoops", "holds": [1], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [1]}, {"k": "jug", "value": 10, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [0.85]}, {"k": "jug", "value": 8, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [0.85, 0.12, 1]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.85, 0.12, 1], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 8, "color": "blue"}, {"name": "B", "len": 1, "color": "blue"}, {"name": "C", "len": 10, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0, 0.6]}, {"k": "pour", "containers": ["pitcher", "cup"], "levels": [0, 0.6], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 0, "color": "blue"}, {"name": "B", "len": 6, "color": "blue"}]}],
        [{"k": "jug", "scale": False, "jugs": [0.15]}, {"k": "jug", "value": 2, "max": 10, "step": 1, "unit": "cups"}, {"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}],
        [{"k": "jug", "scale": False, "jugs": [1, 0.5, 1]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.5, 1], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 10, "color": "blue"}, {"name": "B", "len": 5, "color": "blue"}, {"name": "C", "len": 10, "color": "blue"}]}],
    ],
    "exit": [
        [{"k": "pour", "containers": ["cup", "bucket"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0]}, {"k": "cube", "towers": [3, 8]}],
        [{"k": "jug", "scale": False, "jugs": [1, 0.85, 0.15]}, {"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.85, 0.15], "mode": "pour"}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 10, "color": "blue"}, {"name": "B", "len": 8, "color": "blue"}, {"name": "C", "len": 2, "color": "blue"}]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 4}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "scale", "mode": "balance", "left": ["cup"], "right": ["leaf"]}),
    ],
    "prereq": [
        ({"k": "pour", "containers": ["cup", "bottle", "bucket"], "levels": [0, 0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 5, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0, 0]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [1, 0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [1, 0], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0]}),
    ],
    "ido": [
        ({"k": "pour", "containers": ["bucket", "bottle"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [8, 5]}, {"k": "jug", "scale": False, "jugs": [0, 0]}),
        ({"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [1]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.85]}),
    ],
    "wedo": [
        ({"k": "pour", "containers": ["cup", "bucket"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.15]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0.85, 0.85], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.85, 0.85]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.85]}),
    ],
    "youdo": [
        ({"k": "pour", "containers": ["bucket", "bottle"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [8, 5]}, {"k": "jug", "scale": False, "jugs": [0, 0]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0], "mode": "scoops", "holds": [1], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0]}),
        ({"k": "pour", "containers": ["cup"], "levels": [1], "mode": "scoops", "holds": [10], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [1]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.85], "mode": "scoops", "holds": [8], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.85]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [0.85, 0.12, 1], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0.85, 0.12, 1]}),
        ({"k": "pour", "containers": ["pitcher", "cup"], "levels": [0, 0.6], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [0, 0.6]}),
        ({"k": "pour", "containers": ["cup"], "levels": [0.15], "mode": "scoops", "holds": [2], "scoop": "cup"}, {"k": "jug", "scale": False, "jugs": [0.15]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.5, 1], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0.5, 1]}),
    ],
    "exit": [
        ({"k": "pour", "containers": ["cup", "bucket"], "levels": [0, 0], "mode": "scoops", "scoop": "cup", "holds": [3, 8]}, {"k": "jug", "scale": False, "jugs": [0, 0]}),
        ({"k": "pour", "containers": ["cup", "pitcher", "bucket"], "levels": [1, 0.85, 0.15], "mode": "pour"}, {"k": "jug", "scale": False, "jugs": [1, 0.85, 0.15]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'domino', 'parts': [4, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'tenframe', 'count': 10, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show the bucket card or the spoon card.', choices=['bucket', 'spoon'], answer='bucket', correct_when='Shows bucket: bucket', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['leaf']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the biggest container.', at=3, correct_when='Points to C', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0, 0]}),
        dict(mode='point', prompt='Point to the full glass.', at=1, correct_when='Points to A', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the empty glass.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the one that can hold more.', at=1, correct_when='Points to A (the bath)', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='full', correct_when='Shows full: full', tool={'k': 'jug', 'scale': False, 'jugs': [1]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='full', correct_when='Shows full: nearly full', tool={'k': 'jug', 'scale': False, 'jugs': [0.85]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the one that can hold more.', at=2, correct_when='Points to B (the pitcher)', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='empty', correct_when='Shows empty: nearly empty', tool={'k': 'jug', 'scale': False, 'jugs': [0.15]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Both are close to the top: both are nearly full.', tool={'k': 'jug', 'scale': False, 'jugs': [0.85, 0.85]}),
        dict(mode='build', prompt='Use water in the pitcher to make the glass nearly full.', correct_when='Builds it: water close to the top, not to the top', tool={'k': 'jug', 'scale': False, 'jugs': [0.85]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the one that can hold more.', at=1, correct_when='Points to A (the bucket)', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='empty', correct_when='Shows empty: empty', tool={'k': 'jug', 'scale': False, 'jugs': [0]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='full', correct_when='Shows full: full', tool={'k': 'jug', 'scale': False, 'jugs': [1]}),
        dict(mode='hold_up', card='word', prompt='Show the full card or the empty card.', choices=['full', 'empty'], answer='full', correct_when='Shows full: nearly full', tool={'k': 'jug', 'scale': False, 'jugs': [0.85]}),
        dict(mode='point', prompt='Point to the glass that is nearly empty.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.85, 0.12, 1]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Lulwa right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The pitcher is empty. The glass has more water.', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0.6]}),
        dict(mode='build', prompt='Use water in the pitcher to make the glass nearly empty.', correct_when='Builds it: a little water at the bottom', tool={'k': 'jug', 'scale': False, 'jugs': [0.15]}),
        dict(mode='point', prompt='Point to all the full glasses.', correct_when='Points to A and C', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.5, 1]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the one that can hold the most water.', at=2, correct_when='Points to B (the bucket)', tool={'k': 'jug', 'scale': False, 'jugs': [0, 0]}),
        dict(mode='point', prompt='Point to the glass that is nearly full.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0.85, 0.15]}),
    ],
})
