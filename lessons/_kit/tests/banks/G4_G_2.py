"""G4.G.2 Position and Direction: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.G.2"

BANK = {
    # G4_Lines_of_symmetry (W25) codes: 4.G.A.3
    #   youdo: Draw the line of symmetry. 1 vertical line from the top vertex.
    #   youdo: Is the dashed line a line of symmetry? Circle Yes or No. Yes No Yes
    #   exit: Draw all the lines of symmetry. Write how many. lines 1
    #   exit: Is the dashed line a line of symmetry? Circle Yes or No. Yes No No
    "Lines of symmetry": [
        Q("4.G.A.3", "Is the dashed line a line of symmetry? Circle.", svg=sym_pic([(110, 20), (190, 170), (30, 170)], ((110, 5), (110, 185))), work=ch("Yes", "No", right=0), wrong=[("No", "did not fold it in the mind")]),
        Q("4.G.A.3", "Is the dashed line a line of symmetry? Circle.", svg=sym_pic([(20, 30), (250, 30), (250, 140), (20, 140)], ((15, 25), (255, 145))), work=ch("Yes", "No", right=1), wrong=[("Yes", "thought a diagonal folds a rectangle onto itself")]),
        Q("4.G.A.3", "How many lines of symmetry does a square have?", work=frame(B(4), " lines"), wrong=[("2", "missed the diagonals")]),
        Q("4.G.A.3", "How many lines of symmetry does a rectangle have?", work=frame(B(2), " lines"), wrong=[("4", "counted the diagonals")]),
        Q("4.G.A.3", "How many lines of symmetry does this shape have?", svg=poly_lab(reg_pts(6), [""] * 6), work=frame(B(6), " lines"), wrong=[("3", "counted only the lines through corners")]),
        Q("4.G.A.3", "How many lines of symmetry does this shape have?", svg=poly_lab(reg_pts(3), [""] * 3), work=frame(B(3), " lines"), wrong=[("1", "found the up-down line only")]),
    ],
}
