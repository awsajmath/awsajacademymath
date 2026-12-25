"""Grade 2 · Parallel and perpendicular (site title "Parallel and perpendicular"; on the site calendar in G4 W22 too).
Sources: WRM Y3 Summer Block 4 (Shape) Step 6 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: pairs of lines with blue arrow marks (parallel) and a red
square mark (perpendicular, a right angle), lines that would meet, plain shapes, squared paper to draw on.
CCSS test formats added (G4 Geometry test, 4.G.A.1 / 4.G.A.2): "Draw 2 parallel lines. Draw 2 perpendicular lines."
(You Do + Exit) and "Circle the shapes with right angles. Box the shapes with perpendicular sides." (You Do); plus
circle all that apply, 4-option multiple choice and true or false with "Explain why". Year build yb50 (24 Nov)."""
from lessons import lines as wlines
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices
from defs._yb50_geo import angle, lettered, lines, sqpaper, labelled_papers, shape, shapes_lettered, SHAPES, reg

# ---------------------------------------------------------------- line pictures (pixel coordinates)
PAR_H = lines([((15, 40), (175, 40)), ((50, 110), (140, 110))], 190, 150, arrows=(0, 1))
PAR_D = lines([((20, 135), (110, 20)), ((85, 135), (175, 20))], 190, 150, arrows=(0, 1),
              gaps=[((47, 100.5), (87.4, 132)), ((83, 54.5), (123.4, 86))])
PAR_D2 = lines([((20, 135), (110, 20)), ((85, 135), (175, 20))], 190, 150)
MEET_V = lines([((30, 20), (85, 135)), ((160, 20), (105, 135))], 190, 150)
CROSS = lines([((15, 115), (175, 45)), ((50, 20), (150, 135))], 190, 150)
D1, D2 = (0.866, -0.5), (0.5, 0.866)
PERP_T = lines([((95 - 80 * D1[0], 75 - 80 * D1[1]), (95 + 80 * D1[0], 75 + 80 * D1[1])),
                ((95 - 60 * D2[0], 75 - 60 * D2[1]), (95 + 60 * D2[0], 75 + 60 * D2[1]))], 190, 150,
               right=(95, 75, D1[0], D1[1], D2[0], D2[1]))
PERP_L = lines([((40, 20), (40, 130)), ((40, 130), (165, 130))], 190, 150, right=(40, 130, 0, -1, 1, 0))
PAR_V = lines([((65, 20), (65, 130)), ((125, 20), (125, 130))], 190, 150)
GAP_T = lines([((95, 20), (95, 92)), ((20, 128), (170, 128))], 190, 150)
LONG_SHORT = lines([((15, 45), (175, 45)), ((60, 110), (130, 110))], 190, 150)


def flagpic():
    """a plain flag with 3 vertical stripes (horizontal / vertical warm-up)."""
    return lettered([lines([((10, 60), (110, 60))], 120, 120), lines([((60, 10), (60, 110))], 120, 120),
                     lines([((15, 105), (105, 15))], 120, 120)], cell=120, gap=24)


WARM4 = [
    calc("36 + 25 =", "61", "Addition", "fluency"),
    Wm(wq("Count the sides.", shape(SHAPES["pentagon"], s=1.3), "{B} sides"), "5 sides", "How many sides does a pentagon have?", "Shape", "last term"),
    Wm(wq("Circle the vertical line.", flagpic(), None), "B", "Which line is vertical: A, B or C?", "Lines", "last week"),
    Wm(big("1 minute = {B} seconds"), "60", "1 minute = ___ seconds", "Time", "last month"),
]

