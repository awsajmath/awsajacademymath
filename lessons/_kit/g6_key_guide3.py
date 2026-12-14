#!/usr/bin/env python3
"""guide3 (SAY / ASK / LOOK FOR per slide) for the three G5 key lessons with G6 content. The LOOK FOR "right" line is
the slide's own answer (read the same way check_guide3.py reads it); SAY, ASK and the mistake come from the defs'
numbers. Run after render_site.py, then:  python3 lessons/guide3/check_guide3.py <slug>

    python3 lessons/_kit/g6_key_guide3.py
"""
import html, json, os, re, sys
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT)
ROOT = os.path.abspath(os.path.join(KIT, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'lessons', 'guide3'))
import check_guide3 as C
import lessons  # noqa: F401
PC = sys.modules['defs.g5_find_a_percent_of_a_number_with_a_percent_bar']
RT = sys.modules['defs.g5_solve_ratio_problems_with_a_ratio_table']
EQ = sys.modules['defs.g5_solve_one_step_equations_with_a_bar_model']
from defs._g6_key import fmt


def prompts(slug):
    s = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    out = []
    for sec, body in re.findall(r'<section data-sec="([^"]*)"(.*?)</section>', s, re.S):
        bar = re.search(r'<div class="bar"[^>]*><span>(.*?)</span>', body)
        pr = re.search(r'<div class="prompt">(.*?)</div>', body)
        out.append((sec, html.unescape(bar.group(1)) if bar else '', html.unescape(re.sub('<[^>]+>', '', pr.group(1))).strip() if pr else ''))
    return out


def strip_stars(t):
    return re.sub(r'^★+\s*', '', t)


def right_for(sl):
    if not sl['answers']: return None
    if sl['multi']: return ' · '.join(f'{lab}: {a}' for lab, a in sl['answers'])
    return sl['answers'][0][1]


