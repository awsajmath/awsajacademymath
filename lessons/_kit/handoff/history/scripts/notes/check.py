import sys, re, json, html
sys.path.insert(0, '.')
from lessons import LESSONS
SPEC = {"numberline","hundred","tenframe","counters","multchart","pvchart","barmodel","partwhole","fractionbar","array","equalgroups","clock","coins","rekenrek","numbertrack","bundles","grid"}
IDS = ["PK_1_more","K_Count_from_50_to_100","G1_Count_on_to_120","G2_The_3_times_table","G3_Understand_improper_fractions","G4_Multiples","G5_Solve_multi_step_problems"]
BAD = re.compile(r"—|–|\b(pig|hog|ham|pork|lard|sow|bacon)\b", re.I)
by = {L["id"]: L for L in LESSONS}
ok = True
for i in IDS:
    L = by[i]; n = 0
    for part in ("prereq","ido","wedo","youdo","exit"):
        for k, p in enumerate(L[part]):
            g = p.get("guide", "")
            has = all(h in g for h in ("<h4>Introduce</h4>", "<h4>How to do it</h4><ol>", 'class="gtools"'))
            m = re.search(r'data-tools="([^"]*)"', g)
            tools = json.loads(html.unescape(m.group(1))) if m else []
            keys = [t["k"] for t in tools]
            if not has or not (1 <= len(tools) <= 3) or set(keys) - SPEC:
                ok = False; print("FAIL", i, part, k, has, keys)
            if BAD.search(g): ok = False; print("BADWORD", i, part, k)
            n += 1
    print(i, n, "problems ok")
print("ALL OK" if ok else "PROBLEMS")
