"""Decimals start where the CCSS starts them (Tim, 27 Nov 2026). Lists student-facing text that uses decimals or
percentages before the grade where the CCSS introduces them.

    cd lessons/_kit && python3 check_decimals.py [IDS] [--all] [-q]       # exit 1 on FAIL

Student-facing = warm-ups, prerequisite check, Learn (intro), I Do, We Do, You Do, Exit (questions, answers, slide
text, work frames and the text inside pictures). Teacher guides are not checked.
The grade is the grade the lesson is TAUGHT in: a Grade 3 tenths lesson copied into the Grade 4 calendar is checked as
Grade 4. Lessons kept as files but no longer on any calendar (PARKED) are skipped unless --all.
  Grade 3 and below  FAIL: any decimal number (0.5, QR 1.25), the words decimal / decimal point, any percentage.
  Grade 4            FAIL: thousandths (3 decimal places, "thousandth"), percentages.
                     WARN: bare decimal + - x / (5.NBT.B.7) outside money (QR) and measures (4.MD.A.2 allows those).
  Grade 5            FAIL: percentages (6.RP.A.3c is Grade 6).
"""
import json, re, sys

sys.path.insert(0, '.')

# Grade 3 lessons now taught in Grade 4 (copied in on the G4 calendar), Grade 4 lessons now taught in Grade 5
TAUGHT_IN = {i: 'G4' for i in [
    'G3_Tenths_as_fractions', 'G3_Tenths_as_decimals', 'G3_Tenths_on_a_place_value_chart', 'G3_Tenths_on_a_number_line',
    'G3_Hundredths_as_fractions', 'G3_Hundredths_as_decimals', 'G3_Hundredths_on_a_place_value_chart',
    'G3_Halves_and_quarters_as_decimals', 'G3_Compare_decimals', 'G3_Order_decimals', 'G3_Write_money_using_decimals']}
TAUGHT_IN.update({i: 'G5' for i in [
    'G4_Use_known_facts_to_add_and_subtract_decimals_within_1', 'G4_Complements_to_1', 'G4_Add_and_subtract_decimals_across_1',
    'G4_Add_decimals_with_different_numbers_of_decimal_places', 'G4_Subtract_decimals_with_different_numbers_of_decimal_places',
    'G4_Efficient_strategies_for_adding_and_subtracting_decimals', 'G4_Decimal_sequences',
    'G4_Multiply_and_divide_decimals_missing_values', 'G4_Order_and_compare_any_decimals_with_up_to_3_decimal_places']})
# kept as files, on no calendar any more (27 Nov): not checked unless --all
PARKED = {
    'G3_Divide_a_1digit_number_by_10', 'G3_Divide_a_2digit_number_by_10', 'G3_Divide_a_1_or_2digit_number_by_100',
    'G3_Make_a_whole_with_tenths', 'G3_Make_a_whole_with_hundredths', 'G3_Partition_decimals', 'G3_Flexibly_partition_decimals',
    'G3_Round_to_the_nearest_whole_number',
    'G4_Thousandths_as_fractions', 'G4_Thousandths_as_decimals', 'G4_Thousandths_on_a_place_value_chart',
    'G4_Order_and_compare_decimals_same_number_of_decimal_places', 'G4_Round_to_the_nearest_whole_number',
    'G4_Round_to_1_decimal_place', 'G4_Understand_percentages', 'G4_Percentages_as_fractions', 'G4_Percentages_as_decimals',
    'G4_Equivalent_fractions_decimals_and_percentages', 'G4_Add_decimals_with_the_same_number_of_decimal_places',
    'G4_Subtract_decimals_with_the_same_number_of_decimal_places',
    'G5_Understand_percentages', 'G5_Fractions_to_percentages', 'G5_Equivalent_fractions_decimals_and_percentages',
    'G5_Order_fractions_decimals_and_percentages', 'G5_Percentage_of_an_amount_one_step',
    'G5_Percentage_of_an_amount_multi_step', 'G5_Percentages_missing_values', 'G5_Pie_charts_with_percentages',
}
STU = ('warm4', 'warm', 'prereq', 'intro', 'ido', 'wedo', 'youdo', 'exit')
SKIP_KEY = re.compile(r'guide|notes?$|strand|when|img|tools?$|^calc$|^stars$|^wide$')
DEC = re.compile(r'(?<![\w.,:/#=(\-])\d*\.\d+(?![\w.])')
PCT = re.compile(r'\d\s*%|\bper ?cent', re.I)
DECWORD = re.compile(r'\bdecimals?\b|\bdecimal point\b', re.I)
THOU = re.compile(r'(?<![\w.,])\d*\.\d{3}(?!\d)|\bthousandths?\b', re.I)
OPS = re.compile(r'(?<![\w.])(\d*\.\d+)\s*[+−×÷\-]\s*\d|\d\s*[+−×÷\-]\s*(\d*\.\d+)(?![\w.])')


