import re, sys, json
D = "/home/claude/awsajacademymath/lessons/_kit/defs/"
SB = "{SBOX}"
def B(expr, a, slide):          # big line only
    return (f"f'<p class=\"big\">{expr}</p>'", a, slide)
def T(prompt, tail, a, slide):  # prompt then big line
    return (f"f'{prompt}<p class=\"big\">{tail}</p>'", a, slide)
def C(prompt, opts, a, slide):  # prompt then choices
    return (f"f'{prompt}{{choices({json.dumps(opts, ensure_ascii=False)})}}'", a, slide)
def row(lo, hi):
    return ('        dict(low=dict(q=%s, a="%s", slide="%s"),\n'
            '             high=dict(q=%s, a="%s", slide="%s")),' % (lo + hi))

# reusable builders
def frac_cmp(x, y, big):
    return C('Circle the <b>bigger</b> fraction.', [x, y], big, f"Which is bigger: {x} or {y}?")
def op(e, a):
    return B(e.replace("___", SB), a, e)
def tm(phrase, hour, a):
    return T(f"{phrase}.", f"{hour}:{SB}", a, f"{phrase} = {hour}:___")
def mh(pos, hour, a):
    return T(f"The minute hand points to {pos}. It is", f"{hour}:{SB}", a, f"The minute hand points to {pos}. It is {hour}:___")
def coins(txt, a):
    return T(f"{txt}.", f"{SB} ¢", a, f"{txt} = ___ cents")
def sides(shape, a):
    return T(f"How many sides does a {shape} have?", SB, a, f"How many sides does a {shape} have?")
def total(kind, txt, a):
    return T(f"How many {kind} in all: {txt}?", SB, a, f"How many {kind} in all: {txt}?")
def data(prompt, a):
    return T(prompt, SB, a, prompt)
def pvw(d, n, a):
    return C(f"What is the <b>{d}</b> worth in {n}?", [int(d), int(d)*10, int(d)*100], a, f"What is the {d} worth in {n}?  {d}, {int(d)*10} or {int(d)*100}?")

SPEC = {}
# idx: (domain, row) ; rotate ; tier2 (None = keep)
SPEC["g3_compare_order_non_unit_fractions.py"] = dict(
    rows={0: ("Place value", row(pvw("4", "247", "40"), T("5 hundreds, 0 tens, 9 ones.", SB, "509", "5 hundreds, 0 tens, 9 ones = ___")))},
    rotate="place value, add and subtract, times, money")
SPEC["g3_compare_order_mixed_numbers.py"] = dict(
    rows={0: ("Time", row(tm("Half past 7", 7, "30"), tm("Quarter to 5", 4, "45")))},
    rotate="time, add, times, money", tier2="Read the ★ questions aloud. Have a clock face and real coins.")
SPEC["g3_understand_improper_fractions.py"] = dict(
    rows={0: ("Data", row(data("Class vote: dates 9, figs 6. How many more chose dates?", "3"),
                          data("Class vote: red 7, blue 5, green 8. How many votes in all?", "20")))},
    rotate="data, add and subtract, times, money")
SPEC["g3_equivalent_fractions_on_a_number_line.py"] = dict(
    rows={0: ("Shapes", row(sides("hexagon", "6"), total("sides", "2 triangles and 1 pentagon", "11")))},
    rotate="shapes, add and subtract, times, money", tier2="Read the ★ questions aloud. Have shape cards, dimes and quarters.")
SPEC["g3_convert_mixed_to_improper.py"] = dict(
    rows={0: ("Place value", row(op("463 = 400 + ___ + 3", "60"), T("What number is 7 hundreds and 15 ones?", SB, "715", "What number is 7 hundreds and 15 ones?"))),
          2: ("Time", row(tm("Quarter past 9", 9, "15"), mh(8, 2, "40"))),
          3: ("Money", None, coins("2 quarters and 4 dimes", "90¢"))},
    rotate="place value, add and subtract, time, money",
    tier2="Read the ★ questions aloud. Have real quarters and dimes and a clock face on the table.")