def build(slug, fixed, per_prompt, mood):
    """fixed: {section bar label: (say, ask, mistake)}; per_prompt: {prompt: (ask, mistake)}; mood(sec) -> say line."""
    slides = C.read_slides(slug)
    out = []
    for n, ((sec, bar, pr), sl) in enumerate(zip(prompts(slug), slides), 1):
        key = strip_stars(pr)
        if key in per_prompt:
            ask, mis = per_prompt[key]; say = mood(sec, bar)
        else:
            say, ask, mis = fixed[bar or sec]
        right = right_for(sl) or fixed.get(('right', bar or sec), 'Students repeat it.')
        out.append({"n": n, "say": say, "ask": ask, "look_for": {"right": right, "mistake": mis}})
    json.dump({"slug": slug, "slides": out}, open(os.path.join(ROOT, 'lessons', 'guide3', slug + '.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(slug, len(out))


def mood(name):
    def m(sec, bar):
        return {"I Do": "Watch me use the " + name + ".", "We Do": "Work it out with your partner.",
                "You Do": "Use the " + name + " on your own.", "Extra Practice": "Use the " + name + " on your own."}.get(
            bar if bar == "Extra Practice" else sec, "Use the " + name + ".")
    return m


def common(today, wq, wm, cq, cm, learn_say, learn_ask, learn_right, learn_mis, yq, ym, xq, xm):
    return {
        "Title": ("Today " + today + ".", "What do you think a key word in our title means?", "Says a word from an earlier lesson."),
        ("right", "Title"): "Students say the I can line.",
        "Warm-up": ("Do the 4 warm-up boxes on your own.", wq, wm),
        "Warm-up answers": ("Let's check the warm-up answers.", wq, wm),
        "Where we are": ("Today " + today + ".", "What did we learn last lesson?", "Names today's lesson, not last lesson."),
        ("right", "Where we are"): "Names last lesson's topic.",
        "Check: what do I already know?": ("Do the 3 check problems on your own.", cq, cm),
        "Check answers": ("Let's check the answers together.", cq, cm),
        "Let's learn": (learn_say, learn_ask, learn_mis),
        ("right", "Let's learn"): learn_right,
        "You Do answers": ("Let's check your answers.", yq, ym),
        "Exit ticket": ("Do the exit ticket on your own.", xq, xm),
    }


def pc():
    L = PC.L
    fixed = common("we find a percent of a number with a percent bar",
                   "What is 450 ÷ 10?", "Writes 4,500 for 450 ÷ 10: multiplies.",
                   "What is 90 ÷ 10?", "Writes 900 for 90 ÷ 10.",
                   "100% is the whole, so find 10% first and count the parts.", "How many parts make 30%?",
                   "3 parts of 8: 24.", "Stops at 10% and says 8.",
                   "What did you find first for 70% of 120?", "Writes 12 for 70% of 120: stops at 10%.",
                   "What is 10% of 90?", "Writes 9 for 30% of 90: stops at 10%.")
    pp = {}
    for d in L['ido'] + L['wedo'] + L['youdo'] + L['exit']:
        pr = strip_stars(d['prompt'])
        m = re.search(r'Find (\d+)% of (?:QR )?([\d,]+)', pr)
        if m:
            pct, tot = int(m.group(1)), int(m.group(2).replace(',', ''))
        elif 'shirt' in pr: pct, tot = 20, 60
        elif '75% walk' in pr: pct, tot = 75, 40
        else:
            pp[pr] = ("What is 50 ÷ 10?", "Circles True: thinks 10% is always 10."); continue
        if pct in (25, 75):
            pp[pr] = (f"What is {fmt(tot)} ÷ 4?", f"Writes {fmt(PC.val(tot, 10))}: finds 10%, not 25%.")
        elif pct == 10:
            pp[pr] = (f"What is {fmt(tot)} ÷ 10?", "Writes 10: thinks 10% is always 10.")
        else:
            pp[pr] = (f"How many 10% parts make {pct}%?", f"Writes {fmt(PC.val(tot, 10))}: stops at one part.")
    build(L['slug'], fixed, pp, mood("percent bar"))


def rt():
    L = RT.L
    fixed = common("we solve ratio problems with a ratio table",
                   "What is 4 × 7?", "Writes 11 for 4 × 7: adds.",
                   "3 times what is 15?", "Writes 12 for 3 × ? = 15: subtracts.",
                   "For every 2 cups of juice, there are 3 cups of water.", "What do we do to both rows?",
                   "Multiply both rows by 3: 6 and 9.", "Adds 2 to both rows: 4 and 5.",
                   "What did you multiply by for 20 blue?", "Adds 16 to 7 instead of multiplying by 5.",
                   "What did you multiply 3 by?", "Adds 12 to 4: writes 16.")
    objs = [RT.I1, RT.I2, RT.I3, RT.W1, RT.W2, RT.W3, RT.W4] + RT.Y[:6] + [RT.Y7, RT.Y8, RT.E1, RT.E2]
    pp = {}
    for d, r in zip(L['ido'] + L['wedo'] + L['youdo'][:8] + L['exit'], objs):
        base = (r.a, r.b)[r.row]; other = (r.b, r.a)[r.row]
        pp[strip_stars(d['prompt'])] = (f"What did we do to {base} to get {r.known}?",
                                         f"Adds {r.known - base} to {other}: writes {other + r.known - base}.")
    pp[strip_stars(L['youdo'][8]['prompt'])] = ("What is 2 × 2, and 3 × 2?", "Circles True: thinks adding 2 keeps the ratio.")
    build(L['slug'], fixed, pp, mood("ratio table"))


def eq():
    L = EQ.L
    fixed = common("we solve one-step equations with a bar model",
                   "What is 42 ÷ 6?", "Writes 36 for 42 ÷ 6: subtracts.",
                   "What is the inverse of × 4?", "Says − 4 for the inverse of × 4.",
                   "The balance is level, so take 3 off both sides.", "What is n?",
                   "n = 5 (check: 5 + 3 = 8).", "Adds 3 and says n = 11.",
                   "How did you check n − 8 = 17?", "Writes n = 9 for n − 8 = 17: subtracts.",
                   "How did you check your answer?", "Writes n = 29 for n + 9 = 20: adds.")
    objs = EQ.I + EQ.W + EQ.Y + [EQ.Y7, EQ.Y8] + EQ.X
    pp = {}
    for d, e in zip(L['ido'] + L['wedo'] + L['youdo'][:8] + L['exit'], objs):
        wrong = {"+": e.b + e.a, "×": e.b * e.a, "−": e.b - e.a, "÷": e.b // e.a if e.b % e.a == 0 else e.b}[e.op]
        whole = fmt(e.b) if e.op in "+×" else "n"
        pp[strip_stars(d['prompt'])] = (f"Is {whole} the whole or a part?", f"Does the same operation, not the inverse: n = {fmt(wrong)}.")
    pp[strip_stars(L['youdo'][8]['prompt'])] = ("Is 16 + 6 = 10?", "Circles True: does not put 16 back in.")
    build(L['slug'], fixed, pp, mood("bar model"))


if __name__ == '__main__':
    pc(); rt(); eq()