def gk(g):
    g = str(g or '')
    return 'PK' if g.upper().startswith('PK') else 'K' if g.upper().startswith('K') else g.replace('Grade ', 'G')


def gnum(g): return {'PK': -1, 'K': 0}.get(g, int(g[1:]) if g[1:].isdigit() else 5)


def clean(s):
    pics = ' '.join(re.findall(r'<text[^>]*>([^<]*)</text>', s))
    s = re.sub(r'<svg.*?</svg>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s) + ' ' + pics
    s = re.sub(r'\b\d{1,2}:\d{2}\b', ' ', s)                       # times 8:10
    s = re.sub(r'&[a-z]+;', ' ', s)
    return s


def walk(v, path=''):
    if isinstance(v, dict):
        for k, x in v.items():
            if SKIP_KEY.search(str(k)): continue
            yield from walk(x, f'{path}.{k}')
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v): yield from walk(x, f'{path}[{i}]')
    elif isinstance(v, str):
        yield path, v


def check(L):
    g = TAUGHT_IN.get(L['id'], gk(L.get('grade')))
    n = gnum(g)
    out = []
    for sec in STU:
        if sec not in L: continue
        for p, s in walk(L[sec], sec):
            t = clean(s)
            if n <= 3:
                for rx, why in ((DEC, 'decimal number'), (DECWORD, 'the word decimal'), (PCT, 'percentage')):
                    m = rx.search(t)
                    if m: out.append(('FAIL', p, f'{why} "{m.group(0)}" before Grade 4', t)); break
            elif n == 4:
                m = PCT.search(t) or THOU.search(t)
                if m: out.append(('FAIL', p, f'{"percentage" if "%" in m.group(0) or "cent" in m.group(0).lower() else "thousandths"} "{m.group(0)}" in Grade 4', t))
                else:
                    m = OPS.search(t)
                    if m and not re.search(r'QR|\b(cm|mm|m|km|kg|g|L|mL|ml|l|lb|oz|in|ft)\b', t):
                        out.append(('WARN', p, f'decimal calculation "{m.group(0)}" (5.NBT.B.7) outside money or measures in Grade 4', t))
            else:
                m = PCT.search(t)
                if m: out.append(('FAIL', p, f'percentage "{m.group(0)}" (Grade 6)', t))
    return g, out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    every, quiet = '--all' in sys.argv, '-q' in sys.argv
    import lessons
    fails = warns = nles = 0
    for L in lessons.LESSONS:
        if args and L['id'] not in args: continue
        if not args and not every and L['id'] in PARKED: continue
        g, out = check(L)
        if not out: continue
        nles += 1
        f = sum(1 for x in out if x[0] == 'FAIL'); w = len(out) - f
        fails += f; warns += w
        print(f'{"FAIL" if f else "WARN"} {L["id"]} (taught in {g}): {f} FAIL, {w} WARN')
        if not quiet:
            for lv, p, why, t in out[:12]:
                print(f'   {lv} {p}: {why} :: {re.sub(r"\s+", " ", t).strip()[:110]}')
    print(f'check_decimals: {nles} lessons with findings, {fails} FAIL, {warns} WARN')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
