"""G5.MD.2 Area, Perimeter and Volume: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.MD.2"

BANK = {
    # G5_Convert_customary_units_of_length (W21) codes: 5.MD.A.1
    #   youdo: Convert feet to inches. 2 feet = inches 24
    #   youdo: Convert yards to feet. 3 yards = feet 9
    #   exit: Convert feet to inches. 8 feet = inches 96
    #   exit: Convert feet to yards. 24 feet = yards 8
    "Convert customary units of length (inches, feet, yards, miles)": [
        Q("5.MD.A.1", "Convert.", work=big("5 feet = ", B("60"), " inches"), accept=["60 inches"], wrong=[("50", "used 10 inches in a foot")]),
        Q("5.MD.A.1", "Convert.", work=big("6 feet = ", B("72"), " inches"), accept=["72 inches"], wrong=[("60", "used 10 inches in a foot")]),
    ],
    # G5_Shapes_same_area (W21) codes: 3.MD.D.8
    #   youdo: Find the area. Each square is 1 cm². cm² 12 cm²
    #   youdo: Find the area. Each square is 1 cm². cm² 12 cm²
    #   exit: A rectangle is 7 cm by 3 cm. Find its area. cm² 21 cm²
    #   exit: Draw 2 different rectangles with an area of 12 cm². 2 of: 1 by 12, 2 by 6, 3 by 4
    "Shapes - same area": [
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(6, 6), work=frame(B(16), " cm"), accept=["16 cm"], wrong=[("12", "found the area")]),
        Q("3.MD.D.8", "Find the perimeter. Each square is 1 cm.", svg=rows_shape(4, 4, 4), work=frame(B(14), " cm"), accept=["14 cm"], wrong=[("12", "found the area")]),
    ],
    # G5_Area_and_perimeter (W22) codes: 3.MD.D.8, 4.MD.A.3
    #   youdo: Find the area and the perimeter. Area = square cm Perimeter = cm Area: 24 square cm. Perimeter: 22 cm.
    #   youdo: A square has sides of 5 m. Find the area and the perimeter. Area = square m Perimeter = m Area: 25 square m. P
    #   exit: Find the area and the perimeter. Area = square cm Perimeter = cm Area: 28 square cm. Perimeter: 22 cm.
    #   exit: Find the area and the perimeter of the rectilinear shape. Area = square cm Perimeter = cm Area: 5 × 6 = 30 and
    "Area and perimeter": [
        Q("4.MD.A.3", "Find the area and the perimeter.", svg=rect_lab(9, 2, "9 cm", "2 cm"), work=frame("Area = ", B(18), " square cm") + frame("Perimeter = ", B(22), " cm"), wrong=[("11", "added 2 sides")]),
        Q("4.MD.A.3", "Find the area and the perimeter.", svg=rect_lab(10, 3, "10 cm", "3 cm"), work=frame("Area = ", B(30), " square cm") + frame("Perimeter = ", B(26), " cm"), wrong=[("13", "added 2 sides")]),
    ],
    # G5_Area_of_a_triangle_counting_squares (W22) codes: 3.MD.C.6
    #   youdo: Count the squares. Find the area. full squares half squares Area = square cm 6 full and 4 half squares. 8 squa
    #   youdo: Count the squares. Find the area. full squares half squares Area = square cm 2 full and 4 half squares. 4 squa
    #   exit: Count the squares. Find the area. full squares half squares Area = square cm 6 full and 4 half squares. 8 squa
    #   exit: Count the squares. Find the area. full squares half squares Area = square cm 6 full and 6 half squares. 9 squa
    "Area of a triangle (counting squares)": [
        Q("3.MD.C.6", "Find the area. 2 half squares make 1 square.", work=frame("8 full squares and 4 half squares") + frame(B(10), " square cm"), accept=["10 square cm"], wrong=[("12", "counted half squares as whole")]),
        Q("3.MD.C.6", "Find the area. 2 half squares make 1 square.", work=frame("5 full squares and 6 half squares") + frame(B(8), " square cm"), accept=["8 square cm"], wrong=[("11", "counted half squares as whole")]),
    ],
    # G5_Volume_counting_cubes (W23) codes: 5.MD.C.3, 5.MD.C.4
    #   youdo: Each cube is 1 cm³. Find the volume. cm³ 8 cm³
    #   youdo: Each cube is 1 cm³. Find the volume. × = cm³ 4 × 3 = 12 cm³
    #   exit: A cuboid has 9 cubes in each layer. It has 2 layers. Find the volume. cm³ 9 × 2 = 18 cm³
    #   exit: Each cube is 1 cm³. 1 cube is hidden. Find the volume. cm³ 7 cm³
    "Volume - counting cubes": [
        Q("5.MD.C.4", "Find the volume. Each cube is 1 cubic cm.", svg=cuboid(4, 2, 2), work=frame(B(16), " cubic cm"), accept=["16 cubic cm", "16 cm³"], wrong=[("12", "counted the cubes you can see")]),
        Q("5.MD.C.4", "Find the volume. Each cube is 1 cubic cm.", svg=cuboid(3, 3, 2), work=frame(B(18), " cubic cm"), accept=["18 cubic cm", "18 cm³"], wrong=[("15", "counted the cubes you can see")]),
    ],
    # G5_Volume_of_a_cuboid (W23) codes: 5.MD.C.5, 5.MD.C.5.A, 5.MD.C.5.B
    #   youdo: Find the volume. × × = cm³ 3 × 2 × 5 = 30 cm³
    #   youdo: Find the volume. × × = cm³ 10 × 4 × 2 = 80 cm³
    #   exit: Find the volume. × × = cm³ 5 × 4 × 6 = 120 cm³
    #   exit: A classroom is 7 m tall, 8 m wide and 9 m long. Find its volume. m³ 9 × 8 × 7 = 504 m³
    "Volume of a cuboid": [
        Q("5.MD.C.5.b", "Find the volume.", work=big("6 cm × 3 cm × 2 cm = ", B(36), " cubic cm"), accept=["36 cubic cm", "36 cm³"], wrong=[("11", "added")]),
        Q("5.MD.C.5.b", "Find the volume.", work=big("4 cm × 5 cm × 3 cm = ", B(60), " cubic cm"), accept=["60 cubic cm", "60 cm³"], wrong=[("12", "added")]),
    ],
    # G5_Volume_of_composite_solids (W24) codes: 5.MD.C.5, 5.MD.C.5.C
    #   youdo: Count the cubes in A and B. Find the total. A: 8 cubes · B: 4 cubes · Total: 12 cubes
    #   youdo: Find the volume of the solid. A: 2 × 2 × 3 = 12 cm³ · B: 3 × 2 × 1 = 6 cm³ · Total: 18 cm³
    #   exit: Find the volume of the solid. A: 3 × 2 × 4 = 24 cm³ · B: 2 × 2 × 2 = 8 cm³ · Total: 32 cm³
    #   exit: Split the solid into 2 prisms. Find the volume. A: 5 × 3 × 2 = 30 cm³ · B: 3 × 3 × 2 = 18 cm³ · Total: 48 cm³
    "Volume of composite solids": [
        Q("5.MD.C.5.c", "Find the total volume.", work=frame("A is 3 cm × 2 cm × 2 cm.") + frame("B is 2 cm × 2 cm × 1 cm.") + frame(B(16), " cubic cm"), accept=["16 cubic cm", "16 cm³"], wrong=[("12", "found A only")]),
        Q("5.MD.C.5.c", "Find the total volume.", work=frame("A is 4 cm × 2 cm × 2 cm.") + frame("B is 3 cm × 1 cm × 3 cm.") + frame(B(25), " cubic cm"), accept=["25 cubic cm", "25 cm³"], wrong=[("16", "found A only")]),
    ],
    # G5_Fraction_line_plots (W25) codes: 5.MD.B.2
    #   youdo: Count the paper strips that are 1 inch long. strips 3 strips
    #   youdo: Count all the X's. Write the number of days. days 7 days
    #   exit: Count the bead strings that are ¾ inch long. strings 3 strings
    #   exit: Find the difference between the longest lace and the shortest lace. feet 1¾ − ¼ = 1½ feet
    "Fraction line plots": [
        Q("5.MD.B.2", "How many strips are " + frac(3, 4) + " inch long?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [1, 3, 4, 2]), work=frame(B(4), " strips"), wide=True, wrong=[("3", "read the wrong column")]),
        Q("5.MD.B.2", "How many strips are " + frac(1, 4) + " inch long?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [3, 2, 2, 4]), work=frame(B(3), " strips"), wide=True, wrong=[("4", "read the wrong column")]),
        Q("5.MD.B.2", "How many strips are there in all?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [1, 3, 4, 2]), work=frame(B(10), " strips"), wide=True, wrong=[("4", "counted the columns")]),
        Q("5.MD.B.2", "How many strips are there in all?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [3, 2, 2, 4]), work=frame(B(11), " strips"), wide=True, wrong=[("4", "counted the columns")]),
    ],
}
