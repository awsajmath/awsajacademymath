"""G2.MD.1 Length and Perimeter: unit test bank. Tracks have 14-15 lessons: 1 item per lesson."""
from tests.items import Q, B, BS, ch, frame, big, nline
from tests.k2pics import ruler, line_plot, table
import svg as SV

UNIT = "G2.MD.1"

BANK = {
    "Add and subtract within 100 on a number line (jumps of tens and ones)": [
        Q("2.MD.B.6", "Use the number line. Find 34 + 23.", svg=nline(30, 60, 1, labels=[30, 40, 50, 60], fs=22), work=frame("34 + 23 = ", B(57)), wide=True,
          wrong=[("47", "jumped 1 ten, not 2")]),
    ],
    "Measure in meters and centimeters": [
        Q("2.MD.A.1", "Find the length of the ribbon.", svg=ruler(7), work=frame(B(7), " cm"), wide=True, wrong=[("8", "started counting at 1")]),
    ],
    "Measure in millimeters": [
        Q("2.MD.A.1", "Fill in.", work=big("3 cm = ", B(30), " mm"), wrong=[("300", "used 100 mm in 1 cm")]),
    ],
    "Measure in centimeters and millimeters": [
        Q("2.MD.A.1", "Find the length of the straw.", svg=ruler(4.6, minor=True, unit=60, label_to=6), work=frame(B(4), " cm and ", B(6), " mm"), wide=True,
          wrong=[("5 cm", "rounded the length")]),
    ],
    "Meters, centimeters and millimeters": [
        Q("2.MD.A.1", "Write &lt;, &gt; or =.", work=big("80 cm ", BS("&lt;"), " 1 m"), wrong=[("&gt;", "compared 80 and 1")]),
    ],
    "Compare lengths": [
        Q("2.MD.A.4", "Write &lt;, &gt; or =.", work=big("2 m ", BS("&gt;"), " 150 cm"), wrong=[("&lt;", "compared 2 and 150")]),
    ],
    "Add lengths": [
        Q("2.MD.B.5", "Find the total length.", work=big("36 cm + 45 cm = ", B(81), " cm"), wrong=[("71", "did not exchange 10 ones")]),
    ],
    "Subtract lengths": [
        Q("2.MD.B.5", "Find the difference.", work=big("92 cm − 58 cm = ", B(34), " cm"), wrong=[("46", "took the smaller digit from the bigger")]),
    ],
    "Measure and estimate in inches and feet": [
        Q("2.MD.A.3", "Circle about how tall a door is.", work=ch("7 inches", "7 feet", "7 cm", right=1), wrong=[("7 inches", "mixed up inches and feet")]),
    ],
    "Compare units: inches, feet, yards and centimeters": [
        Q("2.MD.A.2", "Circle the true sentence.", work=frame("A pencil is 6 inches long.") + ch("It is more than 6 cm.", "It is less than 6 cm.", right=0),
          wrong=[("less than 6 cm", "thinks a smaller unit gives a smaller number")]),
    ],
    "Measure lengths of a set of objects to the nearest whole unit": [
        Q("2.MD.D.9", "Find the length to the nearest inch.", svg=ruler(5.2, unit=56, label_to=7), work=frame("about ", B(5), " inches"), wide=True,
          wrong=[("6", "rounded up")]),
    ],
    "Record the measurement data in a table": [
        Q("2.MD.D.9", "Find the length of the crayon in inches.", svg=ruler(4, unit=56, label_to=6), work=frame("crayon: ", B(4), " inches"), wide=True,
          wrong=[("5", "started at 1")]),
    ],
    "Show measurement data on a line plot": [
        Q("2.MD.D.9", "How many pencils are 4 inches long?", svg=line_plot([2, 3, 3, 4, 4, 4, 5], 2, 6), work=frame(B(3), " pencils"),
          wrong=[("4", "wrote the length, not the count")]),
    ],
    "Solve 'longer by' problems using bar models": [
        Q("2.MD.B.5", "Find how much longer the blue ribbon is.", svg=SV.bar_model([38, (37, "?")], 75, unit=4, fs=22),
          work=frame("Red: 38 cm. Blue: 75 cm.") + frame(B(37), " cm longer"), wrong=[("113", "added"), ("43", "took the smaller digit from the bigger")]),
    ],
    "Solve 'shorter by' problems using bar models": [
        Q("2.MD.B.5", "Find how much shorter the string is.", svg=SV.bar_model([47, (35, "?")], 82, unit=4, fs=22),
          work=frame("Rope: 82 inches. String: 47 inches.") + frame(B(35), " inches shorter"), wrong=[("129", "added"), ("45", "took the smaller digit from the bigger")]),
    ],
}
