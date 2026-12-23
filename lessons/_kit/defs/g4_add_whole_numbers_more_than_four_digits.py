"""Grade 4 · Add whole numbers with more than four digits.
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 2 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). The column method: line up the digits by place value,
start at the ones, exchange 10 of one place for 1 of the next and add the exchanged digit in. Pictures are our own:
column addition (and subtraction, used by the next lesson) in headed place value columns, exchanges small.
CCSS test item (4.NBT.B.4, NBT Q6): 8,113 + 3,926 in columns with exchanges. Test formats: column addition,
multiple choice, "circle all that apply", True / False with "Explain", a multi-step word problem with a working grid,
QR money. Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, svgw, T, INK, RED, BLU,
                        _box)

import itertools
_K = itertools.count()   # a different height for each picture keeps viewBoxes apart
COL = lambda a, b, op="+": {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
PVC = lambda d: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": d}
KEYS = ["M", "HTh", "TTh", "Th", "H", "T", "O"]
HEAD = {"O": "#f8cfca", "T": "#fdeebd", "H": "#d6ecd0", "Th": "#d3e3f8", "TTh": "#e6dcf3", "HTh": "#f3e0cf", "M": "#eeeeee"}


def _sub_exchanges(a, b, n):
    """the top digits after every exchange for a − b (n columns): returns (new digits, set of changed columns)."""
    cur = [int(c) for c in str(a).rjust(n, "0")]
    bd = [int(c) for c in str(b).rjust(n, "0")]
    changed = set()
    for i in range(n - 1, -1, -1):
        if cur[i] < bd[i]:
            j = i - 1
            while cur[j] == 0:
                j -= 1
            cur[j] -= 1
            changed.add(j)
            for k in range(j + 1, i):
                cur[k] = 9
                changed.add(k)
            cur[i] += 10
            changed.add(i)
    return cur, changed


def colpic(a, b, op="+", answer=False, blanks=True, ex=False, cw=56, rh=64, fs=40, heads=True, shift=0, shown=None, title=None):
    """column addition or subtraction in headed place value columns: a over (op) b, a line, then the answer row.
    answer: show the answer digits. blanks: an empty box in every answer column (students write in). ex: show the
    exchanges (addition: small blue digits under the answer row; subtraction: the top digit crossed out in red with
    its new value small above it). shift / shown / title (picture fixes G4): someone's wrong working: b moved `shift`
    columns to the left, `shown` printed in red as their answer, and a title ("Fatima's work") above the columns."""
    t = a + b if op == "+" else a - b
    n = max(len(str(a)), len(str(b)) + shift, len(str(t)), len(str(shown or "")))
    keys = KEYS[-n:]
    lx = 54
    y = 4
    body = ""
    if title:
        body += T(lx + n * cw / 2, y + 30, title, 30, fill=RED)
        y += 44
    if heads:
        for c, k in enumerate(keys):
            body += (f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="34" fill="{HEAD[k]}" stroke="{INK}" stroke-width="1.6"/>'
                     + T(lx + c * cw + cw / 2, y + 24, k, 20 if len(k) < 3 else 17))
        y += 34
    sub_new, sub_ch = (_sub_exchanges(a, b, n) if op != "+" else (None, set()))
    top_extra = 26 if (ex and op != "+") else 0
    rows = [("a", str(a), "", top_extra), ("b", str(b), "+" if op == "+" else "−", 0)]
    for key, digits, sign, extra in rows:
        hgt = rh + extra
        for c in range(n):
            body += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{hgt}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.1"/>'
        if sign:
            body += T(lx / 2, y + extra + rh / 2 + fs * 0.36, sign, fs)
        pad = (digits + " " * (shift if key == "b" else 0)).rjust(n)
        for c, ch in enumerate(pad):
            if not ch.strip():
                continue
            cx, cy = lx + c * cw + cw / 2, y + extra + rh / 2 + fs * 0.36
            body += T(cx, cy, ch, fs)
            if key == "a" and ex and op != "+" and c in sub_ch:
                body += (f'<line x1="{cx - cw * 0.32:.1f}" y1="{cy + 4:.1f}" x2="{cx + cw * 0.32:.1f}" y2="{cy - fs * 0.8:.1f}" '
                         f'stroke="{RED}" stroke-width="3"/>')
                body += T(cx + 6, y + 22, str(sub_new[c]), 22, fill=RED)
        y += hgt
    body += f'<line x1="{lx - 10}" y1="{y}" x2="{lx + n * cw + 4}" y2="{y}" stroke="{INK}" stroke-width="3.6"/>'
    hgt = rh + (24 if (ex and op == "+") else 0)
    for c in range(n):
        body += f'<rect x="{lx + c * cw}" y="{y}" width="{cw}" height="{hgt}" fill="#fefefe" stroke="#9aa3ad" stroke-width="1.1"/>'
    ts = str(t).rjust(n)
    if shown is not None:
        for c, ch in enumerate(str(shown).rjust(n)):
            if ch.strip():
                body += T(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, ch, fs, fill=RED)
    elif answer:
        for c, ch in enumerate(ts):
            if ch.strip():
                body += T(lx + c * cw + cw / 2, y + rh / 2 + fs * 0.36, ch, fs, fill=BLU)
    elif blanks:
        for c in range(n - len(str(t)), n):
            body += _box(lx + c * cw + 6, y + 6, cw - 12, rh - 12)
    if ex and op == "+":
        da = [int(c) for c in str(a).rjust(n, "0")]
        db = [int(c) for c in str(b).rjust(n, "0")]
        carry = 0
        for c in range(n - 1, -1, -1):
            s = da[c] + db[c] + carry
            carry = s // 10
            if carry and c > 0:
                body += T(lx + (c - 1) * cw + cw / 2, y + rh + 19, "1", 22, fill=RED)
    y += hgt
    body += f'<line x1="{lx - 10}" y1="{y}" x2="{lx + n * cw + 4}" y2="{y}" stroke="{INK}" stroke-width="3.6"/>'
    # a slightly different height for each picture keeps the viewBoxes apart (the sheet prints equal pictures at one size)
    return svgw(lx + n * cw + 10, y + 6 + next(_K) % 23, body, write=blanks and not answer)


WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Find 1,000 more than 23,456.") + big("{B}"), "24,456", "1,000 more than 23,456 = ___", "Place value", "last week"),
    Wm(wq("Round 46,382 to the nearest 1,000.") + big("{B}"), "46,000", "Round 46,382 to the nearest 1,000.", "Rounding", "last month"),
    Wm(wq("A rectangle is 6 cm long and 4 cm wide. Find the perimeter.") + big("{B} cm"), "20 cm",
       "Perimeter of a 6 cm by 4 cm rectangle = ___ cm", "Perimeter", "last term"),
]

L = dict(
    id="G4_Add_whole_numbers_more_than_four_digits", warm_h=30, check_h=46,
    tools=["column", "pvchart", "grid", "barmodel"],
    grade="Grade 4",
    title="Add whole numbers with more than four digits",
    ican="I can add numbers with more than 4 digits in columns.",
    ccss="4.NBT.B.4",
    wrm="WRM Year 5 · Autumn Block 2 · Step 2",
    prereq=[
        calc("413 + 203 =", "616", "Column addition", "check"),
        dict(q=wq("Complete.") + big("12 ones = {B} ten and {B} ones"), a="1 ten and 2 ones", slide="12 ones = ___ ten and ___ ones"),
        calc("4,714 + 4,561 =", "9,275", "Column addition", "check"),
    ],
    intro=dict(
        vocab=[("sum", "the total when you add"), ("exchange", "swap 10 of one place for 1 of the next place"),
               ("column", "one place value line you add down")],
        svg=colpic(17654, 2935, answer=True, blanks=False, ex=True, cw=50, rh=56, fs=36),
        rule="Line up the digits by place value. Start with the ones. 10 or more in a column? Exchange.",
        stem="___ ones add ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(prompt="Find 26,584 + 13,201. Start with the ones.", svg=colpic(26584, 13201), a="39,785 (no exchange)",
             notes="4 + 1 = 5 ones, 8 + 0 = 8 tens, 5 + 2 = 7 hundreds, 6 + 3 = 9 thousands, 2 + 1 = 3 ten thousands. 39,785."),
        dict(prompt="Find 25,367 + 14,448. Is there an exchange?", svg=colpic(25367, 14448), a="39,815",
             notes="7 + 8 = 15 ones: write 5, exchange 1 ten. 6 + 4 + 1 = 11 tens: write 1, exchange 1 hundred. 3 + 4 + 1 = 8 hundreds. 39,815."),
        dict(prompt="Find 324,846 + 12,475. Line up the ones first.", svg=colpic(324846, 12475), a="337,321",
             notes="Ones under ones. 6 + 5 = 11, 4 + 7 + 1 = 12, 8 + 4 + 1 = 13, 4 + 2 + 1 = 7, 2 + 1 = 3, 3. 337,321."),
    ],
    wedo=[
        dict(prompt="Add. Use the columns.", svg=colpic(8113, 3926), a="12,039"),
        dict(prompt="Fatima says 17,654 + 2,935 = 47,004. Circle True or False. Explain.",
             svg=colpic(17654, 2935, shift=1, shown=47004, blanks=False, title="Fatima's work"),
             work=TF + fr("The sum is {B}"), a="False. Fatima did not line up the digits. 17,654 + 2,935 = 20,589."),
        dict(prompt="5,368 + ___ = 10,000. Which number is missing? Circle it.", work=mc(["4,632", "5,632", "4,742", "5,742"]),
             a="a) 4,632"),
        dict(prompt="At a match there are 53,640 home fans and 12,930 away fans. Find how many fans there are in total.",
             svg=colpic(53640, 12930), a="66,570 fans"),
    ],
    youdo=[
        dict(stars=1, prompt="Add. Use the columns.", svg=colpic(43215, 25432), a="68,647"),
        dict(stars=1, prompt="Add. Is there an exchange?", svg=colpic(36458, 21327), a="57,785"),
        cq("Add. Use the column method.", "52,764 + 8,349 =", "61,113", stars=1),
        dict(stars=2, prompt="Add. Use the columns.", svg=colpic(245768, 132453), a="378,221"),
        dict(stars=2, prompt="Circle all the sums that are greater than 50,000.",
             work=mc(["23,000 + 26,500", "31,250 + 19,800", "40,009 + 9,991", "28,600 + 22,500"]),
             a="b) 51,050 and d) 51,100"),
        dict(stars=2, prompt="A school spends QR 23,450 on laptops. It spends QR 8,675 on tablets. Find how much the school spends in total.",
             work=fr("QR {B}"), a="QR 32,125", multistep=True),
        dict(stars=3, prompt="A stadium has 3 matches. 35,480 fans come to match 1. 32,490 fans come to match 2. 42,630 fans come to match 3. Find how many fans come in total.",
             work=fr("{B} fans"), a="110,600", multistep=True),
        dict(stars=3, prompt="Khadija says 46,375 + 28,519 = 74,884. Circle True or False. Explain.", svg=colpic(46375, 28519),
             work=TF + fr("The sum is {B}"), a="False. Khadija did not add the exchanged 1 ten. 46,375 + 28,519 = 74,894."),
    ],
    exit=[
        dict(wide=True, prompt="Add. Use the columns.", svg=colpic(32461, 4352), a="36,813"),
        cq("Add. Use the column method.", "54,937 + 23,592 =", "78,529", wide=True),
    ],
)
L["student_intro"] = "In this lesson we will add numbers with more than 4 digits. We line up the columns and exchange when we need to."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, a number line in 1,000s for box 3 and a drawn rectangle for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 2 · Add whole numbers with more than four digits"
L["guide_url"] = "https://drive.google.com/file/d/1wyO38vDZPci0--ffNV5SkpHwEwUsri8o/view"
L["guide"] = guide(
    one="We add numbers with more than 4 digits with the column method: line up by place value, start at the ones, exchange 10 for 1 and add the exchanged 1 in.",
    dnm="line up the digits by place value (ones under ones), start at the smallest column, and add the exchanged 1 into the next column.",
    model="A place value chart with counters beside the column method; the exchanged 1 written small under the answer line.",
    avoid="Lining up numbers of different lengths by eye; forgetting the exchanged 1; writing the exchange in the wrong column. Say “exchange”, not “carry over”.",
    strands=["multiplication facts (fluency)", "place value (last week)", "rounding (last month)", "perimeter (last term)"],
    checks=["413 + 203 = 616.", "12 ones = 1 ten and 2 ones.", "4,714 + 4,561 = 9,275."],
    gate="if 4-digit column addition (4,714 + 4,561) is not secure, stop. Run the instructional assistant pre-teach with place value counters first.",
    vocab=[("sum", "the total when you add"), ("exchange", "swap 10 of one place for 1 of the next place"),
           ("column", "one place value line you add down")],
    words=["“Which digits do we line up? Which column do we start with?”", "“Do we need to make an exchange?”",
           "“Where does the exchanged 1 go?”", "“Did you add the 1 you exchanged?”"],
    routine="Line it up, add the column, ask “exchange?”, record the exchange, move left.",
    route=["Line up the digits by place value with headings.", "Start at the ones.", "Add the column. Ask “10 or more?”",
           "If yes: write the ones digit, write the exchanged 1 under the next column.", "Move left; add the exchanged 1 in.",
           "Model with counters first, then fade to the columns only."],
    ido_watch=["<b>Digits not lined up:</b> “Ones under ones. Use the headings.”", "<b>Exchange forgotten:</b> “You exchanged 1. Add it in.”"],
    talk="Partner A says each column (“5 ones add 7 ones is 12 ones”). Partner B writes it and checks the exchange.",
    wedo_watch=["<b>Agrees with Fatima:</b> “Is the 2 in 2,935 a ten thousand? Line up the ones.”", "<b>Picks 5,632:</b> “Add it back. Do you get 10,000?”"],
    stuck="Forced choice: “12 ones: do we exchange, yes or no?” Then point to where the 1 goes.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: line up, smallest first, exchange, record it. Leave the 3-match problem (★★★) until the method is secure.",
    exits=["32,461 + 4,352 = 36,813.", "54,937 + 23,592 = 78,529."],
    show="Show 54,937 + 23,592. “Which columns need an exchange? Where does each exchanged 1 go?”",
    stems="“___ ones add ___ ones is equal to ___ ones.” “I have ___ ones, so I do / do not exchange.” “10 hundreds is 1 thousand.”",
    support="Place value chart and counters, squared paper, the column method tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: sum, exchange and column.",
                      point="We add each column, smallest first. 10 ones are the same as 1 ten, so 12 ones become 1 ten and 2 ones: we exchange.",
                      ell="Point to a column: “column”. Point to the small red 1: “exchange”. Point to the answer: “sum”. Students echo.",
                      student="“4 ones add 5 ones is equal to 9 ones.” Choral, partner, alone.",
                      tier2="Place value chart and counters: make 12 ones, swap 10 of them for 1 ten counter.",
                      watch="Students who line up the left digits. Response: “Ones under ones. Where are the ones?”")

attach(L, {
    "prereq": [
        N("In this problem we add 3-digit numbers.", "Ones: 3 + 3 = 6. Tens: 1 + 0 = 1. Hundreds: 4 + 2 = 6. 616.", ["Ones.", "Tens.", "Hundreds."],
          "Frame: “413 + 203 = ___.”", "Place value counters.", "Writing 433 (0 tens read as 2). Response: “How many tens in 203?”", tools=[COL(413, 203)]),
        N("In this problem we exchange ones.", "10 ones make 1 ten, so 12 ones are 1 ten and 2 ones.", ["Make 12 ones.", "Swap 10 for 1 ten.", "2 ones left."],
          "Frame: “12 ones = 1 ten and 2 ones.”", "Counters: swap 10 ones for a ten.", "Writing 12 tens. Response: “Count the ones you have left.”",
          tools=[PVC(12)]),
        N("In this problem we add 4-digit numbers.", "Ones 5, tens 7, hundreds 7 + 5 = 12: write 2, exchange 1 thousand. Thousands 4 + 4 + 1 = 9. 9,275.",
          ["Line up.", "Ones, tens.", "Hundreds: exchange.", "Thousands: add the 1."], "Frame: “___ hundreds add ___ hundreds is ___ hundreds.”",
          "Place value counters.", "Writing 8,275. Response: “Did you add the exchanged 1?”", tools=[COL(4714, 4561)]),
    ],
    "ido": [
        N("In this problem we add 2 numbers with no exchange.", "Each column makes less than 10, so we just add each column, smallest first: 39,785.",
          ["Line up.", "Ones: 5.", "Tens: 8.", "Hundreds: 7.", "Thousands: 9.", "Ten thousands: 3."],
          "Frame: “___ ones add ___ ones is equal to ___ ones.”", "Counters on the place value chart beside the columns.",
          "Starting on the left. Response: “Start with the smallest column.”", say="“We start from the column with the smallest value.”",
          tools=[COL(26584, 13201)]),
        N("In this problem we add with exchanges.", "15 ones = 1 ten and 5 ones. 11 tens = 1 hundred and 1 ten. The exchanged 1 goes to the next column. 39,815.",
          ["Ones: 15, write 5, exchange 1.", "Tens: 6 + 4 + 1 = 11, write 1, exchange 1.", "Hundreds: 8.", "Then 9 and 3."],
          "Frame: “I have 15 ones, so I exchange.”", "Swap 10 counters for 1 in the next column.", "Writing 15 in the ones. Response: “Only 1 digit fits. Exchange 10 ones.”",
          tools=[COL(25367, 14448)]),
        N("In this problem we add numbers of different lengths.", "12,475 has 5 digits, so its 1 goes under the ten thousands, not the hundred thousands. 337,321.",
          ["Line up the ones.", "Add each column with exchanges.", "Bring down the 3."], "Frame: “The 1 in 12,475 is ___ ten thousand.”",
          "Headed columns; 1 digit per square.", "Lining up the left digits. Response: “Ones under ones.”", tools=[COL(324846, 12475)]),
    ],
    "wedo": [
        N("In this problem we add 8,113 and 3,926.", "Ones 9. Tens 1 + 2 = 3. Hundreds 1 + 9 = 10: write 0, exchange 1. Thousands 8 + 3 + 1 = 12: 12,039.",
          ["Ones: 9.", "Tens: 3.", "Hundreds: 10, write 0, exchange.", "Thousands: 12."], "Frame: “10 hundreds is 1 thousand, so I exchange.”",
          "Counters for the hundreds column.", "Writing 11,039. Response: “Did you add the exchanged 1?”", tools=[COL(8113, 3926)]),
        N("In this problem we check Fatima's answer.", "Fatima put the 2 of 2,935 under the ten thousands. Lined up, the answer is 20,589.",
          ["Line up the ones.", "Add: 20,589.", "Circle False."], "Frame: “Fatima is wrong because ___.”", "Write both numbers in headed columns.",
          "Circling True. Response: “Is 2,935 more than 20,000?”", tools=[COL(17654, 2935)]),
        N("In this problem we find the missing part of 10,000.", "Count on: 5,368 + 2 = 5,370, + 30 = 5,400, + 600 = 6,000, + 4,000 = 10,000. 4,632.",
          ["Count on to the next 10, 100, 1,000.", "Add the jumps: 4,632.", "Check by adding."], "Frame: “5,368 + ___ = 10,000.”",
          "Number line with jumps.", "Picking 5,632. Response: “Add it back. Do you get 10,000?”", tools=[{"k": "numberline", "from": 5000, "to": 10000, "step": 1000, "open": True, "jumps": [[5368, 5370, "+ 2"], [5370, 5400, "+ 30"], [5400, 6000, "+ 600"], [6000, 10000, "+ 4,000"]]}]),
        N("In this problem we add home and away fans.", "Total means add: 53,640 + 12,930 = 66,570.", ["Line up.", "Tens: 4 + 3 = 7.", "Hundreds: 6 + 9 = 15, exchange.", "66,570."],
          "Point to “in total”. Frame: “There are ___ fans in total.”", "Bar model: 2 parts, find the whole.",
          "Writing 65,570. Response: “Did you add the exchanged thousand?”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53640, 12930]}]),
    ],
    "youdo": [
        N("In this problem we add with no exchange.", "Each column is less than 10: 68,647.", ["Ones.", "Tens.", "Hundreds.", "Thousands.", "Ten thousands."],
          "Frame: “___ ones add ___ ones is equal to ___ ones.”", "Cover all but 1 column.", "Starting on the left. Response: “Start at the ones.”",
          tell="“Start with the ones.”", tools=[COL(43215, 25432)]),
        N("In this problem we add with 1 exchange.", "8 + 7 = 15 ones: write 5, exchange 1 ten. 5 + 2 + 1 = 8 tens. 57,785.", ["Ones: exchange.", "Tens: add the 1.", "Finish."],
          "Frame: “I have 15 ones, so I exchange.”", "Counters for the ones.", "Writing 57,775. Response: “Add the exchanged 1.”",
          tell="“10 or more? Exchange.”", tools=[COL(36458, 21327)]),
        N("In this problem we line up and add.", "8,349 has 4 digits: its 8 goes under the 2 thousands. 52,764 + 8,349 = 61,113.",
          ["Write in columns, ones under ones.", "Add with exchanges.", "61,113."], "Frame: “52,764 + 8,349 = ___.”", "Grid paper: 1 digit per square.",
          "Lining up the left digits. Response: “Ones under ones.”", tell="“Line up the ones first.”", tools=[COL(52764, 8349)]),
        N("In this problem we add 6-digit numbers.", "Ones 11, tens 6 + 5 + 1 = 12, hundreds 7 + 4 + 1 = 12, thousands 5 + 2 + 1 = 8, 7, 3. 378,221.",
          ["Ones: exchange.", "Tens: exchange.", "Hundreds: exchange.", "Thousands, ten thousands, hundred thousands."], "Frame: “I exchange ___ times.”",
          "Write each exchange small.", "Dropping exchanges. Response: “Say each exchange aloud.”", tell="“Check each column for an exchange.”",
          tools=[COL(245768, 132453)]),
        N("In this problem we circle all sums over 50,000.", "b) 51,050 and d) 51,100 are greater. a) 49,500 is less. c) 50,000 is equal, not greater.",
          ["Add each one.", "Compare with 50,000.", "Circle all that are greater."], "Frame: “___ is greater than 50,000.”",
          "Place value chart for 50,000.", "Circling c). Response: “Is 50,000 greater than 50,000?”", tell="“Check every sum. Equal is not greater.”"),
        N("In this problem we find a total cost.", "Total means add: QR 23,450 + QR 8,675 = QR 32,125.", ["Line up the ones.", "Add with exchanges.", "QR 32,125."],
          "Point to “in total”. Frame: “The school spends QR ___.”", "Bar model: 2 parts.", "Lining up 8,675 on the left. Response: “Ones under ones.”",
          tell="“In total means add.”", tools=[COL(23450, 8675)]),
        N("In this problem we add 3 numbers.", "Step 1: 35,480 + 32,490 = 67,970. Step 2: 67,970 + 42,630 = 110,600.", ["Add matches 1 and 2.", "Add match 3.", "110,600 fans."],
          "Frame: “First I add ___. Then I add ___.”", "Grid: 1 addition on each side.", "Stopping after 1 step. Response: “Did you add all 3 matches?”",
          tell="“2 steps: add, then add again.”", tools=[COL(35480, 32490)], reveals="Plans a multi-step problem."),
        N("In this problem we check Khadija's answer.", "5 + 9 = 14 ones: exchange 1 ten. Tens 7 + 1 + 1 = 9, but Khadija wrote 8. 74,894.",
          ["Add the ones: exchange.", "Tens: add the 1.", "Circle False."], "Frame: “Khadija forgot ___.”", "Counters for ones and tens.",
          "Circling True. Response: “Add the tens column again.”", tell="“Check every exchange.”", reveals="Spots a missing exchange."),
    ],
    "exit": [
        N("In this problem we add 32,461 and 4,352.", "Line up the 4 under the thousands. 32,461 + 4,352 = 36,813.", ["Line up.", "Add.", "36,813."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 75,981 (lined up on the left). Note it.", reveals="Lines up different lengths."),
        N("In this problem we add 54,937 and 23,592.", "Exchanges in the tens (3 + 9 = 12) and the hundreds (9 + 5 + 1 = 15); the ones make 9. 78,529.", ["Line up.", "Add with exchanges.", "78,529."],
          "Read the question aloud.", "Read aloud.", "Dropping an exchange. Note it.", reveals="Several exchanges."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


def _f(n): return f"{n:,}"


def _ca(a, b, extra=None):
    """support card for a column addition a + b: place value counters, then headed columns."""
    t = a + b
    ex = []
    da, db = str(a)[::-1], str(b)[::-1]
    carry = 0
    for i in range(max(len(da), len(db))):
        v = int(da[i]) if i < len(da) else 0
        w = int(db[i]) if i < len(db) else 0
        if v + w + carry >= 10: ex.append(KEYS[::-1][i])
        carry = 1 if v + w + carry >= 10 else 0
    nm = {"O": "ones", "T": "tens", "H": "hundreds", "Th": "thousands", "TTh": "ten thousands", "HTh": "hundred thousands"}
    ns = [nm[e] for e in ex]
    exs = ("Exchange in the " + (", ".join(ns[:-1]) + " and " + ns[-1] if len(ns) > 1 else ns[0] if ns else "") + ": 10 counters become 1 counter in the next column.") if ex else "No column reaches 10: no exchange."
    cols = KEYS[-max(len(str(t)), len(str(a))):]
    pv = lambda d: {"k": "pvchart", "cols": cols, "digits": _f(d)}
    return _sup([f"Build {_f(a)} and {_f(b)} with place value counters, one row under the other.",
                 "Push each column together, starting with the ones.", exs, f"Read the total: {_f(t)}."],
                [f"Draw headed columns ({' '.join(cols)}). Write {_f(a)} over {_f(b)}, ones under ones.",
                 "Add each column from the right. Write an exchanged 1 small under the next column."] + ([extra] if extra else []),
                "“We add ones to ones and tens to tens. 10 of one place make 1 of the next place.”", [COL(a, b), pv(a), pv(b)])


_add_support(L, {
    "prereq": [
        _ca(413, 203),
        _sup(["Count out 12 ones counters.", "Swap 10 of them for 1 tens counter.", "1 ten and 2 ones are left."], ["Draw 12 dots. Ring 10 of them: 1 ten. 2 are left."],
             "“10 ones are worth the same as 1 ten.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": "12"}, {"k": "tenframe", "count": 10, "count2": 2}]),
        _ca(4714, 4561),
    ],
    "ido": [_ca(26584, 13201), _ca(25367, 14448), _ca(324846, 12475)],
    "wedo": [
        _ca(8113, 3926),
        _ca(17654, 2935, "Fatima's way puts the 2 thousands under the ten thousands: compare the 2 drawings."),
        _sup(["Build 5,368 with counters.", "Add counters to make full columns: 2 ones, 3 tens, 6 hundreds, 4 thousands.", "Count what you added: 4,632."],
             ["Number line: 5,368 jump 2, 30, 600, 4,000 to 10,000.", "Add the jumps: 4,632."], "“Count on to 10,000. The jumps make the missing part.”",
             [{"k": "numberline", "from": 5000, "to": 10000, "step": 1000, "open": True, "jumps": [[5368, 5370, "+ 2"], [5370, 5400, "+ 30"], [5400, 6000, "+ 600"], [6000, 10000, "+ 4,000"]]},
              {"k": "barmodel", "mode": "partwhole", "whole": 10000, "parts": [5368, "?"], "answer": 4632}]),
        _ca(53640, 12930, "Bar model: home fans and away fans make the total."),
    ],
    "youdo": [
        _ca(43215, 25432), _ca(36458, 21327), _ca(52764, 8349), _ca(245768, 132453),
        _sup(["Build each pair with counters, or round them: 23,000 + 26,500 is about 50,000.", "Add each one exactly: 49,500; 51,050; 50,000; 51,100."],
             ["Number line 48,000 to 52,000. Mark the 4 sums and 50,000.", "Circle the sums to the right of 50,000."], "“Greater than 50,000 means after 50,000. Equal is not greater.”",
             [{"k": "numberline", "from": 48000, "to": 52000, "step": 500, "labels": "ends", "marks": [49500, 50000, 51050, 51100]}, COL(31250, 19800), COL(28600, 22500)]),
        _ca(23450, 8675, "Bar model: QR 23,450 and QR 8,675 make the total."),
        _sup(["Build 35,480 + 32,490 with counters: 67,970.", "Add 42,630 with counters: 110,600."],
             ["Bar model with 3 parts: 35,480, 32,490, 42,630.", "2 column additions, one after the other."], "“Add 2 matches, then add the third.”",
             [COL(35480, 32490), COL(67970, 42630), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35480, 32490, 42630], "unit": "fans", "answer": 110600}]),
        _ca(46375, 28519, "Find Khadija's tens: the exchanged 1 ten is missing."),
    ],
    "exit": [_ca(32461, 4352), _ca(54937, 23592)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 8.", steps=["Find 7 × 4 = 28.", "Double it: 56.", "Write 56."],
       point="8 is 2 fours, so 7 × 8 is double 7 × 4: 28 + 28 = 56.", ell="Frame: “7 groups of 8 is 56.”",
       tier2="Multiplication chart: row 7, column 8.", watch="Writing 54 or 63. Response: “Double 28.”",
       tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}],
       support=_sup(["Make 7 rows of 8 counters.", "Split each row into 4 and 4: 28 and 28.", "56."], ["Draw a 7 by 8 array split down the middle."],
                    "“7 eights is double 7 fours.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    gd(intro="In this box we find 1,000 more than 23,456.", steps=["Find the thousands: 3.", "Add 1: 4.", "Write 24,456."],
       point="1,000 is 1 thousand, so only the thousands digit goes up by 1.", ell="Frame: “1,000 more than 23,456 is 24,456.”",
       tier2="Place value chart: add 1 thousands counter.", watch="Writing 23,556. Response: “Which column is 1,000?”",
       tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,456"}],
       support=_sup(["Build 23,456 with counters.", "Add 1 thousands counter. Read 24,456."], ["Chart with the Th column shaded: 3 + 1 = 4."],
                    "“Only the thousands change.”", [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,456"}])),
    gd(intro="In this box we round 46,382 to the nearest 1,000.", steps=["46,382 is between 46,000 and 47,000.", "The middle is 46,500.", "46,382 is before it: 46,000."],
       point="46,382 is closer to 46,000 than to 47,000, so it rounds down to 46,000.", ell="Frame: “46,382 is closer to 46,000.”",
       tier2="Number line 46,000 to 47,000.", watch="Writing 47,000 or 46,400. Response: “Is it past the middle, 46,500?”",
       tools=[{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382]}],
       support=_sup(["Build 46,382 on a chart.", "Look at the hundreds: 3 hundreds, less than 5 hundreds.", "Round down: 46,000."],
                    ["Number line 46,000 to 47,000. Mark 46,500 and 46,382."], "“Before the middle, so round down.”",
                    [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}])),
    gd(intro="In this box we find the perimeter of a rectangle.", steps=["The sides are 6, 4, 6, 4.", "6 + 4 + 6 + 4 = 20.", "Write 20 cm."],
       point="Perimeter is the distance all the way around: 2 long sides and 2 short sides.", ell="Frame: “The perimeter is 20 cm.”",
       tier2="Draw the rectangle and label all 4 sides.", watch="Writing 24 (area) or 10 (2 sides). Response: “Walk all the way around.”",
       tools=[{"k": "grid", "cols": 8, "rows": 6}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}],
       support=_sup(["Make the rectangle with cubes: 6 along, 4 up.", "Count around the edge: 20 cm."], ["Draw it on squared paper. Write 6, 4, 6, 4 on the sides."],
                    "“Perimeter: all 4 sides.”", [{"k": "grid", "cols": 8, "rows": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "8"}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,456"}, {"k": "arrowcards", "n": 23456, "split": True}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": "ends", "marks": [23456]}],
        [{"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382]}, {"k": "pvchart", "digits": 46382}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 6}],
    ],
    "prereq": [
        [{"k": "column", "op": "+", "a": 413, "b": 203, "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "413"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [413, 203], "answer": 616}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": 12}, {"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "ends", "marks": [12]}, {"k": "arrowcards", "n": 12, "split": True}],
        [{"k": "column", "op": "+", "a": 4714, "b": 4561, "mode": "steps"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,714"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4714, 4561], "answer": 9275}],
    ],
    "ido": [
        [{"k": "column", "op": "+", "a": 26584, "b": 13201, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "26,584"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26584, 13201], "answer": 39785}],
        [{"k": "column", "op": "+", "a": 25367, "b": 14448, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "25,367"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [25367, 14448], "answer": 39815}],
        [{"k": "column", "op": "+", "a": 324846, "b": 12475, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "324,846"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [324846, 12475], "answer": 337321}],
    ],
    "wedo": [
        [{"k": "column", "op": "+", "a": 8113, "b": 3926, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8,113"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8113, 3926], "answer": 12039}],
        [{"k": "column", "op": "+", "a": 17654, "b": 2935, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "17,654"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [17654, 2935], "answer": 20589}],
        [{"k": "numberline", "from": 5000, "to": 10000, "step": 1000, "open": True, "jumps": [[5368, 5370, "+ 2"], [5370, 5400, "+ 30"], [5400, 6000, "+ 600"], [6000, 10000, "+ 4,000"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 10000, "parts": [5368, "?"], "answer": 4632}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53640, 12930]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "53,640"}, {"k": "numberline", "from": 50000, "to": 60000, "step": 1000, "labels": "ends", "marks": [53640]}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": 43215, "b": 25432, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "43,215"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [43215, 25432], "answer": 68647}],
        [{"k": "column", "op": "+", "a": 36458, "b": 21327, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "36,458"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [36458, 21327], "answer": 57785}],
        [{"k": "column", "op": "+", "a": 52764, "b": 8349, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52,764"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [52764, 8349], "answer": 61113}],
        [{"k": "column", "op": "+", "a": 245768, "b": 132453, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245,768"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [245768, 132453], "answer": 378221}],
        [{"k": "numberline", "from": 48000, "to": 52000, "step": 500, "labels": "ends", "marks": [49500, 50000, 51050, 51100]}, {"k": "pvchart", "digits": 49500}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [31250, 19800], "answer": 51050}],
        [{"k": "column", "op": "+", "a": 23450, "b": 8675, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,450"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23450, 8675], "answer": 32125}],
        [{"k": "column", "op": "+", "a": 35480, "b": 32490, "mode": "steps"}, {"k": "pvchart", "digits": "35480"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35480, 32490, 42630], "unit": "fans", "answer": 110600}],
        [{"k": "column", "op": "+", "a": 46375, "b": 28519, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,375"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [46375, 28519], "answer": 74894}],
    ],
    "exit": [
        [{"k": "column", "op": "+", "a": 32461, "b": 4352, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "32,461"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [32461, 4352], "answer": 36813}],
        [{"k": "column", "op": "+", "a": 54937, "b": 23592, "mode": "steps"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "54,937"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [54937, 23592], "answer": 78529}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,456"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,456"}),
        ({"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}, {"k": "numberline", "from": 46000, "to": 47000, "step": 100, "labels": "ends", "marks": [46382, 46500]}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "413"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "413"}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": "12"}, {"k": "tenframe", "count": 10, "count2": 2}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,714"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,714"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "26,584"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "26,584"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "25,367"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "25,367"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "324,846"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "324,846"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8,113"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8,113"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "17,654"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "17,654"}),
        ({"k": "numberline", "from": 5000, "to": 10000, "step": 1000, "open": True, "jumps": [[5368, 5370, "+ 2"], [5370, 5400, "+ 30"], [5400, 6000, "+ 600"], [6000, 10000, "+ 4,000"]]}, {"k": "numberline", "from": 5000, "to": 10000, "step": 1000, "open": True, "jumps": [[5368, 5370, "+ 2"], [5370, 5400, "+ 30"], [5400, 6000, "+ 600"], [6000, 10000, "+ 4,000"]]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "53,640"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [53640, 12930]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "43,215"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "43,215"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "36,458"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "36,458"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52,764"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "52,764"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245,768"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245,768"}),
        ({"k": "pvchart", "digits": 49500}, {"k": "numberline", "from": 48000, "to": 52000, "step": 500, "labels": "ends", "marks": [49500, 50000, 51050, 51100]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "23,450"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23450, 8675], "answer": 32125}),
        ({"k": "pvchart", "digits": "35480"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35480, 32490, 42630], "unit": "fans", "answer": 110600}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,375"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46,375"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "32,461"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "32,461"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "54,937"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "54,937"}),
    ],
})
# ---- end best tools ----
