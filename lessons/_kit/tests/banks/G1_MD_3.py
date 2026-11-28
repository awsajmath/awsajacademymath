"""G1.MD.3 Mass, Capacity and Temperature: unit test bank. 2 lessons a track: 2 items each."""
from tests.items import Q, B, BS, ch, frame, big, labeled
from tests.k2pics import *

UNIT = "G1.MD.3"

BANK = {
    "Compare mass": [
        Q("K.MD.A.2", "Circle the heavier object.", svg=balance("sphere", "cube", tilt=1), work=ch("ball", "box", right=1),
          wrong=[("ball", "chose the side that is up")]),
        Q("K.MD.A.2", "Circle the heavier object.", work=frame("The cup balances 4 cubes.") + frame("The book balances 9 cubes.") + ch("cup", "book", right=1),
          wrong=[("cup", "thinks fewer cubes is heavier")]),
    ],
    "Compare volume and capacity": [
        Q("K.MD.A.2", "Write &lt;, &gt; or =.", svg=glasses([.7, .3]), work=big("A ", BS("&gt;"), " B"), wrong=[("&lt;", "mixed up the signs")]),
        Q("K.MD.A.2", "Circle the one that holds more.", svg=labeled(("A", glass(0, w=96, h=100)), ("B", glass(0, w=44, h=70))), work=ch("A", "B", right=0),
          wrong=[("B", "chose the smaller one")]),
    ],
}
