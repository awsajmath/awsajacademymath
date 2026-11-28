"""G4.MD.4 Volume: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.MD.4"

BANK = {
    # G4_Estimate_capacity (W32) codes: 3.MD.A.2
    #   youdo: The bottle is half full. 300 mL is inside. Estimate the capacity. about mL 600 mL
    #   youdo: Read the jug. The jug holds 1,000 mL when full. Volume: mL Capacity: mL 600 mL; 1,000 mL
    #   exit: A 500 mL carton fills a glass to half full. Estimate the capacity of the glass. about mL 1,000 mL (1 L)
    #   exit: A bottle is a quarter full with 150 mL inside. Estimate its capacity. about mL 600 mL
    "Estimate capacity": [
        Q("3.MD.A.2", "Estimate the capacity. The jug is half full with 400 mL.", work=frame("about ", B(800), " mL"), accept=["800 mL"], wrong=[("400", "gave the amount inside")]),
        Q("3.MD.A.2", "Estimate the capacity. The bottle is half full with 250 mL.", work=frame("about ", B(500), " mL"), accept=["500 mL"], wrong=[("250", "gave the amount inside")]),
        Q("3.MD.A.2", "Circle the better estimate for a bucket.", work=ch("10 L", "10 mL", right=0), wrong=[("10 mL", "mixed up liters and milliliters")]),
        Q("3.MD.A.2", "Circle the better estimate for a spoon.", work=ch("5 mL", "5 L", right=0), wrong=[("5 L", "mixed up liters and milliliters")]),
        Q("3.MD.A.2", "Find the volume. The jug holds 1,000 mL and is a quarter full.", work=frame(B(250), " mL"), accept=["250 mL"], wrong=[("500", "found half")]),
        Q("3.MD.A.2", "Find the volume. The jug holds 2,000 mL and is half full.", work=frame(B("1,000"), " mL"), accept=["1,000 mL", "1000 mL"], wrong=[("500", "found a quarter")]),
    ],
}