SPEC["g3_equivalent_fraction_families.py"] = dict(
    rows={0: ("Place value", row(T("Count in 100s.", f"250, 350, 450, {SB}", "550", "Count in 100s: 250, 350, 450, ___"),
                                 T("What number is 3 hundreds, 9 tens and 14 ones?", SB, "404", "What number is 3 hundreds, 9 tens and 14 ones?"))),
          1: ("Add", row(op("39 + 54 = ___", "93"), op("467 + 285 = ___", "752"))),
          2: ("Divide", row(op("15 ÷ 3 = ___", "5"), op("42 ÷ 6 = ___", "7"))),
          3: ("Time", None, tm("Quarter to 3", 2, "45"))},
    rotate="place value, add, divide, time", tier2="Read the ★ questions aloud. Have place value counters and a clock face.")
SPEC["g3_add_two_or_more_fractions.py"] = dict(
    rows={0: ("Shapes", row(sides("pentagon", "5"), total("corners", "1 hexagon and 2 squares", "14"))),
          1: ("Add", row(op("58 + 34 = ___", "92"), op("376 + 248 = ___", "624"))),
          3: ("Data", row(data("Chart: cats 12, birds 7. How many more cats?", "5"),
                          data("Class vote: blue 14, red 9, green 6. How many votes in all?", "29")))},
    rotate="shapes, add, times, data", tier2="Read the ★ questions aloud. Have shape cards for the shapes row.")
SPEC["g3_add_fractions_and_mixed_numbers.py"] = dict(
    rows={0: ("Place value", row(op("508 = 500 + ___", "8"), C("Which is greater?", ["6 hundreds", "58 tens"], "6 hundreds (600 > 580)", "Which is greater: 6 hundreds or 58 tens?"))),
          1: ("Add", row(op("64 + 29 = ___", "93"), op("538 + 276 = ___", "814"))),
          3: ("Money", row(coins("4 dimes and 3 nickels", "55¢"), T("You have $1. You spend 65¢. What is left?", f"{SB} ¢", "35¢", "You have $1. You spend 65¢. What is left? ___ cents")))},
    rotate="place value, add, times, money", tier2="Read the ★ questions aloud. Have real dimes and nickels for the money row.")
SPEC["g3_subtract_two_fractions.py"] = dict(
    rows={0: ("Data", row(data("Chart: sunny 12 days, rainy 3 days. How many more sunny days?", "9"),
                          data("Chart: sunny 18, cloudy 7, windy 5. How many days in all?", "30"))),
          1: ("Subtract", row(op("72 − 35 = ___", "37"), op("603 − 278 = ___", "325"))),
          3: ("Time", row(tm("Quarter past 4", 4, "15"), mh(7, 8, "35")))},
    rotate="data, subtract, times, time", tier2="Read the ★ questions aloud. Have a clock face for the time row.")
SPEC["g3_subtract_from_whole_amounts.py"] = dict(
    rows={0: ("Shapes", row(sides("quadrilateral", "4"), total("corners", "3 triangles and 1 square", "13"))),
          1: ("Subtract", row(op("81 − 46 = ___", "35"), op("700 − 365 = ___", "335"))),
          3: ("Money", row(coins("3 dimes and 4 nickels", "50¢"), T("A pencil costs 35¢. You pay with 2 quarters. Change?", f"{SB} ¢", "15¢", "A pencil costs 35¢. You pay with 2 quarters. Change = ___ cents")))},
    rotate="shapes, subtract, times, money", tier2="Read the ★ questions aloud. Have shape cards and real coins.")
SPEC["g3_subtract_from_mixed_numbers.py"] = dict(
    rows={0: ("Place value", row(pvw("8", "583", "80"), T("What number is 4 hundreds, 12 tens and 3 ones?", SB, "523", "What number is 4 hundreds, 12 tens and 3 ones?"))),
          1: ("Subtract", row(op("92 − 47 = ___", "45"), op("512 − 236 = ___", "276"))),
          3: ("Data", row(data("Chart: walk 8, car 13. How many more come by car?", "5"),
                          data("Chart: walk 8, car 13, bus 9. How many children in all?", "30")))},
    rotate="place value, subtract, times, data", tier2="Read the ★ questions aloud. Use place value counters for the number row.")
