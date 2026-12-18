#!/usr/bin/env python3
"""Class echo (students_say/) and Tier 2-3 (tier23/) lines for the three G5 key lessons with G6 content
(percent bar, ratio table, one-step equations). The lines are made from the lesson defs' own numbers, one per
problem in slide order (warm-up 1-4, check 5-7, Learn, I Do, We Do, You Do, Exit), then written with the usual tools:

    python3 lessons/_kit/g6_key_words.py          # writes the JSON files, then run students_say.py / tier23.py apply + check
"""
import json, os, sys
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT)
import students_say as S
import lessons  # noqa: F401  (loads every def first)
PC = sys.modules['defs.g5_find_a_percent_of_a_number_with_a_percent_bar']
RT = sys.modules['defs.g5_solve_ratio_problems_with_a_ratio_table']
EQ = sys.modules['defs.g5_solve_one_step_equations_with_a_bar_model']
from defs._g6_key import fmt
import tiny_names as TN
# the find-the-mistake problem of each lesson (You Do 9) has a local name (tiny_names.json)
def who(L): return TN.lesson_name(L['slug'], 'youdo-8')


# ---------------------------------------------------------------- percents
def pc_say(total, pct):
    if pct in (25, 75):
        e = total // 4; k = pct // 25
        return (f"25% is *1 of 4 equal parts*. | {fmt(total)} ÷ 4 = [{fmt(e)}]. / {pct}% of {fmt(total)} = [{fmt(e * k)}].")
    e = PC.val(total, 10); k = pct // 10
    if k == 1:
        return f"100% is {fmt(total)}. / *10% is ÷ 10*. | {fmt(total)} ÷ 10 = [{fmt(e)}]. / 10% of {fmt(total)} = [{fmt(e)}]."
    return f"100% is {fmt(total)}. / *Find 10% first*: [{fmt(e)}]. | {pct}% is {k} parts. / {pct}% of {fmt(total)} = [{fmt(PC.val(total, pct))}]."


def pc_tier(total, pct):
    if pct in (25, 75):
        return f"Prerequisite first: {fmt(total)} ÷ 4 with the bar model tool (4 equal parts). Then the student colors {pct // 25} part{'s' if pct > 25 else ''}."
    if pct == 10:
        return f"Prerequisite first: {fmt(total)} ÷ 10 on a place value chart. Then the student writes it in one part."
    return f"Give the first step: 10% = {fmt(PC.val(total, 10))} is written in every part. Student colors {pct // 10} parts and adds."


PC_LINES = [
    ("Divide by 10: / *one place right*. | 60 ÷ 10 = [6].", "Prerequisite first: 6 tens on a place value chart. Move them one place right."),
    ("3 *groups* of 8. | 3 × 8 = [24].", "Smaller: 3 × 2 and 3 × 6 first, then add them."),
    ("Divide by 10: / *one place right*. | 450 ÷ 10 = [45].", "Prerequisite first: 45 tens is 450. Student moves the digits one place right on a place value chart."),
    ("Half is *2 equal parts*. | Half of 30 is 15. / Half of 36 = [18].", "Smaller: half of 30 and half of 6 first, then add them."),
    ("Divide by 10: / *one place right*. | 90 ÷ 10 = [9].", "Prerequisite first: 9 tens on a place value chart. Move them one place right."),
    ("4 *groups* of 7. | 4 × 7 = [28].", "Smaller: double 7 is 14, then double 14."),
    ("Divide is *sharing equally*. | 8 tens ÷ 4 = 2 tens. / 80 ÷ 4 = [20].", "Smaller: 8 ÷ 4 first. Then 8 tens ÷ 4."),
    ("100% is *the whole*. / Find 10% first. | 80 ÷ 10 = [8]. / 30% of 80 = [24].", "Act it out: fold a paper strip into 10 parts, write 8 in each part, color 3 parts."),
]


