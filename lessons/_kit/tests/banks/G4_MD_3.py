"""G4.MD.3 Converting Units: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.MD.3"

BANK = {
    # G4_Line_plots_with_fractions (W28) codes: 4.MD.B.4
    #   youdo: Find how many shells are 5/8 inch long. shells 3 shells
    #   youdo: Show the data on the line plot. 1/2: 1 X · 1: 3 X · 1 1/2: 1 X · 2: 1 X
    #   exit: Show the data on the line plot. 1/8: 1 X · 4/8: 2 X · 6/8: 1 X
    #   exit: Find the difference between the longest and the shortest. 6/8 − 2/8 = 4/8 inch
    "Line plots with fractions": [
        Q("4.MD.B.4", "How many shells are " + frac(1, 2) + " inch long?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [2, 4, 1, 3]), work=frame(B(4), " shells"), wide=True, wrong=[("2", "read the wrong column")]),
        Q("4.MD.B.4", "How many shells are " + frac(3, 4) + " inch long?", svg=lineplot(["1/4", "1/2", "3/4", "1"], [3, 1, 4, 2]), work=frame(B(4), " shells"), wide=True, wrong=[("1", "read the wrong column")]),
    ],
    # G4_Kilograms_and_kilometres (W29) codes: 4.MD.A.1
    #   youdo: Convert. 6 kg = g 6,000 g
    #   youdo: Convert. 4,000 m = km 4 km
    #   exit: Convert. 5 kg = g 5,000 g
    #   exit: Convert. 3,000 m = km 3 km
    "Kilograms and kilometres": [
        Q("4.MD.A.1", "Convert.", work=big("5 kg = ", B("5,000"), " g"), accept=["5,000 g"], wrong=[("500", "used 100 g in a kilogram")]),
        Q("4.MD.A.1", "Convert.", work=big("9 kg = ", B("9,000"), " g"), accept=["9,000 g"], wrong=[("900", "used 100 g in a kilogram")]),
    ],
    # G4_Millimetres_and_millilitres (W29) codes: 4.MD.A.1
    #   youdo: Convert. 8 L = mL 8,000 mL
    #   youdo: Convert. 3,000 mm = m 3 m
    #   exit: Convert. 15 L = mL 15,000 mL
    #   exit: Convert. 47,500 mm = m 47.5 m
    "Millimetres and millilitres": [
        Q("4.MD.A.1", "Convert.", work=big("6 L = ", B("6,000"), " mL"), accept=["6,000 mL"], wrong=[("600", "used 100 mL in a liter")]),
        Q("4.MD.A.1", "Convert.", work=big("4 L = ", B("4,000"), " mL"), accept=["4,000 mL"], wrong=[("400", "used 100 mL in a liter")]),
    ],
    # G4_Convert_units_of_length (W30) codes: 4.MD.A.1, 5.MD.A.1
    #   youdo: Convert. 9 cm = mm 90 mm
    #   youdo: Convert. 7 m = cm 700 cm
    #   exit: Convert. 16.5 m = cm 1,650 cm
    #   exit: Convert. 52,000 mm = m 52 m
    "Convert units of length": [
        Q("4.MD.A.1", "Convert.", work=big("8 m = ", B("800"), " cm"), accept=["800 cm"], wrong=[("80", "used 10 cm in a meter")]),
        Q("4.MD.A.1", "Convert.", work=big("5 m = ", B("500"), " cm"), accept=["500 cm"], wrong=[("50", "used 10 cm in a meter")]),
    ],
    # G4_Convert_units_of_time (W30) codes: 4.MD.A.1
    #   youdo: Convert 2 days to hours. 2 days = hours 48 (2 × 24).
    #   youdo: Convert 4 weeks to days. 4 weeks = days 28 (4 × 7).
    #   exit: Convert 7 minutes to seconds. 7 minutes = seconds 420
    #   exit: Convert 45 days to weeks and days. 45 days = weeks and days 6 weeks and 3 days
    "Convert units of time": [
        Q("4.MD.A.1", "Convert.", work=big("3 days = ", B("72"), " hours"), accept=["72 hours"], wrong=[("36", "used 12 hours in a day")]),
        Q("4.MD.A.1", "Convert.", work=big("5 days = ", B("120"), " hours"), accept=["120 hours"], wrong=[("60", "used 12 hours in a day")]),
    ],
    # G4_Customary_capacity (W30) codes: 4.MD.A.1
    #   youdo: Find how many pints are in 1 quart. 2 pints
    #   youdo: Convert 4 pints to cups. 8 cups
    #   exit: Convert 6 quarts to pints. 12 pints
    #   exit: Complete the table. 2 gallons = 8 quarts; 3 gallons = 12 quarts
    "Customary capacity: cups, pints, quarts and gallons": [
        Q("4.MD.A.1", "Convert.", work=big("3 quarts = ", B("6"), " pints"), accept=["6 pints"], wrong=[("12", "used 4 pints in a quart")]),
        Q("4.MD.A.1", "Convert.", work=big("5 quarts = ", B("10"), " pints"), accept=["10 pints"], wrong=[("20", "used 4 pints in a quart")]),
    ],
    # G4_Customary_length_and_weight (W31) codes: 4.MD.A.1
    #   youdo: Complete the table. 24
    #   youdo: Convert yards to feet. [picture] 6
    #   exit: Circle the best estimate for the height of a classroom door. a) 7 inches b) 7 feet c) 7 yards d) 7 miles b) 7 
    #   exit: Find the best estimate for the mass of a laptop. Circle 1. a) 4 ounces b) 4 pounds c) 4 grams d) 4 tons b) 4 p
    "Customary length and weight - inches, feet, yards, ounces and pounds": [
        Q("4.MD.A.1", "Convert.", work=big("4 feet = ", B("48"), " inches"), accept=["48 inches"], wrong=[("40", "used 10 inches in a foot")]),
        Q("4.MD.A.1", "Convert.", work=big("3 feet = ", B("36"), " inches"), accept=["36 inches"], wrong=[("30", "used 10 inches in a foot")]),
    ],
    # G4_Convert_between_metric_and_imperial_units (W31) codes: 4.MD.A.1, 4.MD.A.2
    #   youdo: 1 inch ≈ 2.5 cm. Convert. 2 inches is about cm 5 cm
    #   youdo: Use the fact: 1 kg ≈ 2.2 lb. Convert. 5 kg is about lb 11 lb
    #   exit: 1 inch ≈ 2.5 cm. Convert. 8 inches is about cm 20 cm
    #   exit: 1 kg ≈ 2.2 lb. Convert. 2 kg is about lb 4.4 lb
    "Convert between metric and imperial units": [
        Q("4.MD.A.1", "Use 1 inch ≈ 2.5 cm. Convert.", work=frame("4 inches is about ", B(10), " cm"), accept=["10 cm"], wrong=[("8", "used 2 cm")]),
        Q("4.MD.A.1", "Use 1 inch ≈ 2.5 cm. Convert.", work=frame("6 inches is about ", B(15), " cm"), accept=["15 cm"], wrong=[("12", "used 2 cm")]),
    ],
    # G4_Measurement_word_problems (W31) codes: 4.MD.A.2
    #   youdo: A bus goes 25 km to the museum. Then it goes 25 km back. Find the total distance. km 50 km
    #   youdo: 1 apple has a mass of 150 g. Find the mass of 4 apples. g 600 g
    #   exit: A jug has 1 L of juice. Sara pours 3 cups. Each cup is 200 mL. Find the juice left. mL 400 mL (3 × 200 = 600, 
    #   exit: School starts at 7:15 a.m. Fatima comes 20 minutes early. Find the time Fatima comes. a.m. 6:55 a.m.
    "Measurement word problems: distance, time, mass, money and capacity": [
        Q("4.MD.A.2", "Find the total distance.", work=frame("A car goes 35 km. Then it goes 48 km.") + frame(B(83), " km"), accept=["83 km"], wrong=[("13", "subtracted")]),
        Q("4.MD.A.2", "Find the total distance.", work=frame("A bus goes 46 km. Then it goes 29 km.") + frame(B(75), " km"), accept=["75 km"], wrong=[("17", "subtracted")]),
    ],
    # G4_Calculate_with_timetables (W31) codes: 4.MD.A.2
    #   youdo: Find the duration from 10:45 to 11:10. The duration is minutes. 15 + 10 = 25 minutes
    #   youdo: Use the metro timetable. Find when Train 2 gets to the Museum. Train 2 gets to the Museum at . 10:48
    #   exit: A train leaves at 10:48. It arrives at 12:05. Find how long the journey is. The journey is h min. 1 h 17 min
    #   exit: Use the bus timetable. It is 08:20 at the Souq. Find the time of the next bus. The next bus is at . 08:23 (Bus
    "Calculate with timetables": [
        Q("4.MD.A.2", "Find the time from 9:35 to 10:10.", work=frame(B(35), " minutes"), accept=["35 minutes", "35 min"], wrong=[("75", "subtracted 935 from 1010")]),
        Q("4.MD.A.2", "Find the time from 2:45 to 3:30.", work=frame(B(45), " minutes"), accept=["45 minutes", "45 min"], wrong=[("85", "subtracted 245 from 330")]),
    ],
}
