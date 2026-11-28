"""G1.MD.2 Length and Height: unit test bank. 3 lessons a track: 2 items each (lengths in cubes, 1.MD.A.1-2)."""
from tests.items import Q, B, BS, BW, ch, frame, big
from tests.k2pics import *

UNIT = "G1.MD.2"

BANK = {
    "Measure length with cubes": [
        Q("1.MD.A.2", "How many cubes long is the ribbon?", svg=measured(7), work=frame(B(7), " cubes"), wrong=[("6", "missed the last cube")]),
        Q("1.MD.A.2", "How many cubes long is the ribbon?", svg=measured(4, col=GRN), work=frame(B(4), " cubes"), wrong=[("5", "counted a gap as a cube")]),
    ],
    "Compare lengths and heights": [
        Q("1.MD.A.1", "Write &lt;, &gt; or =.", svg=bars([9, 6]), work=big("A ", BS("&gt;"), " B"), wrong=[("&lt;", "mixed up the signs")]),
        Q("1.MD.A.1", "Circle the shortest ribbon.", svg=bars([7, 4, 9]), work=ch("A", "B", "C", right=1), wrong=[("C", "chose the longest")]),
    ],
    "Order lengths and heights": [
        Q("1.MD.A.1", "Order from shortest to longest. Write the letters.", svg=bars([5, 8, 3]), work=big(BW("C", 2), ", ", BW("A", 2), ", ", BW("B", 2)),
          wrong=[("B, A, C", "ordered longest first")]),
        Q("1.MD.A.1", "Order from tallest to shortest. Write the letters.", svg=towers([4, 7, 5]), work=big(BW("B", 2), ", ", BW("C", 2), ", ", BW("A", 2)),
          wrong=[("A, C, B", "ordered shortest first")]),
    ],
}
