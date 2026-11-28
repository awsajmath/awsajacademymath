"""G3.MD.2 Length and Perimeter: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.MD.2"

BANK = {
    # G3_Partition_shapes_into_equal_areas (W07) codes: 3.G.A.2
    #   youdo: What fraction of the area is the shaded part? [picture] 6 equal parts. The shaded part is 1/6 of the area.
    #   youdo: What fraction of the area is the shaded part? [picture] 8 equal parts. The shaded part is 1/8 of the area.
    #   exit: A rectangle is split into 3 equal parts. What fraction of the area is each part? [picture] 1 third
    #   exit: Count the squares in each part. Are the 3 parts equal? equal not equal Equal: 3 squares in each part (each par
    "Partition shapes into equal areas": [
        Q("3.G.A.2", "What fraction of the area is each part?", svg=fbar(4, 1), work=frame(FB(1, 4)), wrong=[("1/3", "counted the white parts")]),
        Q("3.G.A.2", "What fraction of the area is each part?", svg=fbar(3, 1), work=frame(FB(1, 3)), wrong=[("1/2", "counted the white parts")]),
    ],
    # G3_Area_as_multiplication (W20) codes: 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B
    #   youdo: Find the area. rows of squares × = square units 2 rows of 5. 2 × 5 = 10 square units.
    #   youdo: Find the area. × = square cm 3 × 4 = 12 square cm
    #   exit: Find the area. Area = square units 30 square units (5 × 6)
    #   exit: A rug is 9 feet wide and 8 feet long. Find its area. Area = square feet 9 × 8 = 72 square feet
    "Area as multiplication": [
        Q("3.MD.C.7.b", "Find the area.", svg=rect_lab(6, 4, "6 cm", "4 cm"), work=frame(B(6), " × ", B(4), " = ", B(24), " square cm"), wrong=[("20", "found the perimeter")]),
        Q("3.MD.C.7.b", "Find the area.", svg=rect_lab(7, 5, "7 cm", "5 cm"), work=frame(B(7), " × ", B(5), " = ", B(35), " square cm"), wrong=[("24", "found the perimeter")]),
    ],
    # G3_Distributive_and_additive_area (W20) codes: 3.MD.C.7, 3.MD.C.7.C, 3.MD.C.7.D
    #   youdo: Find the area of each part. Add. A + B = A = 12. B = 6. 12 + 6 = 18 square units.
    #   youdo: Find the area of the L shape. A + B = A = 8. B = 4. 8 + 4 = 12 square units.
    #   exit: Find the area of each part. Add. A = 20. B = 12. 20 + 12 = 32 square units.
    #   exit: Find the area of the L shape. A = 6 × 2 = 12. B = 4 × 3 = 12. 12 + 12 = 24 square cm.
    "Distributive and additive area": [
        Q("3.MD.C.7.d", "Find the area. Split the shape into 2 rectangles.", svg=rows_shape(5, 5, 3, 3), work=frame(B(16), " square units"), accept=["16 square units", "16 sq units"], wrong=[("20", "counted a full rectangle")]),
        Q("3.MD.C.7.d", "Find the area. Split the shape into 2 rectangles.", svg=rows_shape(6, 6, 6, 3, 3), work=frame(B(24), " square units"), accept=["24 square units", "24 sq units"], wrong=[("30", "counted a full rectangle")]),
    ],
    # G3_Perimeter_on_a_grid (W20) codes: 3.MD.D.8
    #   youdo: Each square is 1 cm. Find the perimeter. Perimeter = cm 3 + 3 + 3 + 3 = 12 cm
    #   youdo: Each square is 1 cm. Find the perimeter. + + + = cm 6 + 2 + 6 + 2 = 16 cm
    #   exit: Each square is 1 cm. Find the perimeter. Perimeter = cm 7 + 2 + 7 + 2 = 18 cm
    #   exit: Each square is 1 cm. Find the perimeter of the shape. Perimeter = cm 14 cm
    "Perimeter on a grid": [
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=grid_rect(5, 2, shade=False), work=frame(B(14), " cm"), accept=["14 cm", "14 centimeters"], wrong=[("10", "found the area"), ("7", "added 2 sides")]),
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=grid_rect(3, 2, shade=False), work=frame(B(10), " cm"), accept=["10 cm", "10 centimeters"], wrong=[("6", "found the area"), ("5", "added 2 sides")]),
    ],
    # G3_Perimeter_of_a_rectangle (W21) codes: 3.MD.D.8
    #   youdo: Find the perimeter. 6 + 2 + 6 + 2 = cm 16 cm
    #   youdo: Find the perimeter. 2 × 9 + 2 × 4 = cm 26 cm
    #   exit: Find the perimeter. The perimeter is cm. 22 cm
    #   exit: The perimeter is 30 cm. Find the width. The width is cm. 4 cm
    "Perimeter of a rectangle": [
        Q("3.MD.D.8", "Find the perimeter.", svg=rect_lab(9, 5, "9 cm", "5 cm"), work=frame(B(28), " cm"), accept=["28 cm", "28 centimeters"], wrong=[("14", "added 2 sides"), ("45", "found the area")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=rect_lab(12, 4, "12 cm", "4 cm"), work=frame(B(32), " cm"), accept=["32 cm", "32 centimeters"], wrong=[("16", "added 2 sides"), ("48", "found the area")]),
    ],
    # G3_Perimeter_of_rectilinear_shapes (W21) codes: 3.MD.D.8
    #   youdo: Find the perimeter. 1 square = 1 cm. The perimeter is cm. 14 cm
    #   youdo: Find the perimeter. The perimeter is cm. 18 cm
    #   exit: Find the perimeter. The perimeter is cm. 24 cm (6 sides)
    #   exit: Look at the shape in problem 1. Tiny adds 5 of its sides. Tiny says: “That is the perimeter.” Circle True or F
    "Perimeter of rectilinear shapes": [
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(4, 4, 2, 2), work=frame(B(16), " cm"), accept=["16 cm", "16 centimeters"], wrong=[("12", "found the area")]),
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(5, 5, 2, 2), work=frame(B(18), " cm"), accept=["18 cm", "18 centimeters"], wrong=[("14", "found the area")]),
    ],
    # G3_Find_missing_lengths_in_rectilinear_shapes (W21) codes: 3.MD.D.8
    #   youdo: Find the missing side. 3 + 5 = cm 8 cm
    #   youdo: Find the missing side. cm 4 cm
    #   exit: Find the missing side. cm 2 cm (6 − 4)
    #   exit: Find the missing side. cm 7 cm (4 + 3)
    "Find missing lengths in rectilinear shapes": [
        Q("3.MD.D.8", "Find the missing side.", svg=poly_lab([(0, 0), (336, 0), (336, 126), (210, 126), (210, 252), (0, 252)], ["8 cm", "3 cm", "?", "3 cm", "5 cm", "6 cm"]), work=frame("? = ", B(3), " cm"), accept=["3 cm", "3 centimeters"], wrong=[("13", "added 8 + 5")]),
        Q("3.MD.D.8", "Find the missing side.", svg=poly_lab([(0, 0), (378, 0), (378, 84), (168, 84), (168, 294), (0, 294)], ["9 cm", "2 cm", "5 cm", "5 cm", "4 cm", "?"]), work=frame("? = ", B(7), " cm"), accept=["7 cm", "7 centimeters"], wrong=[("3", "subtracted 5 − 2")]),
    ],
    # G3_Calculate_the_perimeter_of_rectilinear_shapes (W21) codes: 3.MD.D.8
    #   youdo: Find the perimeter. Perimeter = cm 20 cm
    #   youdo: All sides are 5 cm. Find the perimeter. Perimeter = cm 20 cm
    #   exit: Find the perimeter. Perimeter = cm 38 cm (missing side 4 cm)
    #   exit: A rectangle is 7 cm long and 5 cm wide. Find the perimeter. Perimeter = cm 24 cm
    "Calculate the perimeter of rectilinear shapes": [
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (294, 0), (294, 126), (126, 126), (126, 252), (0, 252)], ["7 cm", "3 cm", "4 cm", "3 cm", "3 cm", "6 cm"]), work=frame(B(26), " cm"), accept=["26 cm", "26 centimeters"], wrong=[("20", "missed the 2 inside sides")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (252, 0), (252, 210), (126, 210), (126, 84), (0, 84)], ["6 cm", "5 cm", "3 cm", "3 cm", "3 cm", "2 cm"]), work=frame(B(22), " cm"), accept=["22 cm", "22 centimeters"], wrong=[("18", "missed the 2 inside sides")]),
    ],
    # G3_Perimeter_of_regular_polygons (W21) codes: 3.MD.D.8
    #   youdo: Find the perimeter of the regular triangle. 7 + 7 + 7 = cm 21 cm
    #   youdo: Find the perimeter of the square. 4 × 9 = cm 36 cm
    #   exit: An octagon has 8 equal sides. Each side is 4 inches. What is the perimeter? The perimeter is inches. 32 inches
    #   exit: A regular hexagon has a perimeter of 30 cm. Find the length of 1 side. 1 side is cm. 5 cm
    "Perimeter of regular polygons": [
        Q("3.MD.D.8", "Find the perimeter of a regular hexagon with 4 cm sides.", work=frame(B(24), " cm"), accept=["24 cm", "24 centimeters"], wrong=[("16", "used 4 sides")]),
        Q("3.MD.D.8", "Find the perimeter of a regular pentagon with 6 cm sides.", work=frame(B(30), " cm"), accept=["30 cm", "30 centimeters"], wrong=[("24", "used 4 sides")]),
    ],
    # G3_Perimeter_of_polygons (W22) codes: 3.MD.D.8
    #   youdo: Find the perimeter of the triangle. Perimeter = cm 5 + 7 + 7 = 19 cm
    #   youdo: This is a regular pentagon. Each side is 9 cm. Circle the perimeter. a) 9 cm b) 36 cm c) 45 cm d) 54 cm c) 45 
    #   exit: Find the perimeter of the triangle. Perimeter = cm 6 + 8 + 8 = 22 cm
    #   exit: A rectangle has a perimeter of 26 cm. The length is 8 cm. Find the width. Width = cm 8 + 8 = 16; 26 − 16 = 10;
    "Perimeter of polygons": [
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 294), (126, 0), (420, 294)], ["6 cm", "9 cm", "10 cm"]), work=frame(B(25), " cm"), accept=["25 cm", "25 centimeters"], wrong=[("15", "missed a side")]),
        Q("3.MD.D.8", "Find the perimeter.", svg=poly_lab([(0, 0), (294, 0), (378, 210), (0, 210)], ["4 cm", "7 cm", "5 cm", "8 cm"]), work=frame(B(24), " cm"), accept=["24 cm", "24 centimeters"], wrong=[("16", "missed a side")]),
    ],
    # G3_Measure_and_estimate_mass_and_liquid_volume (W22) codes: 3.MD.A.2
    #   youdo: Read the mass. g 200 g
    #   youdo: Read the liquid volume. mL 800 mL
    #   exit: Read the mass. g 450 g
    #   exit: Circle the better estimate for the mass of a melon. 2 g 2 kg 2 kg
    "Measure and estimate mass and liquid volume (g, kg, ml, l)": [
        Q("3.MD.A.2", "Circle the better estimate for the mass of an apple.", work=ch("200 g", "200 kg", right=0), wrong=[("200 kg", "mixed up grams and kilograms")]),
        Q("3.MD.A.2", "Circle the better estimate for a cup of water.", work=ch("250 ml", "250 l", right=0), wrong=[("250 l", "mixed up milliliters and liters")]),
    ],
    # G3_Measure_to_the_half_and_quarter_inch (W27) codes: 3.MD.B.4
    #   youdo: Measure the pencil to the nearest half inch. inches 4 1/2 inches
    #   youdo: Measure the pencil to the nearest quarter inch. inches 2 1/2 inches (2 2/4)
    #   exit: Measure the pencil to the nearest half inch. inches 5 1/2 inches
    #   exit: Measure the crayon to the nearest quarter inch. inches 1 3/4 inches
    "Measure to the half and quarter inch": [
        Q("3.MD.B.4", "Write the length at the arrow.", svg=fline(4, 3, arrow=9), work=frame(FB(1, 4, whole=2), " inches"), wide=True, accept=["2 1/4 inches"], wrong=[("2 3/4", "counted from the wrong end")]),
        Q("3.MD.B.4", "Write the length at the arrow.", svg=fline(2, 4, arrow=7), work=frame(FB(1, 2, whole=3), " inches"), wide=True, accept=["3 1/2 inches"], wrong=[("7", "counted the half steps as inches")]),
    ],
    # G3_Build_a_line_plot_from_inch_measurements (W28) codes: 3.MD.B.4
    #   youdo: Find how many crayons are 3 inches long. crayons 4 crayons
    #   youdo: Measure the ribbon to the nearest half inch. inches 3 1/2 inches
    #   exit: Show the data on the line plot. 2: 1 X · 2 and 1 half: 2 X · 3: 1 X
    #   exit: Find how many sticks are 1 3/4 inches long. sticks 2 sticks
    "Build a line plot from inch measurements": [
        Q("3.MD.B.4", "How many sticks are 3 inches long?", svg=lineplot(["1", "1 1/2", "2", "2 1/2", "3"], [2, 3, 1, 2, 4]), work=frame(B(4), " sticks"), wide=True, wrong=[("2", "read the wrong column")]),
        Q("3.MD.B.4", "How many ribbons are 2 inches long?", svg=lineplot(["1", "1 1/2", "2", "2 1/2", "3"], [1, 4, 3, 2, 1]), work=frame(B(3), " ribbons"), wide=True, wrong=[("4", "read the wrong column")]),
    ],
}
