"""A mixed review day (Tim, 26 Dec 2026, second audit #44): 8 new problems from 4 old lessons, 2 from each, instead of the
same old lesson a second time. Problems 1 to 4 are done together, one from each lesson; 5 to 8 are done alone, in another
order, so students choose the method each time. Not a lesson (the leading underscore keeps it from auto-loading).

    L = day(1, "Grade 3", [P(...) x 8])

One problem is written once (P): from it come the slide, the sheet, the teacher note, the support card, the 3 Best tools,
the written Steps and the Class echo, all with the problem's own numbers. mixed_review_parts.py writes the word files.
L['review'] = True tells render_html, render_sheet_weasy and render_site that the day has only these 8 problems."""
from lessons import _gd


def P(src, prompt, a, tools, goal, steps, why, say, wrong, hands, draw, svg="", work="", ask="What do we need to find?", keep=None, **kw):
    """src: the title of the old lesson. a: the answer. tools: the 3 Best tools. goal/steps/why/say: the written Steps (the last
    line of say is the answer line). wrong: the mistake to watch for. hands / draw: the support card. ask: what the teacher asks
    first, so students pick the method. keep: the picture of each written step (see below)."""
    assert len(say) == 3 and 2 <= len(steps) <= 4 and len(tools) == 3, prompt
    p = dict(prompt=prompt, svg=svg, work=work, a=a, multistep=False, **kw)
    if not svg: p.pop("svg")
    p["guide"] = _gd(intro=f"In this problem we find {goal}.", point=why, steps=steps, ell=f"Say it: “{say[-1]}”",
                     tier2=hands[0], watch=wrong, tools=tools, best=tools,
                     support=dict(concrete=hands, visual=draw, say=f"“{say[0]}”", tools=tools[:2], concrete_tool=tools[1], visual_tool=tools[0]))
    p["_r"] = dict(src=src, ask=ask, wrong=wrong, steps=dict(goal=f"We find: {goal}.", steps=steps, why=why, say=say, answer=say[-1]))
    if keep: assert len(keep) == len(steps), prompt; p["_r"]["steps"]["keep"] = keep
    return p


# ---------------------------------------- the pictures of the written Steps (keep=[one for each step] of a problem)
# The kinds are in player/cpa_types.js ("GAPS G4-G5", GH.*). None: the player draws the step by itself (look at it: it must fit).
OWN = {"k": "own"}                                    # the slide's own picture
DONE = {"k": "own", "marks": []}                 # the slide's own picture, finished: show_pics/review_marks.js puts the answer in it
def with_eq(pic, *rows, h=230): return [dict(pic, h=h) if pic["k"] == "own" else pic, {"k": "eq", "rows": list(rows)}]
def bar_n(n, each, lab, top): return {"k": "bar", "rows": [{"n": [n, each, str(lab)], "top": str(top)}]}
def bar_p(parts, top): return {"k": "bar", "rows": [{"parts": [[v, str(l), c] for (v, l), c in zip(parts, "obgpr")], "top": str(top)}]}


def col_pics(op, a, b):
    """a + b or a - b in columns, one picture for each place, ones first: the exchange and the digits so far."""
    A, B, r = [int(x) for x in str(a)[::-1]], [int(x) for x in str(b)[::-1]] + [0] * 9, str(a + b if op == "+" else a - b)
    out, ex, ca, A = [], {}, {}, A + [0] * (len(r) - len(A))
    for i in range(len(r)):
        if op == "+":
            s = A[i] + B[i] + int(ca.get(i, 0))
            if s > 9 and i + 1 < len(r): ca[i + 1] = "1"
        elif A[i] < B[i]:
            j = i + 1
            while A[j] == 0: j += 1
            while j > i: A[j] -= 1; A[j - 1] += 10; ex[j] = str(A[j]); ex[j - 1] = str(A[j - 1]); j -= 1
        p = {"k": "col", "op": "+" if op == "+" else "−", "rows": [str(a), str(b)], "heads": True, "hi": [i], "ans": "_" * (len(r) - 1 - i) + r[len(r) - 1 - i:]}
        if ex: p["ex"] = {str(k): v for k, v in ex.items()}
        if ca: p["carry"] = {str(k): v for k, v in ca.items()}
        out.append(p)
    return out


def day(n, grade, ps, ccss, tools=("multchart", "grid", "numberline", "barmodel")):
    assert len(ps) == 8
    a, b = [p["_r"]["src"] for p in ps[:4]], [p["_r"]["src"] for p in ps[4:]]
    assert len(set(a)) == 4 and sorted(a) == sorted(b) and a != b, (n, a, b)     # 4 lessons, 2 problems each, another order
    for p in ps[4:]: p["stars"] = 1
    g = "K" if grade.startswith("K") else "G" + grade[-1]
    guide = {"Title": "<h4>Mixed review</h4><p>8 new problems from 4 old lessons. Do 1 to 4 together. Students do 5 to 8 alone.</p>"
             "<h4>Ask first, every time</h4><p>“What do we need to find? What can we do to find it?” Do not name the old lesson before students choose.</p>"
             "<h4>The 4 old lessons</h4><ol>" + "".join(f"<li>{s}: problems {i + 1} and {5 + b.index(s)}</li>" for i, s in enumerate(a)) + "</ol>"
             "<h4>After problem 8</h4><p>If many students miss the 2 problems from one lesson, teach that lesson again.</p>"}
    return dict(id=f"{g}_Mixed_review_{n}", slug=f"{g.lower()}-mixed-review-{n}", grade=grade, title=f"Mixed review {n}",
                ican="I can choose how to solve a problem.", ccss=ccss, wrm="", review=True, review_src=a,
                student_intro="In this lesson we will solve 8 new problems. We choose how to solve each one.",
                tools=list(tools), warm=[], warm4=[], prereq=[], ido=[], exit=[],
                intro=dict(vocab=[], rule="", stem=""), wedo=ps[:4], youdo=ps[4:], guide=guide)