# ---- NBT lessons: Fractions + Times always, plus two of Money/Time/Length/Data/Shapes
SPEC["g3_represent_numbers_to_1000.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("3/8", "5/8", "5/8"), op("1 − 2/5 = ___", "3/5"))),
          1: ("Money", row(coins("5 dimes", "50¢"), coins("2 quarters, 1 dime and 3 pennies", "63¢"))),
          2: ("Times", row(op("4 × 3 = ___", "12"), op("7 × 6 = ___", "42"))),
          3: ("Time", None, tm("Quarter to 8", 7, "45"))},
    rotate="fractions, money, times, time", tier2="Read the ★ questions aloud. Have fraction strips and real coins.")
SPEC["g3_partition_numbers_to_1000.py"] = dict(
    rows={0: ("Fractions", row(op("2/6 + 3/6 = ___", "5/6"), op("1 − 3/7 = ___", "4/7"))),
          1: ("Length", row(T("A pencil is 16 cm. A crayon is 9 cm. How much longer is the pencil?", f"{SB} cm", "7 cm", "A pencil is 16 cm. A crayon is 9 cm. How much longer is the pencil? ___ cm"),
                            T("A ribbon is 64 cm. Mona cuts off 27 cm. How long is it now?", f"{SB} cm", "37 cm", "A ribbon is 64 cm. Mona cuts off 27 cm. How long is it now? ___ cm"))),
          2: ("Times", row(op("3 × 5 = ___", "15"), op("8 × 6 = ___", "48"))),
          3: ("Shapes", row(T("How many corners does a pentagon have?", SB, "5", "How many corners does a pentagon have?"), total("sides", "2 pentagons and 1 square", "14")))},
    rotate="fractions, length, times, shapes", tier2="Read the ★ questions aloud. Have a ruler and shape cards.")
SPEC["g3_number_line_to_1000.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("4/7", "2/7", "4/7"), frac_cmp("3/4", "3/8", "3/4"))),
          1: ("Data", row(data("Chart: swim 7, run 12. How many more chose run?", "5"),
                          data("Chart: swim 7, run 12, jump 9. How many children in all?", "28"))),
          2: ("Times", row(op("6 × 3 = ___", "18"), op("36 ÷ 4 = ___", "9"))),
          3: ("Money", row(coins("2 quarters and 1 dime", "60¢"), T("A juice costs 85¢. You pay $1. Change?", f"{SB} ¢", "15¢", "A juice costs 85¢. You pay $1. Change = ___ cents")))},
    rotate="fractions, data, times, money", tier2="Read the ★ questions aloud. Have fraction strips and real coins.")
SPEC["g3_thousands.py"] = dict(
    rows={0: ("Fractions", row(op("1/4 + 2/4 = ___", "3/4"), op("2 − 1/3 = ___", "1 2/3"))),
          1: ("Time", row(tm("Half past 11", 11, "30"), mh(4, 6, "20"))),
          2: ("Times", row(op("5 × 6 = ___", "30"), op("9 × 7 = ___", "63"))),
          3: ("Shapes", row(sides("quadrilateral", "4"), total("sides", "1 triangle and 2 hexagons", "15")))},
    rotate="fractions, time, times, shapes", tier2="Read the ★ questions aloud. Have a clock face and shape cards.")
SPEC["g3_represent_numbers_to_10000.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("5/9", "7/9", "7/9"), op("1 − 4/9 = ___", "5/9"))),
          1: ("Money", row(coins("6 dimes and 1 nickel", "65¢"), T("A pen costs 45¢. An eraser costs 30¢. Total?", f"{SB} ¢", "75¢", "A pen costs 45¢. An eraser costs 30¢. Total = ___ cents"))),
          2: ("Times", row(op("4 × 6 = ___", "24"), op("54 ÷ 9 = ___", "6"))),
          3: ("Length", row(T("A book is 24 cm. A box is 30 cm. How much longer is the box?", f"{SB} cm", "6 cm", "A book is 24 cm. A box is 30 cm. How much longer is the box? ___ cm"),
                            T("Two sticks are 38 cm and 45 cm. How long are they together?", f"{SB} cm", "83 cm", "Two sticks are 38 cm and 45 cm. How long are they together? ___ cm")))},
    rotate="fractions, money, times, length", tier2="Read the ★ questions aloud. Have fraction strips and real coins.")
