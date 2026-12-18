"""Grade 3 · Find missing lengths in rectilinear shapes.
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 6 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). In a rectilinear shape the 2 horizontal parts make the whole width and the 2
vertical parts make the whole height (whole = part + part, a bar model): a missing whole side is found by adding the
parts, a missing part by subtracting the known part from the whole; opposite sides of a rectangle are equal; some shapes
need both. No perimeter yet (next step). Simplified for Grade 3 (SPED / ELL). CCSS 3.MD.D.8 as listed on the site.
Test formats practised: 3-option multiple choice (choose the number sentence), "Explain why", 2 missing sides with grid
paper. Pictures are our own labeled shapes (not to scale in the CCSS sense: lengths are labeled). Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        lsh, rect, bar1000, clock)
import svg

PW = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "cm"}
GR = {"k": "grid", "cols": 10, "rows": 8}
RU = {"k": "ruler", "unit": "cm", "length": 15}
WORK = dict(multistep=True)
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)

WARM4 = [
    calc("6 × 4 =", "24", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(3, 47, r=96), "{B}"), "3:47", "What time does the clock show?", "Time to the minute", "last week"),
    calc("532 − 127 =", "405", "Subtract 3-digit numbers", "last term"),
    Wm(wq("Find half.", None, "Half of 20 = {B}"), "10", "Half of 20 = ___", "Fractions", "last month"),
]

L = dict(
    id="G3_Find_missing_lengths_in_rectilinear_shapes", warm_h=30, check_h=46,
    tools=["barmodel", "partwhole", "ruler", "grid"],
    grade="Grade 3",
    title="Find missing lengths in rectilinear shapes",
    ican="I can find a missing side length in a rectilinear shape.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 6",
    prereq=[
        calc("11 − 6 =", "5", "Subtract", "check"),
        dict(q=wq("Write the missing part.", nc(svg.part_whole(9, [3, None], r=44, gap=40)), "{B}"), a="6", slide="Whole 9, part 3, other part ___"),
        dict(q=wq("Write the missing side.", rect(8, 3, show=(0, 1), hide=(2,), size=260), "{B} cm"), a="8", slide="A rectangle: top 8 cm. Bottom ___"),
    ],
    intro=dict(
        vocab=[("rectilinear shape", "a shape with straight sides and right angles"), ("horizontal", "going across, like the floor"),
               ("vertical", "going up and down, like a wall")],
        svg=lsh(12, 8, 7, 4, show=(0, 2, 4)),
        rule="2 horizontal parts make the whole width. 2 vertical parts make the whole height. Whole: add. Part: subtract.",
        stem="___ + ___ = ___. The missing side is ___ cm because ___.",
    ),
    ido=[
        dict(prompt="Find the missing side.", svg=lsh(8, 7, 5, 4, hide=(5,)), work=big("4 + 3 = {B} cm"), a="7 cm",
             notes="The left side is the whole height. The 2 vertical parts on the right are 4 cm and 3 cm: 4 + 3 = 7 cm."),
        dict(prompt="Find the missing side.", svg=lsh(8, 6, 4, 3, show=(0, 1, 3, 4, 5), hide=(2,)), work=big("8 − 4 = {B} cm"), a="4 cm",
             notes="The bottom (8 cm) is the whole width. The top (4 cm) is 1 part, so the other part is 8 − 4 = 4 cm."),
        dict(prompt="Part or whole? Find the missing part.", svg=bar1000([7, None], whole="12 cm", full=12), work=big("12 − 7 = {B} cm"), a="5 cm",
             notes="The bar shows the whole (12 cm) and 1 part (7 cm). A missing part: subtract. 12 − 7 = 5 cm."),
    ],
    wedo=[
        dict(prompt="Find the missing side.", svg=lsh(10, 7, 4, 3, show=(1, 2, 3, 4, 5), hide=(0,)), work=big("10 − 6 = {B} cm"), a="4 cm"),
        dict(prompt="Find the missing side.", svg=lsh(9, 9, 4, 5, hide=(5,)), work=big("5 + 4 = {B} cm"), a="9 cm"),
        dict(prompt="Find side a and side b.", svg=lsh(12, 8, 5, 3, show=(0, 1, 3, 4), letters={2: "a", 5: "b"}),
             work=fr("a = {B} cm") + fr("b = {B} cm"), a="a = 7 cm (12 − 5); b = 8 cm (3 + 5)", **WORK),
        dict(prompt="Circle the number sentence for the missing side.", svg=lsh(10, 6, 8, 2, show=(1, 2, 3, 4, 5), hide=(0,)),
             work=mc(["10 + 2 = 12", "10 − 2 = 8", "8 + 2 = 10"]), a="b) 10 − 2 = 8"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the missing side.", svg=lsh(7, 8, 3, 3, hide=(5,)), work=big("3 + 5 = {B} cm"), a="8 cm"),
        dict(stars=1, prompt="Find the missing side.", svg=lsh(9, 6, 5, 2, show=(0, 1, 3, 4, 5), hide=(2,)), work=fr("{B} cm"), a="4 cm"),
        dict(stars=1, prompt="Find the missing side.", svg=rect(15, 6, show=(0, 1), hide=(2,), unit="m"), work=fr("{B} m"), a="15 m"),
        dict(stars=2, prompt="Find the missing side.", svg=lsh(13, 7, 6, 3, show=(0, 1, 2, 3, 5), hide=(4,)), work=fr("{B} cm"), a="13 cm"),
        dict(stars=2, prompt="Find the missing side.", svg=lsh(8, 11, 4, 4, show=(0, 1, 2, 4, 5), hide=(3,)), work=fr("{B} cm"), a="7 cm"),
        dict(stars=2, prompt="Circle the number sentence for the missing side.", svg=lsh(14, 6, 6, 2, show=(0, 1, 3, 4, 5), hide=(2,)),
             work=mc(["14 + 6 = 20", "14 − 6 = 8", "8 − 6 = 2"]), a="b) 14 − 6 = 8"),
        dict(stars=3, prompt="Find side a and side b.", svg=lsh(15, 11, 9, 4, show=(0, 1, 4, 5), letters={2: "a", 3: "b"}),
             work=fr("a = {B} cm") + fr("b = {B} cm"), a="a = 6 cm (15 − 9); b = 7 cm (11 − 4)", **WORK),
        dict(stars=3, prompt="Tiny says: “The missing side is 13 + 9 = 22 cm.” Explain why Tiny is wrong.",
             svg=lsh(13, 7, 9, 3, show=(0, 1, 3, 4, 5), hide=(2,)), work=fr("It is a {B}, so I subtract.") + big("13 − 9 = {B} cm"),
             a="part; 4 cm"),
    ],
    exit=[
        dict(prompt="Find the missing side.", svg=lsh(6, 5, 4, 2, show=(0, 1, 3, 4, 5), hide=(2,)), work=fr("{B} cm"), a="2 cm (6 − 4)"),
        dict(prompt="Find the missing side.", svg=lsh(7, 7, 3, 4, hide=(5,)), work=fr("{B} cm"), a="7 cm (4 + 3)"),
    ],
)
L["student_intro"] = "In this lesson we will find missing side lengths. The parts add up to the whole side."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, base 10 blocks for box 3 and 20 counters for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 6 · Find missing lengths in rectilinear shapes"
L["guide_url"] = "https://drive.google.com/file/d/1EKc69diu-R49Yo8DLkuFJoqzcMPaLQVU/view"
L["guide"] = guide(
    one="In a rectilinear shape the 2 horizontal parts add up to the whole width and the 2 vertical parts add up to the whole height, so a missing side is found by adding the parts or subtracting a part from the whole.",
    dnm="ask “part or whole?” every time: a whole side is the 2 parts added; a missing part is the whole minus the known part. Only use sides that line up (both horizontal or both vertical).",
    model="A bar model: the whole side is the whole bar, the 2 shorter sides are the parts. Keep the labeled shape beside it.",
    avoid="Turning it into a perimeter task (next step); pairing a horizontal side with a vertical side; measuring with a ruler (the shapes are labeled).",
    strands=["multiply (fluency)", "time to the minute (last week)", "subtract 3-digit numbers (last term)", "fractions (last month)"],
    checks=["11 − 6 = 5.", "Finds a missing part (whole 9, part 3).", "Opposite sides of a rectangle are equal."],
    gate="if “opposite sides are equal” and part-whole are not secure, color the matching sides of a rectangle and a bar model first.",
    vocab=[("rectilinear shape", "a shape with straight sides and right angles"), ("horizontal", "going across, like the floor"),
           ("vertical", "going up and down, like a wall")],
    words=["“What lengths do you know? What do you need to find?”", "“Which sides add together to make the same total?”",
           "“Are you finding a part or a whole? Do you add or subtract?”"],
    routine="Read it, mark the known and missing sides, part or whole, bar model, number sentence, say why.",
    route=["Ask: which lengths do I know? Which is missing?", "Find the sides that line up (across or up and down).", "Decide: part or whole?",
           "Whole: add the parts. Part: subtract from the whole.", "Write the number sentence and the unit.", "Check: does the side look right on the shape?"],
    ido_watch=["<b>Adds when it is a part:</b> “Is the missing side the whole or a part? A part: subtract.”",
               "<b>Uses a side that does not line up:</b> “Which sides go across? Use those.”"],
    talk="Partner A points to the 2 parts, partner B points to the whole. Together say “___ + ___ = ___”.",
    wedo_watch=["<b>Writes 12 for side a:</b> “a is a part of 12. 12 − 5 = ?”",
                "<b>Chooses 10 + 2 = 12:</b> “Is the top longer than the bottom? It is a part.”"],
    stuck="Forced choice: “add or subtract?”, then “part or whole?”. Use 2 paper strips laid on the whole side.",
    indep="Check every student's first ★ problem within 2 minutes. A bar model card on every desk. Read each question aloud.",
    skip="Protect: whole = part + part; add for a whole, subtract for a part. Leave the 2-missing-side shapes and the Explain item until single sides are secure.",
    exits=["2 cm: subtracts a part from the whole (6 − 4).", "7 cm: adds 2 parts to find the whole (4 + 3)."],
    show="Show a shape where Ahmed wrote 10 + 2 = 12 and Amir wrote 10 − 2 = 8. “Who is right? How do you know it is a part?”",
    stems="“___ + ___ = ___.” “The missing side is ___ cm because ___.” “The 2 parts make the whole length.”",
    support="Paper strips, a bar model card, colored pencils to match sides, base ten rods.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: rectilinear shape, horizontal, vertical.",
                      point="In a rectilinear shape every corner is a right angle, so the short horizontal sides line up with the long one: together they are the same length.",
                      ell="Gesture across: “horizontal”. Gesture up and down: “vertical”. Students copy the gesture and say the word.",
                      student="“The 2 parts make the whole length.” Rehearse: choral, partner, on your own.",
                      tier2="Students lay 2 paper strips (the parts) along the whole side and see they match.",
                      watch="Students who add every number on the shape. Response: “Which sides line up with the missing one?”")

_NOTES = {
    "prereq": [
        N("In this problem we subtract.", "11 − 6 = 5: count on from 6 to 11. Subtracting finds a missing part.", ["Count on from 6.", "7, 8, 9, 10, 11: 5.", "Write 5."],
          "Frame: “11 − 6 = 5.”", "Use a number line.", "Writing 17. Response: “Take away, or count on.”",
          tools=[{"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [6, 11], "jumps": [[6, 11, "+5"]]}]),
        N("In this problem we find a part.", "Whole 9, part 3: 9 − 3 = 6.", ["Find the whole: 9.", "Find the part: 3.", "9 − 3 = 6."],
          "Frame: “The whole is 9. The part is 3. The other part is 6.”", "Use 9 counters.", "Writing 12. Response: “Is 12 bigger than the whole?”", tools=[{"k": "partwhole", "whole": 9, "parts": [3, 6]}]),
        N("In this problem we use opposite sides.", "Opposite sides of a rectangle are equal: the bottom is 8 cm.", ["Find the side opposite.", "It is the same length.", "Write 8."],
          "Frame: “Opposite sides are equal, so it is 8 cm.”", "Color the top and bottom the same color.", "Writing 3. Response: “Which side is opposite?”", tools=[RU]),
    ],
    "ido": [
        N("In this problem we find a whole side.", "The left side is the whole height; the 2 vertical parts on the right add to it: 4 + 3 = 7 cm.", ["Find the 2 vertical parts.", "The missing side is the whole.", "Add: 4 + 3 = 7."],
          "Frame: “4 + 3 = 7. The missing side is 7 cm because the 2 parts make the whole.”", "Lay 2 strips (4 and 3) along the left side.", "Adding 5 + 4 (across sides). Response: “Use the sides that go up and down.”",
          say="“Which sides add together to make the same total?”", tools=[PW(7, [4, 3])]),
        N("In this problem we find a part.", "The bottom is the whole width (8 cm); the top is a part (4 cm), so the other part is 8 − 4 = 4 cm.", ["Find the whole: 8.", "Find the known part: 4.", "Subtract: 8 − 4 = 4."],
          "Frame: “8 − 4 = 4. It is a part, so I subtract.”", "Use a bar model card.", "Adding 8 + 4. Response: “Part or whole?”", tools=[PW(8, [4, "?"])]),
        N("In this problem we use a bar model.", "The bar is the whole (12 cm), 1 part is 7 cm; a missing part is the whole minus the part.", ["Whole: 12.", "Part: 7.", "12 − 7 = 5."],
          "Frame: “Whole = part + part. 12 = 7 + 5.”", "Cover the missing part with a card.", "Writing 19. Response: “Can a part be longer than the whole?”",
          student="“A missing part: I subtract.”", tools=[PW(12, [7, "?"])]),
    ],
    "wedo": [
        N("In this problem we find a part across.", "The bottom (10 cm) is the whole width; the step (6 cm) is a part, so the top is 10 − 6 = 4 cm.", ["Whole: the bottom, 10.", "Part: the step, 6.", "10 − 6 = 4."],
          "Frame: “The top is a part, so I subtract.”", "Lay a 6 strip under the 10 strip.", "Writing 16. Response: “Is the top longer than the bottom?”", tools=[PW(10, [6, "?"])]),
        N("In this problem we find a whole up and down.", "The 2 vertical parts on the right (5 and 4) make the whole left side: 9 cm.", ["Find the vertical parts.", "The left side is the whole.", "5 + 4 = 9."],
          "Frame: “5 + 4 = 9. The 2 parts make the whole.”", "Gesture up and down along each side.", "Adding 4 + 5 from the top and step. Response: “Up and down sides only.”", tools=[PW(9, [5, 4])]),
        N("In this problem 2 sides are missing.", "a is a part across: 12 − 5 = 7. b is a whole up and down: 3 + 5 = 8.", ["1. Side a: part. 12 − 5 = 7.", "2. Side b: whole. 3 + 5 = 8.", "Write both with cm."],
          "Frame: “a is a part, so I subtract. b is a whole, so I add.”", "Do side a, then cover it and do side b.", "Adding for both. Response: “Part or whole for each?”", tools=[PW(12, [5, "?"]), PW("?", [3, 5]), GR]),
        N("In this problem we choose the number sentence.", "The top is a part of the bottom (10 cm), so 10 − 2 = 8.", ["Is the top a part or the whole?", "A part: subtract.", "Circle b)."],
          "Frame: “It is a part, so I subtract: 10 − 2 = 8.”", "Show strips: 8 and 2 make 10.", "Choosing 10 + 2 = 12. Response: “Can the top be longer than the bottom?”", tools=[PW(10, [2, "?"])]),
    ],
    "youdo": [
        N("In this problem we find a whole side.", "The vertical parts 3 and 5 make the left side: 8 cm.", ["Find the vertical parts.", "Add: 3 + 5.", "Write 8."],
          "Frame: “3 + 5 = 8. The 2 parts make the whole.”", "Lay 2 strips.", "Writing 2. Response: “Whole: add.”", tell="“Up and down sides go together.”", tools=[PW(8, [3, 5])]),
        N("In this problem we find a part.", "Bottom 9 is the whole; top 5 is a part: 9 − 5 = 4 cm.", ["Whole: 9.", "Part: 5.", "Subtract."],
          "Frame: “9 − 5 = 4. It is a part.”", "Use a bar model card.", "Writing 14. Response: “Part: subtract.”", tell="“Is it a part or a whole?”", tools=[PW(9, [5, "?"])]),
        N("In this problem we use opposite sides.", "Opposite sides of a rectangle are equal: the bottom is 15 m.", ["Find the opposite side.", "Write 15."],
          "Frame: “Opposite sides are equal, so it is 15 m.”", "Color matching sides.", "Writing 6. Response: “Which side is opposite?”", tell="“Write m, not cm.”", tools=[RU]),
        N("In this problem the whole is missing.", "The top (6) and the step (7) are the parts of the bottom: 6 + 7 = 13 cm.", ["Find the 2 parts across.", "The bottom is the whole.", "6 + 7 = 13."],
          "Frame: “6 + 7 = 13. The 2 parts make the whole width.”", "Lay 2 strips under the bottom.", "Writing 1. Response: “Whole: add.”", tell="“The bottom is the whole.”", tools=[PW(13, [6, 7])]),
        N("In this problem we find a part up and down.", "The left side (11) is the whole height; the drop (4) is a part: 11 − 4 = 7 cm.", ["Whole: 11.", "Part: 4.", "11 − 4 = 7."],
          "Frame: “11 − 4 = 7. It is a part.”", "Use a bar model card.", "Writing 15. Response: “Part or whole?”", tell="“Check: up and down sides.”", tools=[PW(11, [4, "?"])]),
        N("In this problem we choose the number sentence.", "The bottom (14) is the whole; the top (6) is a part; the step is 14 − 6 = 8.", ["Whole: 14.", "Part: 6.", "Circle 14 − 6 = 8."],
          "Frame: “It is a part, so I subtract.”", "Use strips.", "Choosing 14 + 6. Response: “Can a part be 20?”", tell="“Part or whole first.”", tools=[PW(14, [6, "?"])]),
        N("In this problem 2 sides are missing.", "a is a part across: 15 − 9 = 6. b is a part up and down: 11 − 4 = 7.", ["1. Side a: 15 − 9 = 6.", "2. Side b: 11 − 4 = 7.", "Write both with cm."],
          "Frame: “a and b are parts, so I subtract.”", "Do one side at a time; cover the other.", "Using 10 for b's whole. Response: “Which side is the whole height?”",
          tell="“2 steps. Part or whole for each.”", reveals="Finds 2 missing sides. Skip if overloaded.", tools=[PW(15, [9, "?"]), PW(11, [4, "?"]), GR]),
        N("In this problem Tiny is wrong.", "The missing side is a part of the 13 cm bottom, so subtract: 13 − 9 = 4 cm.", ["Is it a part or a whole? A part.", "Subtract: 13 − 9.", "Write 4."],
          "Frame: “It is a part, so I subtract. A part cannot be longer than the whole.”", "Show strips: 9 and 4 make 13.", "Agreeing with Tiny. Response: “Is 22 longer than the bottom?”",
          tell="“A part is shorter than the whole.”", reveals="Explains part and whole. Skip if overloaded.", tools=[PW(13, [9, "?"])]),
    ],
    "exit": [
        N("In this problem we find a part.", "The bottom (6 cm) is the whole width and the top (4 cm) is a part, so the step is 6 − 4 = 2 cm.",
          ["Find the whole: 6.", "Find the part: 4.", "Subtract: 6 − 4 = 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10. Note it.", reveals="Subtracts a part from the whole.", tools=[PW(6, [4, "?"])]),
        N("In this problem we find a whole.", "The 2 vertical parts (4 cm and 3 cm) make the whole left side: 4 + 3 = 7 cm.",
          ["Find the 2 vertical parts.", "The missing side is the whole.", "Add: 4 + 3 = 7."], "Read the question aloud.",
          "Read aloud.", "Writing 1. Note it.", reveals="Adds 2 parts to find the whole.", tools=[PW(7, [4, 3])]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
_SUB = lambda w, p, u="cm": S([f"Lay a {w} {u} strip for the whole side.", f"Lay a {p} {u} strip under it, lined up at one end.", f"The gap is the missing part: {w - p} {u}."],
                              ["Draw a bar model: the whole on top, 2 parts below.", f"Write {w} on top and {p} in 1 part.", f"{w} − {p} = {w - p}."],
                              "“It is a part, so I subtract: whole − part.”", f"Count on from {p} to {w}.", [PW(w, [p, "?"])])
_ADD = lambda a, b, u="cm": S([f"Lay a {a} {u} strip and a {b} {u} strip end to end.", f"Lay them beside the missing side: they match it.", f"{a} + {b} = {a + b} {u}."],
                              ["Draw a bar model: 2 parts below, the whole on top.", f"Write {a} and {b} in the parts.", f"Add: {a + b}."],
                              "“It is the whole, so I add the 2 parts.”", "Trace the 2 parts in one color and the whole in another.", [PW(a + b, [a, b])])
_SUP = {
    "prereq": [
        S(["Take 11 counters.", "Take away 6.", "Count what is left: 5."], ["Draw a number line.", "Jump from 6 to 11: 5."], "“Subtract finds the part that is left.”",
          "Count on from 6 on fingers.", [{"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[6, 11, "+5"]]}]),
        S(["Take 9 counters.", "Put 3 in one part.", "The rest go in the other part: 6."], ["Draw the part-whole model.", "Write 9 − 3 = 6."], "“Whole − part = the other part.”",
          "Use a ten frame: 9 dots, cover 3.", [{"k": "partwhole", "whole": 9, "parts": [3, 6]}]),
        S(["Make a rectangle with 2 long and 2 short straws.", "Lay the top straw on the bottom: the same length."], ["Color the top and bottom red.", "Color the 2 short sides blue."],
          "“Opposite sides of a rectangle are equal.”", "Fold a paper rectangle in half: the sides match.", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
    ],
    "ido": [_ADD(4, 3), _SUB(8, 4), _SUB(12, 7)],
    "wedo": [_SUB(10, 6), _ADD(5, 4),
             S(["Side a: lay a 5 cm strip on the 12 cm strip; the gap is 7 cm.", "Side b: lay 3 cm and 5 cm strips end to end: 8 cm."],
               ["Draw 2 bar models, one for a and one for b.", "a: whole 12, part 5.", "b: parts 3 and 5."],
               "“a is a part, so subtract. b is a whole, so add.”", "Cover side b while you find side a.", [PW(12, [5, "?"]), PW(8, [3, 5])]),
             _SUB(10, 2)],
    "youdo": [_ADD(3, 5), _SUB(9, 5),
              S(["Make the rectangle with straws.", "Lay the top straw on the bottom: 15 m."], ["Color the top and bottom the same color."],
                "“Opposite sides are equal.”", "Point to the side opposite the missing one.", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
              _ADD(6, 7), _SUB(11, 4), _SUB(14, 6),
              S(["Side a: lay a 9 cm strip on a 15 cm strip; the gap is 6 cm.", "Side b: lay a 4 cm strip on an 11 cm strip; the gap is 7 cm."],
                ["Draw 2 bar models.", "a: whole 15, part 9.", "b: whole 11, part 4."], "“Both are parts, so subtract both.”", "Do side a, then cover it and do side b.",
                [PW(15, [9, "?"]), PW(11, [4, "?"])]),
              _SUB(13, 9)],
    "exit": [_SUB(6, 4), _ADD(4, 3)],
}
_SUP["exit"] = [dict(x, ideas="Exit ticket: support only after the student tries alone.") for x in _SUP["exit"]]
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 6 × 4.", "Think 6 groups of 4.", "Double 3 × 4 = 12: 24.", "Write 24."],
       point="6 × 4 is 6 groups of 4. It is double 3 × 4.", ell="Frame: “6 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
       watch="Writing 10 (6 + 4). Response: “6 groups of 4, not 6 + 4.”", tools=[{"k": "multchart", "hit": [6, 4]}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 24}],
       support=S(["Make 6 groups of 4 counters.", "Count in 4s: 24."], ["Draw 6 rows of 4 dots.", "Count in 4s."], "“× means groups of.”", "Start with 5 × 4 = 20.",
                 [{"k": "equalgroups", "groups": 6, "each": 4, "total": 24}])),
    gd(intro="In this box we read the time.", steps=["The hour hand is past 3.", "Count the minutes in 5s to 45.", "Count on 2 more: 47.", "Write 3:47."],
       point="The short hand shows the hour. The long hand shows the minutes: count in 5s, then 1s.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with movable hands.",
       watch="Writing 4:47 (the hour hand is near 4). Response: “The hand has not reached 4 yet.”", tools=[{"k": "clock", "time": "3:47"}],
       support=S(["Set a clock to 3:47.", "Move the long hand from 12 in 5s, then 1s."], ["Draw a clock.", "Write 5, 10, 15 ... by the numbers."], "“Count the minutes in 5s, then 1s.”",
                 "Read 3:45 first, then 2 more minutes.", [{"k": "clock", "time": "3:47"}])),
    gd(intro="In this box we subtract 3-digit numbers.", steps=["Write 532 − 127 in columns.", "Ones: 2 − 7? Exchange 1 ten for 10 ones: 12 − 7 = 5.", "Tens: 2 − 2 = 0.", "Hundreds: 5 − 1 = 4: 405."],
       point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “532 − 127 = ___.”", tier2="Give base 10 blocks to make 532.",
       watch="Writing 415 (7 − 2 in the ones). Response: “Top number first: 2 − 7. Exchange.”", tools=[{"k": "column", "op": "-", "a": 532, "b": 127}],
       support=S(["Make 532 with base 10.", "Exchange 1 ten for 10 ones.", "Take away 127. Count: 405."], ["Draw a number line.", "Jump back 100, then 20, then 7."],
                 "“Not enough ones: exchange a ten.”", "Try 32 − 27 first.", [{"k": "pvchart", "digits": 532}])),
    gd(intro="In this box we find half.", steps=["Half means 2 equal parts.", "Share 20 into 2 equal groups.", "Write 10."],
       point="Half of 20 is one of 2 equal parts: 10 + 10 = 20.", ell="Frame: “Half of 20 is ___.”", tier2="Give 20 counters to share.",
       watch="Writing 40 (double). Response: “Half is smaller. Share into 2 equal parts.”", tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}],
       support=S(["Take 20 counters.", "Share them into 2 groups.", "Count 1 group: 10."], ["Draw a bar for 20.", "Split it into 2 equal parts."], "“Half means 2 equal parts.”",
                 "Use 2 ten frames: 1 full frame each.", [{"k": "counters", "n": 20}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4}, {"k": "multchart", "hit": [6, 4]}],
        [{"k": "clock", "time": "3:47"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 47, "show": "?", "answer": 47}], "label": "Minutes past the hour"}],
        [{"k": "base10", "a": 532, "b": 127, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 532, "b": 127}, {"k": "pvchart", "digits": 532}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "sharemat", "total": 20, "groups": 2, "mode": "share", "answer": 10}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [6, 11], "jumps": [[6, 11, "+5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [6, "?"], "answer": 5}, {"k": "column", "op": "-", "a": 11, "b": 6, "mode": "steps"}],
        [{"k": "partwhole", "whole": 9, "parts": [3, 6]}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [3, 6]}],
        [{"k": "ruler", "unit": "cm", "length": 15}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 7, "+3"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [4, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 8, "+4"]], "label": "cm"}, {"k": "column", "op": "-", "a": 8, "b": 4, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [7, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "ends", "jumps": [[0, 7, "+7"], [7, 12, "+5"]], "label": "cm"}, {"k": "column", "op": "-", "a": 12, "b": 7, "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 10, "+4"]], "label": "cm"}, {"k": "column", "op": "-", "a": 10, "b": 6, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, 4], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 9, "+4"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [5, "?"], "unit": "cm"}, {"k": "grid", "cols": 10, "rows": 8}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 12, "+7"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [2, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "jumps": [[0, 2, "+2"], [2, 10, "+8"]], "label": "cm"}, {"k": "column", "op": "-", "a": 10, "b": 2, "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, 5], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 3, "+3"], [3, 8, "+5"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 9, "+4"]], "label": "cm"}, {"k": "column", "op": "-", "a": 9, "b": 5, "mode": "steps"}],
        [{"k": "ruler", "unit": "cm", "length": 15}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [6, 7], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 13, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 13, "+7"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [4, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 11, "+7"]], "label": "cm"}, {"k": "column", "op": "-", "a": 11, "b": 4, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [6, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 14, "step": 1, "labels": "ends", "jumps": [[0, 6, "+6"], [6, 14, "+8"]], "label": "cm"}, {"k": "column", "op": "-", "a": 14, "b": 6, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [9, "?"], "unit": "cm"}, {"k": "grid", "cols": 10, "rows": 8}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "ends", "jumps": [[0, 9, "+9"], [9, 15, "+6"]], "label": "cm"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [9, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 13, "step": 1, "labels": "ends", "jumps": [[0, 9, "+9"], [9, 13, "+4"]], "label": "cm"}, {"k": "column", "op": "-", "a": 13, "b": 9, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 6, "parts": [4, "?"], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 6, "+2"]], "label": "cm"}, {"k": "column", "op": "-", "a": 6, "b": 4, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 7, "+3"]], "label": "cm"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 24}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "clock", "time": "3:47"}, {"k": "clock", "time": "3:47"}),
        ({"k": "pvchart", "digits": 532}, {"k": "base10", "a": 532, "b": 127, "op": "-", "cols": ["H", "T", "O"]}),
        ({"k": "sharemat", "total": 20, "groups": 2, "mode": "share", "answer": 10}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[6, 11, "+5"]]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [6, 11], "jumps": [[6, 11, "+5"]]}),
        ({"k": "partwhole", "whole": 9, "parts": [3, 6]}, {"k": "partwhole", "whole": 9, "parts": [3, 6]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [4, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [4, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [7, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [7, "?"], "unit": "cm"}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, 4], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, 4], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [5, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [5, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [2, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [2, "?"], "unit": "cm"}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, 5], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [3, 5], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"], "unit": "cm"}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "ruler", "unit": "cm", "length": 15}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [6, 7], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [6, 7], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [4, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 11, "parts": [4, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [6, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [6, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [9, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [9, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [9, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [9, "?"], "unit": "cm"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 6, "parts": [4, "?"], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 6, "parts": [4, "?"], "unit": "cm"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [4, 3], "unit": "cm"}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
