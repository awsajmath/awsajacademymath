"""K.MD.2 Mass and Volume: unit test bank. Intervention has 3 lessons (2 items each); priority 5, normal 7 (1 each)."""
from tests.items import Q, B, BS, ch, frame, big, counters, nline, numbers_row, labeled
from tests.k2pics import *

UNIT = "K.MD.2"

BANK = {
    "Heavier and lighter": [
        Q("K.MD.A.2", "Circle the word.", svg=balance("sphere", "cube", tilt=-1),
          work=frame("The ball is") + ch("heavier", "lighter", right=0) + frame("than the box."),
          wrong=[("lighter", "thinks the side that goes down is lighter")]),
        Q("K.MD.A.2", "Circle the heavier one.", svg=balance("sphere", "cylinder", tilt=1), work=ch("ball", "can", right=1),
          wrong=[("ball", "chose the side that is up")]),
    ],
    "Measure mass": [
        Q("K.MD.A.2", "How many cubes balance the ball?", svg=balance("sphere", 6, tilt=0), work=frame(B(6), " cubes"),
          wrong=[("5", "missed a cube")]),
    ],
    "Compare mass": [
        Q("K.MD.A.2", "Circle the word.", svg=balance("cylinder", "sphere", tilt=1),
          work=frame("The can is") + ch("heavier", "lighter", right=1) + frame("than the ball."),
          wrong=[("heavier", "thinks the side that goes up is heavier")]),
        Q("K.MD.A.2", "Fill in.", work=frame("The box is 7 cubes.") + frame("The ball is 3 cubes.") + frame("The box is ", B(4), " cubes heavier."),
          wrong=[("10", "added")]),
    ],
    "Full and empty": [
        Q("K.MD.A.1", "Circle the empty glass.", svg=glasses([1, 0, .5], "ABC"), work=ch("A", "B", "C", right=1),
          wrong=[("A", "mixed up full and empty")]),
    ],
    "Compare volume": [
        Q("K.MD.A.2", "Which glass has more water? Circle.", svg=glasses([.25, .8]), work=ch("A", "B", right=1),
          wrong=[("A", "mixed up more and less")]),
    ],
    "Measure capacity": [
        Q("K.MD.A.2", "Fill in.", work=frame("3 cups fill 1 jug.") + frame("2 jugs need ", B(6), " cups."),
          wrong=[("3", "filled only 1 jug"), ("5", "added 3 and 2")]),
    ],
    "Compare capacity": [
        Q("K.MD.A.2", "Write &lt;, &gt; or =.", work=big("3 cups ", BS("&lt;"), " 8 cups"), wrong=[("&gt;", "mixed up the signs")]),
        Q("K.MD.A.2", "Which holds more? Circle.", svg=labeled(("A", glass(0, w=46, h=60)), ("B", glass(0, w=84, h=110))), work=ch("A", "B", right=1),
          wrong=[("A", "chose the smaller one")]),
    ],
}