SPEC["g3_find_more_or_less.py"] = dict(
    rows={0: ("Fractions", row(op("5/7 − 2/7 = ___", "3/7"), op("1 − 5/8 = ___", "3/8"))),
          1: ("Data", row(data("Class vote: lions 13, camels 8. How many more chose lions?", "5"),
                          data("Class vote: lions 13, camels 8, falcons 11. How many votes in all?", "32"))),
          2: ("Times", row(op("3 × 7 = ___", "21"), op("8 × 8 = ___", "64"))),
          3: ("Time", row(tm("Quarter past 2", 2, "15"), mh(11, 9, "55")))},
    rotate="fractions, data, times, time", tier2="Read the ★ questions aloud. Have fraction strips and a clock face.")
SPEC["g3_roman_numerals.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("2/9", "6/9", "6/9"), op("3/10 + 4/10 + 2/10 = ___", "9/10"))),
          1: ("Money", row(coins("3 quarters", "75¢"), coins("1 quarter, 3 dimes and 2 nickels", "65¢"))),
          2: ("Times", row(op("4 × 8 = ___", "32"), op("48 ÷ 6 = ___", "8"))),
          3: ("Shapes", row(sides("hexagon", "6"), total("corners", "2 squares and 1 pentagon", "13")))},
    rotate="fractions, money, times, shapes", tier2="Read the ★ questions aloud. Have real coins and shape cards.")
SPEC["g3_number_line_to_10000.py"] = dict(
    rows={0: ("Fractions", row(op("4/10 + 3/10 = ___", "7/10"), op("3 − 1/4 = ___", "2 3/4"))),
          1: ("Length", row(T("A pencil is 18 cm. A pen is 13 cm. How much longer is the pencil?", f"{SB} cm", "5 cm", "A pencil is 18 cm. A pen is 13 cm. How much longer is the pencil? ___ cm"),
                            T("A rope is 90 cm. Ali cuts off 36 cm. How long is it now?", f"{SB} cm", "54 cm", "A rope is 90 cm. Ali cuts off 36 cm. How long is it now? ___ cm"))),
          2: ("Times", row(op("9 × 3 = ___", "27"), op("56 ÷ 7 = ___", "8"))),
          3: ("Data", row(data("Chart: red 9, blue 15. How many more chose blue?", "6"),
                          data("Chart: red 9, blue 15, yellow 7. How many in all?", "31")))},
    rotate="fractions, length, times, data", tier2="Read the ★ questions aloud. Have fraction strips and a ruler.")
SPEC["g3_estimate_number_line_to_10000.py"] = dict(
    rows={0: ("Fractions", row(op("2/8 + 5/8 = ___", "7/8"), frac_cmp("3/5", "3/10", "3/5"))),
          1: ("Time", row(tm("Half past 2", 2, "30"), tm("Quarter to 10", 9, "45"))),
          2: ("Times", row(op("8 × 3 = ___", "24"), op("63 ÷ 9 = ___", "7"))),
          3: ("Money", row(coins("7 nickels", "35¢"), coins("3 quarters and 2 nickels", "85¢")))},
    rotate="fractions, time, times, money", tier2="Read the ★ questions aloud. Have a clock face and real coins.")
