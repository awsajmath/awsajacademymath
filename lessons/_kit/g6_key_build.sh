#!/bin/bash
# Rebuild the three G5 key lessons with G6 content (percent bar, ratio table, one-step equations) and all their files.
#   bash lessons/_kit/g6_key_build.sh
set -e
cd "$(dirname "$0")"
S="g5-find-a-percent-of-a-number-with-a-percent-bar g5-solve-ratio-problems-with-a-ratio-table g5-solve-one-step-equations-with-a-bar-model"
for id in G5_Find_a_percent_of_a_number_with_a_percent_bar G5_Solve_ratio_problems_with_a_ratio_table G5_Solve_one_step_equations_with_a_bar_model; do
  python3 render_site.py $id | tail -2 | head -1
done
python3 g6_key_words.py
python3 students_say.py apply $S >/dev/null && python3 students_say.py check $S
python3 tier23.py apply $S >/dev/null && python3 tier23.py check $S
python3 g6_key_guide3.py
(cd ../.. && python3 lessons/guide3/check_guide3.py $(for s in $S; do echo lessons/guide3/$s.json; done) | tail -1)
python3 g6_key_keys.py
python3 - <<'PY'
import json, os, sys
sys.path.insert(0, '.')
import materials_build as M
tn = M.tool_names(); idx = json.load(open('materials/index.json'))
for s in ['g5-find-a-percent-of-a-number-with-a-percent-bar', 'g5-solve-ratio-problems-with-a-ratio-table', 'g5-solve-one-step-equations-with-a-bar-model']:
    r = M.lesson_json(os.path.join(M.ROOT, 'lessons', s, 'index.html'), tn)
    with open(f'materials/{s}.json', 'w') as f: json.dump(r, f, indent=1, ensure_ascii=False); f.write('\n')
    idx['lessons'][s] = {'title': r['title'], 'grade': r['grade'], 'manipulatives': r['manipulatives']}
with open('materials/index.json', 'w') as f: json.dump(idx, f, indent=1, ensure_ascii=False); f.write('\n')
print('materials: 3 lessons')
PY
for p in G5_Find_a_percent G5_Solve_ratio_problems_with G5_Solve_one_step_equations_with; do python3 render_group.py $p | tail -1; done
rm -f ../index.json.lock