L = dict(
    id="G2_Parallel_and_perpendicular", warm_h=30, check_h=46,
    tools=["angle", "shapes2d", "grid", "dots"],
    grade="Grade 2",
    title="Parallel and perpendicular",
    ican="I can find and draw parallel and perpendicular lines.",
    ccss="2.G.A.1, 4.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 6",
    prereq=[
        dict(q=wq("Circle the right angle.", lettered([angle(45), angle(90, 0), angle(130, 0)], cell=170, per_row=2)),
             a="B", slide="Which is a right angle: A, B or C?"),
        dict(q=wq("How many right angles?", shape(SHAPES["rectangle"], s=1.2, marks=(0, 1, 2, 3)), "{B} right angles"), a="4",
             slide="How many right angles does a rectangle have?"),
        dict(q=wq("Is the line horizontal or vertical?", lines([((20, 40), (200, 40))], 220, 80)) + fr(pick("horizontal", "vertical")),
             a="horizontal", slide="Is the line horizontal or vertical?"),
    ],
    intro=dict(
        vocab=[("parallel", "always the same distance apart; they never meet"), ("perpendicular", "lines that meet at a right angle"),
               ("right angle", "a square corner, a quarter turn")],
        svg=lettered([PAR_D, PERP_T], ["parallel", "perpendicular"], fs=26, cell=190),
        rule="Parallel lines are always the same distance apart. They never meet. Perpendicular lines meet at a right angle.",
        stem="These lines are parallel because they are always the same distance apart. These lines are perpendicular because they meet at a right angle.",
    ),
    ido=[
        dict(prompt="Are these lines parallel?", svg=PAR_D, work=fr(pick("parallel", "not parallel")), a="parallel",
             notes="The blue gaps are the same all the way along. The lines will never meet. They are parallel."),
        dict(prompt="Are these lines parallel?", svg=MEET_V, work=fr(pick("parallel", "not parallel")), a="not parallel",
             notes="The gap gets smaller at the bottom. If the lines carry on, they meet. Not parallel."),
        dict(prompt="Are these lines perpendicular?", svg=PERP_T, work=fr(pick("perpendicular", "not perpendicular")), a="perpendicular",
             notes="Put a paper corner where they cross. It fits: a right angle. They are perpendicular, even when they are tilted."),
    ],
    wedo=[
        dict(prompt="Circle all the pairs of parallel lines.", svg=lettered([PAR_H, MEET_V, PAR_D2, CROSS], per_row=4, cell=190), a="A and C",
             notes="A: same gap, different lengths: parallel. B: would meet. C: same gap: parallel. D: they cross."),
        dict(prompt="Draw a line parallel to this line.", svg=sqpaper(9, 5, 40, segs=[((1, 4), (3, 1))]),
             a="Any line that goes 2 squares across and 3 squares up, for example from (5, 4) to (7, 1).",
             notes="Count the squares: 2 across, 3 up. Start somewhere else. Go 2 across, 3 up again. Same gap all the way."),
        dict(prompt="Ebtisam says the lines are not perpendicular because they do not meet. Do you agree? Explain why.", svg=GAP_T,
             work=fr(pick("Yes", "No")) + fr("because") + wlines(1), a="No. Make the lines longer: they meet at a right angle, so they are perpendicular.",
             notes="Make the vertical line longer with a ruler. It meets the other line at a right angle. Perpendicular."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the parallel lines.", svg=lettered([CROSS, PAR_V, MEET_V], cell=190), a="B"),
        dict(stars=1, prompt="Circle the perpendicular lines.", svg=lettered([CROSS, PERP_L, PAR_H], cell=190), a="B"),
        dict(stars=1, prompt="Draw a line parallel to this line.", svg=sqpaper(9, 5, 40, segs=[((1, 1), (6, 1))]),
             a="Any horizontal line on the grid, for example from (1, 3) to (6, 3)."),
        dict(stars=2, prompt="1. Draw 2 parallel lines. 2. Draw 2 perpendicular lines.", svg=sqpaper(10, 5, 40),
             a="Parallel: 2 lines the same distance apart. Perpendicular: 2 lines that meet at a right angle."),
        dict(stars=2, prompt="1. Circle the shapes with a right angle. 2. Draw a box around the shapes with perpendicular sides.",
             svg=shapes_lettered(["square", "equilateral triangle", "right triangle", "parallelogram", "rectangle", "hexagon"], per_row=6, cell=150),
             a="Circle A, C and E. Box A, C and E: the same shapes, because a right angle makes perpendicular sides."),
        dict(stars=2, prompt="Draw a line perpendicular to this line.", svg=sqpaper(9, 5, 40, segs=[((4, 0), (4, 5))]),
             a="Any horizontal line that meets or crosses the vertical line, for example from (1, 3) to (8, 3)."),
        dict(stars=3, prompt="Amir says the lines are not parallel because they are different lengths. True or false? Explain why.", svg=LONG_SHORT,
             work=TF + fr("because") + wlines(1), a="False. They are always the same distance apart, so they are parallel. Length does not matter."),
        dict(stars=3, prompt="Which shape has 2 pairs of parallel sides? Circle the answer.",
             svg=shapes_lettered(["right triangle", "rectangle", "trapezoid", "pentagon"], per_row=4, cell=140, s=0.95),
             a="B (the rectangle)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the word for each pair of lines.", svg=lettered([PAR_D2, PERP_T], cell=190),
             work=fr("A: " + pick("parallel", "perpendicular")) + fr("B: " + pick("parallel", "perpendicular")), a="A: parallel. B: perpendicular."),
        dict(wide=True, prompt="1. Draw 2 parallel lines. 2. Draw 2 perpendicular lines.", svg=sqpaper(10, 5, 40),
             a="Parallel: same distance apart, never meet. Perpendicular: meet at a right angle."),
    ],
)
L["student_intro"] = "In this lesson we will find and draw parallel and perpendicular lines."
finish_warm(L, WARM4, "Use rods for 36 + 25; touch and count each side; trace the line with a finger: up and down is vertical; count 60 seconds on a clock.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 6 · Parallel and perpendicular"
L["guide_url"] = "https://drive.google.com/file/d/1wCW2hD4368VEuibfb-6qRasp8uIC0x6p/view"
L["guide"] = guide(
    one="Parallel lines stay the same distance apart and never meet; perpendicular lines meet (or would meet) at a right angle: “These lines are parallel because they are always the same distance apart.”",
    dnm="check, do not guess: measure the gap at both ends for parallel; hold a paper corner at the meeting point for perpendicular. Length and tilt do not matter.",
    model="Two rulers (or geostrips) on squared paper: slide one along to show the gap stays the same; turn one to cross at a right angle and check with a paper corner.",
    avoid="Judging parallel by length (Amir). Saying “not perpendicular” before making the lines longer (Ebtisam). Only accepting horizontal and vertical lines.",
    strands=["addition (fluency)", "shape (last term)", "lines (last week)", "time (last month)"],
    checks=["Right angle: B.", "A rectangle has 4 right angles.", "The line is horizontal."],
    gate="perpendicular needs right angle. If students cannot find a right angle with a paper corner, run the instructional assistant pre-teach (right angles in a rectangle) first.",
    vocab=[("parallel", "always the same distance apart; they never meet"), ("perpendicular", "lines that meet at a right angle"),
           ("right angle", "a square corner, a quarter turn")],
    words=["“Is the gap the same all the way along?”", "“If the lines carry on, will they meet?”",
           "“Do they meet at a right angle? Check with a paper corner.”", "“Does the length change if they are parallel?”"],
    routine="Look at the lines, check the gap or the corner, say the word, say why.",
    route=["Recap: a right angle is a square corner; lines can be horizontal, vertical or diagonal.",
           "Parallel: 2 rulers the same distance apart. Slide them: they never meet. Add the arrow marks.",
           "Not parallel: the gap gets smaller, so the lines would meet.", "Perpendicular: cross the rulers at a right angle. Check with a paper corner. Add the square mark.",
           "Tilt the rulers: still perpendicular. Make short lines longer before deciding."],
    ido_watch=["<b>Mixes up the 2 words:</b> “Arrows mean parallel. The square corner means perpendicular.”",
               "<b>Says the tilted lines are not perpendicular:</b> “Turn the paper. Does the corner fit?”"],
    talk="Partner A says parallel or perpendicular. Partner B checks with a paper corner or a ruler gap. Swap.",
    wedo_watch=["<b>Says A is not parallel because one line is short:</b> “Length does not matter. Check the gap.”",
                "<b>Draws the new line the wrong way:</b> “Count the squares across, then up. Do the same again.”"],
    stuck="Give 2 rulers and a paper corner. Lay the rulers on the picture first, then decide.",
    indep="Check every student's first ★ problem within 2 minutes. Keep rulers, squared paper and paper corners on the tables. Read each question aloud.",
    skip="Protect: parallel (same gap, never meet) and perpendicular (right angle) with the check. Leave the ★★★ problems until the 2 words are secure.",
    exits=["A parallel, B perpendicular: knows both words.", "Draws 2 parallel lines and 2 perpendicular lines: checks with the gap and the corner."],
    show="Show Amir: “The lines are not parallel because they are different lengths.” Agree? (No: the gap is the same all the way, so they are parallel.)",
    stems="“These lines are parallel because ___.” “These lines are perpendicular because ___.” “They are not parallel because they would meet.”",
    support="Rulers, geostrips, squared paper and paper corners (right-angle checkers) on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: parallel, perpendicular, right angle.",
                      point="Parallel lines keep the same gap, so they never meet. Perpendicular lines meet at a right angle. We check each one; we do not guess.",
                      ell="Hold 2 rulers apart: “parallel”. Cross them: “perpendicular”. Show a paper corner: “right angle”. Students copy with their arms and echo.",
                      student="“These lines are parallel because they are always the same distance apart.” Choral, partner, alone.",
                      tier2="Give 2 rulers and a paper corner. Students build each picture before they say the word.")

AN = lambda d: {"k": "angle", "deg": d}
SH = lambda *n: {"k": "shapes2d", "shapes": list(n), "show": ["angles"]}
GR = lambda c=9, r=5: {"k": "grid", "cols": c, "rows": r}
attach(L, {
    "prereq": [
        N("In this problem we find a right angle.", "A right angle is a square corner, like the corner of paper.",
          ["Hold a paper corner on each angle.", "Does it fit exactly?", "Circle B."],
          "Frame: “B is a right angle.”", "Give a paper corner to hold on each angle.", "Circling C (it looks bigger). Response: “Does the paper corner fit?”",
          tools=[AN(90)]),
        N("In this problem we count right angles.", "Every corner of a rectangle is a square corner, so there are 4.",
          ["Touch each corner.", "Check it with a paper corner.", "Count: 4."],
          "Frame: “A rectangle has ___ right angles.”", "Count the corners on a real book.", "Writing 2 (only the bottom). Response: “Touch all 4 corners.”",
          tools=[SH("rectangle")]),
        N("In this problem we name a line.", "Horizontal lines go across, like the floor. Vertical lines go up and down.",
          ["Trace the line with a finger.", "Across or up and down?", "Circle horizontal."],
          "Gesture: arm across = horizontal, arm up = vertical.", "Trace the line, then copy it with an arm.", "Circling vertical. Response: “Does it go across like the floor?”",
          stuck="Gate: if right angles are not secure, run the instructional assistant pre-teach before perpendicular."),
    ],
    "ido": [
        N("In this problem we check if 2 lines are parallel.", "Parallel lines keep the same gap. The blue gaps are the same, so the lines never meet.",
          ["Look at the gap at the top.", "Look at the gap at the bottom.", "Same gap: parallel."],
          "Frame: “They are parallel because they are always the same distance apart.”", "Lay 2 rulers on the lines. Slide one along.",
          "Saying not parallel because they slope. Response: “Is the gap the same?”",
          say="“Is the gap the same all the way along?”", student="“The lines are parallel.”", tools=[GR()]),
        N("In this problem the lines are not parallel.", "The gap gets smaller at the bottom. If the lines carry on, they meet. Parallel lines never meet.",
          ["Look at the gap at the top.", "Look at the gap at the bottom.", "Make the lines longer with a ruler.", "They meet: not parallel."],
          "Frame: “They are not parallel because they would meet.”", "Make the lines longer with a ruler and a pencil.",
          "Saying parallel because they do not touch. Response: “Make them longer. Do they meet?”", tools=[GR()]),
        N("In this problem we check for a right angle.", "The lines meet at a square corner, so they are perpendicular. Tilting does not change the angle.",
          ["Find where the lines meet.", "Put a paper corner there.", "It fits: a right angle.", "Perpendicular."],
          "Frame: “They are perpendicular because they meet at a right angle.”", "Turn the sheet so one line is horizontal. Check with the corner.",
          "Saying no because the lines are tilted. Response: “Turn the paper. Does the corner fit?”", say="“Check with a corner.”", tools=[AN(90)]),
    ],
    "wedo": [
        N("In this problem we find all the parallel pairs.", "Check the gap in each pair. Length does not matter: A is parallel even with a short line.",
          ["Check the gap in A, B, C, D.", "Same gap: circle it.", "A and C."],
          "Frame: “___ is parallel because ___.”", "Lay 2 rulers on each pair.", "Leaving out A (different lengths). Response: “Length does not matter. Check the gap.”",
          tools=[GR()]),
        N("In this problem we draw a parallel line.", "A parallel line has the same slope: it goes the same squares across and up, so the gap stays the same.",
          ["Count the squares: 2 across, 3 up.", "Pick a new start dot.", "Go 2 across, 3 up.", "Join with a ruler."],
          "Frame: “I went ___ across and ___ up.”", "Slide a ruler from the line to a new place without turning it.",
          "Drawing a line that leans the other way. Response: “Count across and up again.”", tools=[GR()]),
        N("In this problem we check what Ebtisam says.", "Lines that do not touch yet can still be perpendicular: make them longer and check the corner.",
          ["Make the short line longer.", "Where do they meet?", "Check with a paper corner.", "Right angle: Ebtisam is wrong."],
          "Frame: “No, because they meet at a right angle.”", "Draw the longer line with a ruler, then check with a corner.",
          "Agreeing with Ebtisam. Response: “What happens if the line carries on?”", tools=[AN(90)]),
    ],
    "youdo": [
        N("In this problem we find the parallel lines.", "Parallel means the same gap all the way, so B.",
          ["Check the gap in each pair.", "Same gap: parallel.", "Circle B."], "Point to each pair and say the word.", "Lay 2 rulers on each pair.",
          "Circling A (they cross). Response: “Do they meet?”", tell="“Check the gap at both ends.”", tools=[GR()]),
        N("In this problem we find the perpendicular lines.", "Perpendicular lines meet at a right angle, so B.",
          ["Find where the lines meet.", "Check with a paper corner.", "Circle B."], "Frame: “B is perpendicular because ___.”", "Use a paper corner.",
          "Circling A (they cross, but not at a right angle). Response: “Does the corner fit?”", tell="“Use a paper corner.”", tools=[AN(90)]),
        N("In this problem we draw a parallel line.", "The line goes straight across. A parallel line also goes straight across, so the gap stays the same.",
          ["Pick a grid line.", "Draw straight across with a ruler.", "Check the gap at both ends."], "Gesture across: horizontal.", "Use a ruler on a grid line.",
          "Drawing a slanted line. Response: “Is the gap the same at both ends?”", tell="“Use the grid lines and a ruler.”", tools=[GR()]),
        N("In this problem we draw both kinds of lines.", "Parallel lines keep the same gap; perpendicular lines meet at a right angle. The grid lines help with both.",
          ["Parallel: draw 2 lines on grid lines, the same gap apart.", "Perpendicular: draw 1 across and 1 up and down.", "Make them meet.", "Check with a paper corner."],
          "Frame: “These are parallel. These are perpendicular.”", "Use a ruler on the grid lines.", "Swapping the 2 words. Response: “Arrows mean parallel; the square corner means perpendicular.”",
          tell="“Use a ruler. Label your lines.”", tools=[GR(6, 5)]),
        N("In this problem we find right angles in shapes.", "A right angle is where 2 perpendicular sides meet, so the same shapes get a circle and a box.",
          ["Check each corner with a paper corner.", "Circle shapes with a right angle: A, C, E.", "Box shapes with perpendicular sides.", "They are the same shapes."],
          "Frame: “It has a right angle, so the sides are perpendicular.”", "Give paper cut-outs of the shapes to check.",
          "Circling the parallelogram (D). Response: “Does the corner fit exactly?”", tell="“Check every corner. Then look again for perpendicular sides.”",
          tools=[SH("square", "equilateral triangle", "right triangle", "parallelogram", "rectangle", "hexagon")]),
        N("In this problem we draw a perpendicular line.", "The line goes up and down, so a line straight across meets it at a right angle.",
          ["Draw straight across on a grid line.", "Make it cross or touch the line.", "Check with a paper corner."],
          "Frame: “My line is perpendicular because ___.”", "Use a paper corner on the line, then draw along its edge.",
          "Drawing a line that does not reach. Response: “Make it meet the line.”", tell="“Your line must meet the line at a right angle.”", tools=[GR(), AN(90)]),
        N("In this problem we check what Amir says.", "Parallel is about the gap, not the length. The gap is the same, so the lines are parallel.",
          ["Check the gap at both ends.", "Same gap: parallel.", "Amir is wrong: false.", "Write why."], "Frame: “False, because the gap is the same.”",
          "Lay 2 rulers on the lines.", "Circling true. Response: “Does length change the gap?”", tell="“Check the gap, not the length.”",
          reveals="Knows parallel does not depend on length. Skip if overloaded.", tools=[GR()]),
        N("In this problem we find parallel sides in shapes.", "A rectangle has 2 pairs of sides that are the same gap apart: top and bottom, left and right.",
          ["Look at each shape.", "Find sides with the same gap.", "Count the pairs.", "B has 2 pairs."], "Frame: “B has ___ pairs of parallel sides.”",
          "Trace each pair with 2 colors.", "Choosing C (1 pair). Response: “How many pairs? We need 2.”", tell="“Look for 2 pairs, not 1.”",
          reveals="Finds parallel sides in shapes. Skip if overloaded.", tools=[SH("right triangle", "rectangle", "trapezoid", "pentagon")]),
    ],
    "exit": [
        N("In this problem we name the lines.", "A: same gap, parallel. B: a right angle, perpendicular.", ["Check the gap.", "Check the corner."],
          "Read the question aloud.", "Read aloud.", "Swapping the words. Note it; do not correct now.", reveals="Knows both words."),
        N("In this problem we draw both kinds of lines.", "2 lines with the same gap; 2 lines that meet at a right angle.", ["Draw parallel lines.", "Draw perpendicular lines."],
          "Read the question aloud.", "Read aloud.", "Perpendicular lines that meet at a slant. Note it for tomorrow.", reveals="Draws and checks both kinds of lines."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, COL, BUN, SH2, ANG, GRID, CV, NL

_PAR = S(["Lay 2 pencils on the table like train tracks.", "Slide a ruler between them: the gap stays the same.", "They never meet: parallel."],
         ["On squared paper, count the squares between the lines at both ends.", "The same number of squares: parallel."],
         "“Parallel lines stay the same distance apart. They never meet.”", [GRID(9, 5)])
_PER = S(["Lay 2 pencils so they meet like the corner of a book.", "Fit the corner of a paper square in the angle: it fits."],
         ["Draw the 2 lines. Draw a small square in the corner where they meet."], "“Perpendicular lines meet at a right angle.”", [ANG(90), GRID(9, 5)])


def _not_par():
    return S(["Lay 2 pencils with one end closer together.", "Slide a ruler between them: the gap gets smaller.", "If you make them longer, they meet: not parallel."],
             ["On squared paper, count the squares between the lines at each end.", "The numbers are different: not parallel."],
             "“The gap changes, so they are not parallel.”", [GRID(9, 5)])


sup(L, {
    "prereq": [
        S(["Fit the corner of a paper square into each angle.", "It fits exactly in B: a right angle."], ["Draw a small square in the corner of B."],
          "“A right angle is a square corner.”", [ANG(90)]),
        S(["Fit a paper square corner into each corner of a rectangle.", "All 4 corners fit: 4 right angles."], ["Draw the rectangle. Draw a small square in each corner."],
          "“A rectangle has 4 square corners.”", [SH2(["rectangle"], ["angles"])]),
        S(["Lay a pencil flat on the table, like the floor.", "It goes side to side: horizontal."], ["Draw a horizon line across the page: flat like the line."],
          "“Horizontal is flat, like the floor.”", [GRID(9, 5)]),
    ],
    "ido": [_PAR, _not_par(), _PER],
    "wedo": [
        S(["Check each pair with a ruler: slide it along the gap.", "A and C keep the same gap: parallel."], ["Count the squares between each pair at both ends."],
          "“Same gap at both ends: parallel.”", [GRID(9, 5)]),
        S(["Lay a ruler on the line. Slide it, keeping it straight, to a new place.", "Draw along it: 2 across, 3 up, the same as the first line."],
          ["Count the squares the line goes: 2 across, 3 up.", "Draw a new line with the same moves."], "“Same moves on the grid: parallel.”", [GRID(9, 5)]),
        S(["Lay 2 straws that do not touch.", "Push one straw longer until they meet. Check the corner with a paper square: it fits."],
          ["Draw the lines longer with dashes until they meet.", "Draw the right angle square."], "“Make them longer. Do they meet at a right angle?”", [ANG(90)]),
    ],
    "youdo": [
        _PAR, _PER,
        S(["Lay a ruler along the line. Slide it up or down, keeping it flat.", "Draw a new flat line."], ["Count the squares: the new line stays the same number of rows away."],
          "“Same gap all the way: parallel.”", [GRID(9, 5)]),
        S(["Make train tracks with 2 straws: parallel.", "Make a letter L with 2 straws: perpendicular."], ["Draw = for parallel. Draw L for perpendicular."],
          "“= is parallel. L is perpendicular.”", [GRID(6, 5), ANG(90)]),
        S(["Fit a paper square corner into the corners of each shape.", "Where it fits, the 2 sides are perpendicular."], ["Draw a small square in each right angle you find."],
          "“A right angle means perpendicular sides.”", [SH2(["square", "equilateral triangle", "right triangle", "parallelogram", "rectangle", "hexagon"], ["angles"])]),
        S(["Hold a ruler upright on the line. Turn it until a paper square fits the corner.", "Draw along the ruler: a flat line across."],
          ["Draw a line across the up and down line. Draw the right angle square."], "“Up and down meets flat at a right angle.”", [GRID(9, 5), ANG(90)]),
        S(["Lay a long straw and a short straw like train tracks.", "Slide a ruler between: the gap stays the same."], ["Count the squares between the lines at both ends of the short line."],
          "“Length does not matter. The gap matters.”", [GRID(9, 5)]),
        S(["Run a finger along opposite sides of each shape.", "The rectangle has 2 pairs of sides that stay the same distance apart."],
          ["Mark parallel sides with arrows.", "Count the pairs: the rectangle has 2."], "“Opposite sides of a rectangle are parallel.”",
          [SH2(["right triangle", "rectangle", "trapezoid", "pentagon"], ["sides"])]),
    ],
    "exit": [
        S(["A: slide a ruler between the lines: same gap. Parallel.", "B: fit a paper square in the corner: it fits. Perpendicular."], ["Draw = next to A. Draw a small square next to B."],
          "“Same gap: parallel. Square corner: perpendicular.”", [GRID(9, 5), ANG(90)]),
        S(["Make train tracks with 2 straws.", "Make an L with 2 straws."], ["Draw = for parallel and L for perpendicular on squared paper."],
          "“Never meet: parallel. Meet at a right angle: perpendicular.”", [GRID(6, 5), ANG(90)]),
    ],
})

warm(L, [
    Wn("In this box we add 36 and 25.", ["Ones: 6 + 5 = 11.", "Exchange 10 ones for 1 ten. Write 1.", "Tens: 3 + 2 + 1 = 6. Write 61."],
       "11 ones is 1 ten and 1 one, so the tens get 1 more.", "Frame: “11 ones is 1 ten and 1 one.”", "Build both numbers with base 10.",
       "Writing 511 or 51. Response: “11 ones: exchange 10 for 1 ten.”", [COL("+", 36, 25)],
       S(["Build 36 and 25 with rods and cubes.", "11 ones: swap 10 for 1 rod. Count: 61."], ["Draw sticks and dots. Circle 10 dots: 1 new ten."],
         "“10 ones make 1 ten.”", [BUN(61), COL("+", 36, 25)])),
    Wn("In this box we count the sides of a pentagon.", ["Put a dot on one side.", "Count each side once.", "Stop at the dot: 5."],
       "A pentagon has 5 straight sides.", "Frame: “A pentagon has ___ sides.”", "Trace each side of a pentagon card with a finger.",
       "Counting a side twice. Response: “Mark where you start.”", [SH2(["pentagon"])],
       S(["Make a pentagon with 5 straws.", "Count the straws: 5."], ["Draw a pentagon. Check off each side."], "“5 sides: a pentagon.”", [SH2(["pentagon"])])),
    Wn("In this box we find the vertical line.", ["Vertical goes straight up and down.", "Look at A, B and C.", "B goes straight up: B."],
       "Vertical lines go straight up and down, like a flag pole.", "Frame: “Line ___ is vertical.”", "Hold a pencil straight up. Match it to each line.",
       "Circling the slanted line. Response: “Straight up, like a wall.”", [GRID(9, 5)],
       S(["Hold a string with a weight on the end. It hangs straight down: vertical.", "Hold it by each line: it matches B."], ["Draw a flag pole. It is vertical."],
         "“Vertical: straight up and down.”", [GRID(9, 5)])),
    Wn("In this box we say how many seconds are in 1 minute.", ["Watch the second hand go around once.", "That is 1 minute.", "It counts 60 seconds."],
       "1 minute is 60 seconds.", "Frame: “1 minute = 60 seconds.”", "Count in 10s with a clock: 10, 20 ... 60.",
       "Writing 100. Response: “Count the seconds around the clock: 60.”", [CV("min-s", [1, 2])],
       S(["Watch a timer for 1 minute. Count in 5s on the clock marks: 5, 10 ... 60."], ["Draw a clock. Write 5, 10 ... 60 round it."],
         "“The second hand goes around once: 60 seconds.”", [CV("min-s", [1, 2]), NL(0, 60, 10, marks=[60])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Parallel and perpendicular lines are Grade 4 (4.G.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 25 with your number cards.', choices=[60, 61, 62], answer=61, correct_when='Shows 61 (the number cards): 61'),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='word', prompt='Show the card: A, B or C?', choices=['A', 'B', 'C'], answer='B', correct_when='Shows B: B', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the card: A, B or C?', choices=['A', 'B', 'C'], answer='B', correct_when='Shows B: B', tool={'k': 'angle', 'deg': 90}),
        dict(mode='hold_up', card='fingers', prompt='Show how many right angles on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['angles']}),
        dict(mode='hold_up', card='word', prompt='Show the card: horizontal or vertical?', choices=['horizontal', 'vertical'], answer='horizontal', correct_when='Shows horizontal: horizontal', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these lines parallel?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: parallel', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these lines parallel?', choices=['yes', 'no'], answer='no', correct_when='Shows no: not parallel', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these lines perpendicular?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: perpendicular', tool={'k': 'angle', 'deg': 90}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the pairs of parallel lines.', correct_when='Points to A and C', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='build', prompt='Use the grid to show a line parallel to this line.', correct_when='Builds it: Any line that goes 2 squares across and 3 squares up, for example from (5, 4) to (7, 1).', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Make the lines longer: they meet at a right angle, so they are perpendicular.', tool={'k': 'angle', 'deg': 90}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the parallel lines.', correct_when='Points to B', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='point', prompt='Point to the perpendicular lines.', correct_when='Points to B', tool={'k': 'angle', 'deg': 90}),
        dict(mode='build', prompt='Use the grid to show a line parallel to this line.', correct_when='Builds it: Any horizontal line on the grid, for example from (1, 3) to (6, 3).', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='build', prompt='Use the grid to show 2 perpendicular lines.', correct_when='Builds it: Parallel: 2 lines the same distance apart. Perpendicular: 2 lines that meet at a right ...', tool={'k': 'grid', 'cols': 6, 'rows': 5}),
        dict(mode='build', prompt='Use the tool to make a box around the shapes with perpendicular sides.', correct_when='Builds it: Circle A, C and E. Box A, C and E: the same shapes, because a right angle makes ...', tool={'k': 'shapes2d', 'shapes': ['square', 'equilateral triangle', 'right triangle', 'parallelogram', 'rectangle', 'hexagon'], 'show': ['angles']}),
        dict(mode='build', prompt='Use the grid to show a line perpendicular to this line.', correct_when='Builds it: Any horizontal line that meets or crosses the vertical line, for example from (1, 3) to ...', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. They are always the same distance apart, so they are parallel. Length does not ...', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='point', prompt='Point to the right one.', correct_when='Points to B (the rectangle)', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'rectangle', 'trapezoid', 'pentagon'], 'show': ['angles']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the word for each pair of lines.', correct_when='Points to A: parallel. B: perpendicular.', tool={'k': 'grid', 'cols': 9, 'rows': 5}),
        dict(mode='build', prompt='Use the grid to show 2 perpendicular lines.', correct_when='Builds it: Parallel: same distance apart, never meet. Perpendicular: meet at a right angle.', tool={'k': 'grid', 'cols': 6, 'rows': 5}),
    ],
})
