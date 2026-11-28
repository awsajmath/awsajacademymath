"""G3.G.1 Shape: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.G.1"
import math
def reg(n, r=80, cx=100, cy=95):
    return [(round(cx + r * math.sin(2 * math.pi * i / n)), round(cy - r * math.cos(2 * math.pi * i / n))) for i in range(n)]
SH = lambda pts, labs=None: poly_lab(pts, labs or [""] * len(pts))
HALF = '<svg viewBox="0 0 220 130" width="220" height="130" xmlns="http://www.w3.org/2000/svg"><path d="M20,110 A90,90 0 0 1 200,110 Z" fill="#e8f1e4" stroke="#222" stroke-width="3"/></svg>'

BANK = {
    # G3_Polygons (W28) codes: 3.G.A.1
    #   youdo: Count the sides. Write the name. It is a . pentagon
    #   youdo: Is this shape a polygon? Circle. Yes No No. It has a curved side.
    #   exit: This polygon has 8 straight sides. Write the name. It is an . Its sides are equal different octagon; equal
    #   exit: A regular pentagon has sides of 5 cm. Find the perimeter. cm 25
    "Polygons": [
        Q("3.G.A.1", "Write the name of the shape.", svg=SH(reg(6)), work=frame(BW("hexagon")), wrong=[("pentagon", "counted 5 sides")]),
        Q("3.G.A.1", "Write the name of the shape.", svg=SH(reg(5)), work=frame(BW("pentagon")), wrong=[("hexagon", "counted 6 sides")]),
        Q("3.G.A.1", "How many sides does an octagon have?", work=frame(B(8), " sides"), wrong=[("6", "mixed up octagon and hexagon")]),
        Q("3.G.A.1", "How many sides does a pentagon have?", work=frame(B(5), " sides"), wrong=[("6", "mixed up pentagon and hexagon")]),
        Q("3.G.A.1", "Is this shape a polygon? Circle.", svg=HALF, work=ch("Yes", "No", right=1), wrong=[("Yes", "did not see the curved side")]),
        Q("3.G.A.1", "Is this shape a polygon? Circle.", svg=SH([(10, 140), (60, 10), (190, 40), (170, 150)]), work=ch("Yes", "No", right=0), wrong=[("No", "thought a polygon must be regular")]),
    ],
    # G3_Triangles (W29) codes: 3.G.A.1
    #   youdo: Circle all the triangles. , , A, C, E
    #   youdo: Name the triangle. It is equilateral
    #   exit: A triangle has sides of 7 cm, 4 cm and 5 cm. What type is it? a) equilateral b) isosceles c) scalene c) scalen
    #   exit: True or false? A shape with 3 sides and one curved side is a triangle. True False False. Sides must be straigh
    "Triangles": [
        Q("3.G.A.1", "Circle the name of the triangle.", svg=SH(reg(3, r=90, cy=110), ["5 cm", "5 cm", "5 cm"]), work=ch("equilateral", "isosceles", "scalene", right=0), wrong=[("isosceles", "mixed up the names")]),
        Q("3.G.A.1", "Circle the name of the triangle.", svg=SH([(100, 10), (170, 190), (30, 190)], ["6 cm", "4 cm", "6 cm"]), work=ch("equilateral", "isosceles", "scalene", right=1), wrong=[("equilateral", "did not check every side")]),
        Q("3.G.A.1", "Circle the type: sides of 3 cm, 5 cm and 6 cm.", work=ch("equilateral", "isosceles", "scalene", right=2), wrong=[("isosceles", "mixed up the names")]),
        Q("3.G.A.1", "Circle the type: sides of 7 cm, 7 cm and 7 cm.", work=ch("equilateral", "isosceles", "scalene", right=0), wrong=[("scalene", "mixed up the names")]),
        Q("3.G.A.1", "Circle the type: sides of 8 cm, 8 cm and 5 cm.", work=ch("equilateral", "isosceles", "scalene", right=1), wrong=[("scalene", "mixed up the names")]),
        Q("3.G.A.1", "Circle the type: sides of 4 cm, 9 cm and 7 cm.", work=ch("equilateral", "isosceles", "scalene", right=2), wrong=[("isosceles", "mixed up the names")]),
    ],
    # G3_Quadrilaterals (W29) codes: 3.G.A.1, 5.G.B.3
    #   youdo: Circle the name of the shape. square rectangle rhombus square
    #   youdo: Circle the name of the shape. rhombus parallelogram trapezoid parallelogram
    #   exit: Circle all the rectangles, rhombuses and squares. A and C
    #   exit: A shape has 4 equal sides and no right angles. Circle the name. a) square b) rhombus c) rectangle b) rhombus
    "Quadrilaterals": [
        Q("3.G.A.1", "Circle the name of the shape.", svg=SH([(100, 10), (180, 100), (100, 190), (20, 100)]), work=ch("square", "rhombus", "trapezoid", right=1), wrong=[("square", "did not check the angles")]),
        Q("3.G.A.1", "Circle the name of the shape.", svg=SH([(60, 20), (160, 20), (210, 140), (10, 140)]), work=ch("rectangle", "parallelogram", "trapezoid", right=2), wrong=[("parallelogram", "did not check both pairs of sides")]),
        Q("3.G.A.1", "Circle the name: 4 right angles, 2 long and 2 short sides.", work=ch("square", "rectangle", "rhombus", right=1), wrong=[("square", "missed long and short")]),
        Q("3.G.A.1", "Circle the name: 4 equal sides and 4 right angles.", work=ch("square", "rectangle", "rhombus", right=0), wrong=[("rhombus", "missed the right angles")]),
    ],
}