def pc_all():
    L = PC.L
    say = [a for a, _ in PC_LINES]; tier = [b for _, b in PC_LINES]
    probs = [(60, 10), (50, 40), (80, 25), (70, 20), (40, 60), (200, 90), (36, 25),
             (90, 10), (50, 30), (120, 20), (60, 75), (120, 70), (350, 80), (60, 20), (40, 75), None, (90, 30), (60, 25)]
    for p in probs:
        if p is None:
            say.append(f"*10% is ÷ 10*. / It is not always 10. | 50 ÷ 10 = [5]. / {who(PC.L)} is [wrong].")
            tier.append("Pair it: student finds 10% of 100 and 10% of 50, then says which one is 10.")
        else:
            say.append(pc_say(*p)); tier.append(pc_tier(*p))
    return say, tier


# ---------------------------------------------------------------- ratios
def one(n, name):
    return RT.one(n, name)


def r_say(r):
    base = (r.a, r.b)[r.row]; other = (r.b, r.a)[r.row]
    return (f"For every {one(r.a, r.names[0])}, / there are {one(r.b, r.names[1])}. / *Same × both rows*. | "
            f"{base} × [{r.k}] = {r.known}. / {other} × {r.k} = [{fmt(r.ans)}].")


def r_tier(r):
    base = (r.a, r.b)[r.row]
    return f"Give the first step: the × is written ({base} × {r.k} = {r.known}). Student does the same to the other row."


RT_LINES = [
    ("3 *groups* of 6. | 3 × 6 = [18].", "Smaller: 3 × 3 first, then double it."),
    ("4 × is *double, double*. | Double 7 is 14. / 4 × 7 = [28].", "Smaller: 2 × 7 first, then double it."),
    ("Divide *undoes* multiply. | 3 × 8 = 24, / so 24 ÷ 3 = [8].", "Prerequisite first: count by 3 to 24 with the multiplication chart."),
    ("Each jump is *+ 5*. | 5, 10, 15, [20].", "Pattern first: count by 5 on a number line to 20."),
    ("2 *groups* of 4. | 2 × 4 = [8].", "Smaller: 4 + 4 first."),
    ("How many 3s / make 15? | 3 × [5] = 15.", "Prerequisite first: count by 3 to 15 on the multiplication chart."),
    ("5 *groups* of 6. | 5 × 6 = [30].", "Smaller: 5 × 3, then double it."),
    ("For every 2 cups of juice, / there are 3 cups of water. / *Same × both rows*. | 2 × 3 = 6. / 3 × 3 = [9].", "Act it out: build 3 groups of 2 blue and 3 orange cubes. Count each color."),
]


def rt_all():
    say = [a for a, _ in RT_LINES]; tier = [b for _, b in RT_LINES]
    for r in [RT.I1, RT.I2, RT.I3, RT.W1, RT.W2, RT.W3, RT.W4] + RT.Y[:6] + [RT.Y7, RT.Y8]:
        say.append(r_say(r)); tier.append(r_tier(r))
    say.append(f"*Multiply*, do not add. / 2 × 2 = 4. | 3 × 2 = [6]. / 4 to 6. {who(RT.L)} is [wrong].")
    tier.append("Pair it: student builds 2 to 3 with cubes, then doubles it, and compares with 4 to 5.")
    for r in [RT.E1, RT.E2]:
        say.append(r_say(r)); tier.append(r_tier(r))
    return say, tier


# ---------------------------------------------------------------- equations
INV = {"+": "Subtract *undoes* add.", "−": "Add *undoes* subtract.", "×": "Divide *undoes* multiply.", "÷": "Multiply *undoes* divide."}


def e_say(e):
    whole = fmt(e.b) if e.op in "+×" else "n"
    return f"{whole} is the whole. / {INV[e.op]} | {e.inv()} = [{fmt(e.n)}]. / Check: {e.check()}."


def e_tier(e):
    if e.op in "+−":
        return f"Give the first step: the bar is drawn with the whole and the parts. Student writes {e.inv()} and solves."
    return f"Prerequisite first: {fmt(e.b * e.a if e.op == '÷' else e.b)} ÷ {e.a} or {e.b} × {e.a} on the multiplication chart. Then the bar."


