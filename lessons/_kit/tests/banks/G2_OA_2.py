"""G2.OA.2 Multiplication and Division B (Multiples of 10, Reasoning about multiplication): unit test bank.
1-2 lessons a track: 2 items each."""
from tests.items import Q, B, BS, frame, big
import svg as SV

UNIT = "G2.OA.2"

BANK = {
    "Multiples of 10": [
        Q("2.NBT.A.2", "Count in 10s. Write the missing numbers.", work=big("410, 420, ", B(430), ", ", B(440)), wrong=[("421, 422", "counted in ones")]),
        Q("2.NBT.A.2", "Count in 10s. Write the missing numbers.", work=big("280, 290, ", B(300), ", ", B(310)), wrong=[("2,100", "wrote 2 and 100")]),
    ],
    "Reasoning about multiplication": [
        Q("2.OA.C.4", "Write &lt;, &gt; or =.", svg=SV.dot_array(3, 5, r=12, gap=34), work=big("3 × 5 ", BS("="), " 5 × 3"),
          wrong=[("&lt;", "thinks the order changes the total")]),
        Q("2.OA.C.4", "Write &lt;, &gt; or =.", work=big("2 × 4 ", BS("&lt;"), " 3 × 4"), wrong=[("&gt;", "compared the wrong way")]),
    ],
}
