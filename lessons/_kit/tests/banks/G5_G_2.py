"""G5.G.2 Position and Direction: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.G.2"

BANK = {
    # G5_The_first_quadrant (W13) codes: 5.G.A.1, 5.G.A.2
    #   youdo: Write the coordinates of A and B. A ( , ) B ( , ) A (4, 7) · B (8, 2)
    #   youdo: Plot and label P (3, 8), Q (6, 2) and R (5, 5). P: across 3, up 8. Q: across 6, up 2. R: across 5, up 5.
    #   exit: Write the coordinates of a point 3 across and 5 up. ( , ) (3, 5)
    #   exit: A point is on the y-axis, 6 up. Write its coordinates. ( , ) (0, 6)
    "The first quadrant": [
        Q("5.G.A.1", "Write the coordinates of A.", svg=coord_grid({"A": (3, 5)}), work=big("A (", B(3), ", ", B(5), ")"), accept=["(3, 5)", "(3,5)"], wrong=[("(5, 3)", "read up before across")]),
        Q("5.G.A.1", "Write the coordinates of A.", svg=coord_grid({"A": (6, 2)}), work=big("A (", B(6), ", ", B(2), ")"), accept=["(6, 2)", "(6,2)"], wrong=[("(2, 6)", "read up before across")]),
        Q("5.G.A.1", "Write the coordinates of B.", svg=coord_grid({"B": (7, 4)}), work=big("B (", B(7), ", ", B(4), ")"), accept=["(7, 4)", "(7,4)"], wrong=[("(4, 7)", "read up before across")]),
        Q("5.G.A.1", "Write the coordinates of B.", svg=coord_grid({"B": (2, 7)}), work=big("B (", B(2), ", ", B(7), ")"), accept=["(2, 7)", "(2,7)"], wrong=[("(7, 2)", "read up before across")]),
        Q("5.G.A.1", "Circle the point at (4, 1).", svg=coord_grid({"A": (1, 4), "B": (4, 1), "C": (4, 4)}), work=ch("A", "B", "C", right=1), wrong=[("A", "went up before across")]),
        Q("5.G.A.1", "Circle the point at (2, 5).", svg=coord_grid({"A": (5, 2), "B": (2, 2), "C": (2, 5)}), work=ch("A", "B", "C", right=2), wrong=[("A", "went up before across")]),
    ],
}