EQ_LINES = [
    ("Back to 10, / then 1 more. | 15 − 6 = [9].", "Smaller: 15 − 5 first, then take 1 more."),
    ("Divide *undoes* multiply. | 6 × 7 = 42, / so 42 ÷ 6 = [7].", "Prerequisite first: count by 6 to 42 on the multiplication chart."),
    ("20 is the whole. / *Subtract* the part. | 20 − 8 = [12].", "Give the first step: the bar is drawn, 20 on top, 8 and ? under it."),
    ("Do the *rule* / to the input. | 6 × 4 = [24].", "Smaller: 6 × 2 first, then double it."),
    ("Subtract *undoes* add. | The inverse of + 5 / is [− 5].", "Act it out: add 5 counters, then take 5 away. Back where you started."),
    ("Divide *undoes* multiply. | The inverse of × 4 / is [÷ 4].", "Act it out: make 4 groups of 3, then share them back into 4."),
    ("14 is the whole. / *Subtract* the part. | 14 − 6 = [8].", "Give the first step: the bar is drawn, 14 on top, 6 and ? under it."),
    ("The pans *balance*. / Take 3 off both sides. | 8 − 3 = [5]. / Check: 5 + 3 = 8.", "Act it out: cube balance with 1 cube and 3 counters against 8 counters. Take 3 off both sides."),
]


def eq_all():
    say = [a for a, _ in EQ_LINES]; tier = [b for _, b in EQ_LINES]
    for e in EQ.I + EQ.W + EQ.Y + [EQ.Y7, EQ.Y8]:
        say.append(e_say(e)); tier.append(e_tier(e))
    say.append(f"*Put it back in*. / 16 + 6 is not 10. | 10 − 6 = [4]. / {who(EQ.L)} is [wrong].")
    tier.append(f"Pair it: student checks {who(EQ.L)}'s 16 and their own 4 by putting each back in.")
    for e in EQ.X:
        say.append(e_say(e)); tier.append(e_tier(e))
    return say, tier


def order(slug, L):
    """the def index (warm-up, check, Learn, I Do, We Do, You Do, Exit in def order) of each problem as students_say.py
    lists them (slide order: the You Do problems on slides come first, the rest sit on the Extra Practice slides)."""
    import html as H, re
    page = open(os.path.join(KIT, '..', slug, 'index.html'), encoding='utf-8').read()
    secs = re.findall(r'<section data-sec="([^"]*)"(.*?)</section>', page, re.S)
    prompt = lambda b: (lambda m: H.unescape(re.sub('<[^>]+>', '', m.group(1))).strip() if m else '')(re.search(r'<div class="prompt">(.*?)</div>', b))
    base = {'warm4': 0}; k = len(L['warm4']); base['prereq'] = k; k += len(L['prereq']); base['learn'] = k; k += 1
    lookup = {}
    for sec in ('ido', 'wedo', 'youdo', 'exit'):
        base[sec] = k
        for i, d in enumerate(L[sec]):
            lookup[re.sub(r'^★+\s*', '', d['prompt'].strip())] = k + i
        k += len(L[sec])
    out = []
    for pr in S.problems(slug):
        lab, n = pr['label'], pr['slides'][0]
        if lab.startswith('Warm-up'): out.append(int(lab.split()[-1]) - 1)
        elif lab.startswith('Check'): out.append(base['prereq'] + int(lab.split()[-1]) - len(L['warm4']) - 1)
        elif lab.startswith('Exit'): out.append(base['exit'] + int(lab.split()[-1]) - 1)
        else:
            t = re.sub(r'^★+\s*', '', prompt(secs[n - 1][1]))
            out.append(lookup[t] if t in lookup else base['learn'])
    assert sorted(out) == list(range(k)), (slug, out)
    return out


def write(slug, say, tier, L):
    probs = list(S.problems(slug))
    idx = order(slug, L)
    assert len(probs) == len(say) == len(tier), (slug, len(probs), len(say), len(tier))
    json.dump({"slug": slug, "scripts": {p['key']: say[i] for p, i in zip(probs, idx)}},
              open(os.path.join(KIT, 'students_say', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({"slug": slug, "lines": {p['key']: tier[i] for p, i in zip(probs, idx)}},
              open(os.path.join(KIT, 'tier23', slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(say))


if __name__ == '__main__':
    write(PC.L['slug'], *pc_all(), PC.L)
    write(RT.L['slug'], *rt_all(), RT.L)
    write(EQ.L['slug'], *eq_all(), EQ.L)
