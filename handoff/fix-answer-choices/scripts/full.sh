set -x
S=$(cd $(dirname $0) && pwd)
cd $(git -C $S rev-parse --show-toplevel)
python3 lessons/_kit/render_unit_test.py K.G.1 K.MD.2 G1.G.1 G1.MD.4 G2.OA.2 G2.MD.5 G2.MD.4 G3.NF.1 G4.NF.3 G4.OA.1 G5.NBT.1 G5.OA.3 G5.G.1 > $S/rU.log 2>&1
git show 940c9c2c4:lessons/intervention/pathways.json > lessons/intervention/pathways.json
python3 lessons/_kit/render_rung_test.py --strand geometry > $S/rR.log 2>&1
git checkout -- lessons/intervention/pathways.json
git checkout -q old-github/main -- lessons/tests/rung-geometry-pk lessons/tests/rung-geometry-g2 lessons/tests/rung-geometry-g3 lessons/tests/rung-geometry-g4
git clean -fdq lessons/tests/rung-geometry-pk lessons/tests/rung-geometry-g2 lessons/tests/rung-geometry-g3 lessons/tests/rung-geometry-g4
python3 - <<'PY'
import json,subprocess
for g in ['k','g1','g5']:
    p=f'lessons/tests/rung-geometry-{g}/items.json'
    old=json.loads(subprocess.run(['git','show','old-github/main:'+p],capture_output=True,text=True).stdout)
    oldkeys=set(k for f in old['versions']['rung']['forms'].values() for it in f['items'] for k in it)
    d=json.load(open(p))
    for f in d['versions']['rung']['forms'].values():
        for it in f['items']:
            for k in ('answer_line','scoring'):
                if k not in oldkeys: it.pop(k,None)
    json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
PY
python3 lessons/_kit/paper_cutouts.py 8984 k-shape k-mass-and-volume g1-shape g1-time g2-multiplication-and-division-b g2-statistics g2-time g3-fractions g4-decimals-tenths-and-hundredths g4-multiplication-and-division-a g5-place-value g5-projects-taskmaster g5-shape rung-geometry-k rung-geometry-g1 rung-geometry-g5
python3 $S/tidy.py
git clean -fdq lessons/tests/*/img
python3 lessons/_kit/render_unit_test.py --page > /dev/null 2>&1
python3 lessons/_kit/render_rung_test.py --page > /dev/null 2>&1
git checkout old-github/main -- lessons/tests/index.json lessons/tests/layout-units.json
grep -E "^FAIL|^    FAIL|^  FAIL|^Gate" $S/rU.log $S/rR.log
python3 $S/check_choices.py
python3 $S/drift.py | tail -3
echo ALLDONE
