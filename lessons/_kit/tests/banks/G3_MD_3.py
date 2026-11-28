"""G3.MD.3 Money: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.MD.3"

BANK = {
    # G3_Compare_amounts_of_money (W22) codes: 2.MD.C.8
    #   youdo: Write or =. QR 7 and 43 dh QR 7 and 34 dh >
    #   youdo: Write or =. QR 4 and 7 dh QR 4 and 70 dh <
    #   exit: Write or =. QR 40 and 7 dh QR 40 and 3 dh >
    #   exit: Order from smallest to greatest. Write the letters. , , , B, A, D, C (QR 2 and 70 dh, QR 7 and 20 dh, QR 20 an
    "Compare amounts of money": [
        Q("2.MD.C.8", "Write &lt;, &gt; or =.", work=big("QR 6 and 25 dh ", BS("&lt;"), " QR 6 and 52 dh"), wrong=[("&gt;", "compared the wrong digits")]),
        Q("2.MD.C.8", "Write &lt;, &gt; or =.", work=big("QR 9 and 80 dh ", BS("&gt;"), " QR 9 and 8 dh"), wrong=[("&lt;", "compared the digits, not the values")]),
        Q("2.MD.C.8", "Write &lt;, &gt; or =.", work=big("QR 15 and 5 dh ", BS("&gt;"), " QR 5 and 15 dh"), wrong=[("=", "saw the same digits")]),
        Q("2.MD.C.8", "Write &lt;, &gt; or =.", work=big("QR 3 and 90 dh ", BS("&lt;"), " QR 30 and 9 dh"), wrong=[("&gt;", "compared the dirhams first")]),
        Q("2.MD.C.8", "Circle the greater amount.", work=ch("QR 4 and 50 dh", "QR 5", right=1), wrong=[("QR 4 and 50 dh", "counted 50 as more than 5")]),
        Q("2.MD.C.8", "Circle the greater amount.", work=ch("QR 7", "QR 6 and 95 dh", right=0), wrong=[("QR 6 and 95 dh", "counted 95 as more than 7")]),
    ],
}