SPEC["g3_round_to_nearest_10.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("3/7", "6/7", "6/7"), op("2 − 3/4 = ___", "1 1/4"))),
          1: ("Shapes", row(sides("pentagon", "5"), total("corners", "2 triangles and 2 squares", "14"))),
          2: ("Times", row(op("4 × 9 = ___", "36"), op("72 ÷ 8 = ___", "9"))),
          3: ("Money", row(coins("4 dimes and 2 nickels", "50¢"), T("An apple costs 45¢. A banana costs 38¢. Total?", f"{SB} ¢", "83¢", "An apple costs 45¢. A banana costs 38¢. Total = ___ cents")))},
    rotate="fractions, shapes, times, money", tier2="Read the ★ questions aloud. Have shape cards and real coins.")
SPEC["g3_round_to_nearest_100.py"] = dict(
    rows={0: ("Fractions", row(op("3/9 + 4/9 = ___", "7/9"), op("1 − 7/10 = ___", "3/10"))),
          1: ("Data", row(data("Chart: juice 14, water 9. How many more chose juice?", "5"),
                          data("Chart: juice 14, water 9, milk 12. How many in all?", "35"))),
          2: ("Times", row(op("5 × 7 = ___", "35"), op("49 ÷ 7 = ___", "7"))),
          3: ("Length", row(T("A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil?", f"{SB} cm", "8 cm", "A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil? ___ cm"),
                            T("A desk is 76 cm. A mat is 48 cm. How much longer is the desk?", f"{SB} cm", "28 cm", "A desk is 76 cm. A mat is 48 cm. How much longer is the desk? ___ cm")))},
    rotate="fractions, data, times, length", tier2="Read the ★ questions aloud. Have fraction strips and a ruler.")
SPEC["g3_round_to_nearest_10_100_1000.py"] = dict(
    rows={0: ("Fractions", row(frac_cmp("4/9", "7/9", "7/9"), frac_cmp("5/6", "5/8", "5/6"))),
          1: ("Time", row(tm("Quarter past 7", 7, "15"), mh(5, 3, "25"))),
          2: ("Times", row(op("3 × 8 = ___", "24"), op("8 × 9 = ___", "72"))),
          3: ("Shapes", row(T("How many faces does a cube have?", SB, "6", "How many faces does a cube have?"), total("sides", "2 quadrilaterals and 1 pentagon", "13")))},
    rotate="fractions, time, times, shapes", tier2="Read the ★ questions aloud. Have a clock face and shape cards.")

def apply(fn, spec, write):
    p = D + fn
    s = open(p, encoding="utf-8").read()
    m = re.search(r'    warm_domains=\[(.*?)\],\n    warm=\[\n(.*?)\n    \],\n', s, re.S)
    assert m, fn
    doms = json.loads("[" + m.group(1) + "]")
    lines = m.group(2).split("\n")
    assert len(lines) == 8, (fn, len(lines))
    rows = ["\n".join(lines[i:i+2]) for i in range(0, 8, 2)]
    for i, v in spec["rows"].items():
        if len(v) == 2:
            doms[i], rows[i] = v
        else:  # replace only the high side
            dom, _, hi = v
            doms[i] = dom
            lo_line = rows[i].split("\n")[0]
            rows[i] = lo_line + "\n" + '             high=dict(q=%s, a="%s", slide="%s")),' % hi
    new = ('    warm_domains=' + json.dumps(doms, ensure_ascii=False).replace('","', '", "') + ',\n    warm=[\n'
           + "\n".join(rows) + '\n    ],\n')
    s2 = s[:m.start()] + new + s[m.end():]
    s2, n = re.subn(r'(4 minutes\. Rotate: )[^<]*?(\.</p>)', lambda mm: mm.group(1) + spec["rotate"] + mm.group(2), s2)
    assert n == 1, (fn, "rotate", n)
    if spec.get("tier2"):
        s2, n = re.subn(r'(L\["warm_guide"\] = _gd\(point="Warm-up is review, not new learning\. Students choose one side\.",\s*tier2=")[^"]*(")',
                        lambda mm: mm.group(1) + spec["tier2"] + mm.group(2), s2)
        assert n == 1, (fn, "tier2", n)
    if write:
        open(p, "w", encoding="utf-8").write(s2)
    return doms

if __name__ == "__main__":
    write = "--write" in sys.argv
    for fn, spec in SPEC.items():
        print(fn, apply(fn, spec, write))
