"""G5.MD.1 Converting Units: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G5.MD.1"

BANK = {
    # G5_Metric_measures (W20) codes: 5.MD.A.1
    #   youdo: Circle all the units of length. cm kg km mL mm L m cm, km, mm, m
    #   youdo: Circle the best unit for the length of a pencil. a) mm b) cm c) m d) km b) cm
    #   exit: Circle the best unit for the capacity of a glass. mL L g cm mL
    #   exit: Circle the best unit for the length of a soccer field. Explain why. m km m (about 100 m). A km is 1,000 m: too
    "Metric measures": [
        Q("5.MD.A.1", "Circle the best unit for the length of a car.", work=ch("mm", "cm", "m", "km", right=2), wrong=[("km", "chose a unit too big")]),
        Q("5.MD.A.1", "Circle the best unit for the distance between two cities.", work=ch("mm", "cm", "m", "km", right=3), wrong=[("m", "chose a unit too small")]),
        Q("5.MD.A.1", "Circle the unit of mass.", work=ch("cm", "kg", "mL", right=1), wrong=[("mL", "mixed up mass and capacity")]),
        Q("5.MD.A.1", "Circle the unit of capacity.", work=ch("km", "g", "L", right=2), wrong=[("g", "mixed up mass and capacity")]),
    ],
    # G5_Convert_metric_measures (W20) codes: 5.MD.A.1, 4.MD.A.1
    #   youdo: Convert. 2 km = m 7 m = cm 2,000 m. 700 cm.
    #   youdo: Convert. 5 kg = g 3 L = mL 5,000 g. 3,000 mL.
    #   exit: Convert. 4 km = m    9 m = cm 4,000 m. 900 cm.
    #   exit: Which is greater: 15 cm or 1.5 m? Show how you know. 1.5 m = cm is greater. 1.5 m = 150 cm. 1.5 m is greater.
    "Convert metric measures": [
        Q("5.MD.A.1", "Convert.", work=big("3 km = ", B("3,000"), " m"), accept=["3,000 m"], wrong=[("300", "used 100 m in a kilometer")]),
        Q("5.MD.A.1", "Convert.", work=big("6 km = ", B("6,000"), " m"), accept=["6,000 m"], wrong=[("600", "used 100 m in a kilometer")]),
        Q("5.MD.A.1", "Convert.", work=big("4,500 g = ", B("4.5"), " kg"), accept=["4.5 kg"], wrong=[("45", "divided by 100")]),
        Q("5.MD.A.1", "Convert.", work=big("2,500 mL = ", B("2.5"), " L"), accept=["2.5 L"], wrong=[("25", "divided by 100")]),
    ],
    # G5_Calculate_with_metric_measures (W20) codes: 5.MD.A.1
    #   youdo: A bag has 3 kg of rice. Ali uses 500 g. How much rice is left? Write the answer in g. g 3 kg = 3,000 g. 3,000 
    #   youdo: A jug holds 1.5 L. Huan fills 3 jugs with water. How much water is that in mL? mL 1.5 L = 1,500 mL. 3 × 1,500 
    #   exit: A parcel has a mass of 440 g. Find the mass of 3 parcels in kg. kg 3 × 440 = 1,320 g = 1.32 kg.
    #   exit: A ribbon is 296 cm long. Ali cuts off 1.75 m. How long is the piece that is left in cm? cm 1.75 m = 175 cm. 29
    "Calculate with metric measures": [
        Q("5.MD.A.1", "Find the rice left in grams.", work=frame("A bag has 2 kg of rice. 750 g is used.") + frame(B("1,250"), " g"), accept=["1,250 g", "1250 g"], wrong=[("748", "did not convert 2 kg")]),
        Q("5.MD.A.1", "Find the water left in mL.", work=frame("A jug has 3 L of water. 400 mL is poured out.") + frame(B("2,600"), " mL"), accept=["2,600 mL", "2600 mL"], wrong=[("397", "did not convert 3 L")]),
        Q("5.MD.A.1", "Find the total in mL.", work=frame("4 bottles each hold 1.5 L.") + frame(B("6,000"), " mL"), accept=["6,000 mL", "6000 mL"], wrong=[("6", "did not convert to mL")]),
        Q("5.MD.A.1", "Find the total in mL.", work=frame("3 jugs each hold 2.5 L.") + frame(B("7,500"), " mL"), accept=["7,500 mL", "7500 mL"], wrong=[("7.5", "did not convert to mL")]),
    ],
    # G5_Miles_and_kilometres (W21) codes: 5.MD.A.1
    #   youdo: Complete. 5 miles ≈ km 8
    #   youdo: Use the double number line. 20 miles ≈ km 32
    #   exit: 5 miles ≈ 8 km. Convert 20 miles to km. 20 miles ≈ km 32
    #   exit: Convert 40 km to miles. 40 km ≈ miles 25
    "Miles and kilometres": [
        Q("5.MD.A.1", "Use 5 miles ≈ 8 km. Fill in.", work=big("10 miles ≈ ", B(16), " km"), accept=["16 km"], wrong=[("13", "added 3")]),
        Q("5.MD.A.1", "Use 5 miles ≈ 8 km. Fill in.", work=big("15 miles ≈ ", B(24), " km"), accept=["24 km"], wrong=[("18", "added 3")]),
        Q("5.MD.A.1", "Use 5 miles ≈ 8 km. Fill in.", work=big("40 km ≈ ", B(25), " miles"), accept=["25 miles"], wrong=[("64", "converted the wrong way")]),
        Q("5.MD.A.1", "Use 5 miles ≈ 8 km. Fill in.", work=big("32 km ≈ ", B(20), " miles"), accept=["20 miles"], wrong=[("51", "converted the wrong way")]),
    ],
    # G5_Imperial_measures (W21) codes: 5.MD.A.1
    #   youdo: Complete. 1 foot = inches 12
    #   youdo: Complete. 1 pound = ounces 16
    #   exit: 1 foot = 12 inches. Convert 7 feet to inches. 7 feet = inches 84
    #   exit: 1 pound = 16 ounces. Convert 160 ounces to pounds. 160 ounces = pounds 10
    "Imperial measures": [
        Q("5.MD.A.1", "Convert.", work=big("2 pounds = ", B("32"), " ounces"), accept=["32 ounces"], wrong=[("20", "used 10 ounces in a pound")]),
        Q("5.MD.A.1", "Convert.", work=big("3 pounds = ", B("48"), " ounces"), accept=["48 ounces"], wrong=[("30", "used 10 ounces in a pound")]),
        Q("5.MD.A.1", "Convert.", work=big("2 yards = ", B("6"), " feet"), accept=["6 feet"], wrong=[("24", "used 12 feet in a yard")]),
        Q("5.MD.A.1", "Convert.", work=big("4 yards = ", B("12"), " feet"), accept=["12 feet"], wrong=[("48", "used 12 feet in a yard")]),
    ],
}
