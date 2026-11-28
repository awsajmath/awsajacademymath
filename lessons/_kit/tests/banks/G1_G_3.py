"""G1.G.3 Position and Direction (with Compose shapes): unit test bank. 3-6 lessons a track: 2 items each."""
from tests.items import Q, B, ch, frame, labeled
from tests.k2pics import *

UNIT = "G1.G.3"

BANK = {
    "Compose and recompose shapes": [
        Q("1.G.A.2", "Circle the shape 4 small squares make.", svg=place([], cols=2, rows=2, cell=60), work=ch("big square", "triangle", "circle", right=0),
          wrong=[("triangle", "did not look at the corners")]),
        Q("1.G.A.2", "How many triangles make this square?", svg=split_square(), work=frame(B(2), " triangles"), wrong=[("4", "counted the corners")]),
    ],
    "Language of position": [
        Q("K.G.A.1", "What shape is between the triangle and the square?", svg=place([("triangle", 0, 0), ("circle", 1, 0), ("square", 2, 0)], cols=3, cell=80),
          work=ch("circle", "triangle", "square", right=0), wrong=[("square", "did not know between")]),
        Q("K.G.A.1", "Circle the word.", svg=place([("square", 0, 0), ("circle", 2, 0)], cols=3, cell=80),
          work=frame("The square is to the") + ch("left", "right", right=0) + frame("of the circle."), wrong=[("right", "mixed up left and right")]),
    ],
    "Describe movement": [
        Q("K.G.A.1", "Circle the shape 2 squares to the right of the circle.", svg=place([("circle", 0, 1), ("triangle", 2, 1), ("square", 0, 0)], cols=4, rows=3, cell=64),
          work=ch("triangle", "square", right=0), wrong=[("square", "moved up, not right")]),
        Q("K.G.A.1", "Circle the shape 2 squares above the circle.", svg=place([("circle", 2, 2), ("square", 2, 0), ("triangle", 0, 2)], cols=3, rows=3, cell=64),
          work=ch("triangle", "square", right=1), wrong=[("triangle", "moved left, not up")]),
    ],
    "Describe turns": [
        Q("K.G.A.1", "What turn is it? Circle.", svg=arrow_turn(90, 270), work=ch("quarter turn", "half turn", "full turn", right=1),
          wrong=[("quarter turn", "counted one step, not two")]),
        Q("K.G.A.1", "What turn is it? Circle.", svg=arrow_turn(0, 90), work=ch("quarter turn", "half turn", "full turn", right=0),
          wrong=[("half turn", "did not count the steps")]),
    ],
    "Describe movement and turns": [
        Q("K.G.A.1", "Circle the word.", work=frame("A quarter turn to the right is") + ch("clockwise", "counterclockwise", right=0),
          wrong=[("counterclockwise", "mixed up the two ways")]),
        Q("K.G.A.1", "Circle the turn.", svg=arrow_turn(0, 270), work=ch("quarter turn clockwise", "quarter turn counterclockwise", right=1),
          wrong=[("quarter turn clockwise", "mixed up the two ways")]),
    ],
    "Shape patterns with turns": [
        Q("1.G.A.1", "Which way will the next arrow point? Circle.", svg=arrows_row([0, 90, 180, 270, 0, 90]), work=ch("up", "right", "down", right=2),
          wide=True, wrong=[("up", "did not follow the turns")]),
        Q("1.G.A.1", "Circle the turn the arrow makes each time.", svg=arrows_row([0, 90, 180, 270]), work=ch("quarter turn clockwise", "half turn", right=0),
          wrong=[("half turn", "counted two steps")]),
    ],
}
