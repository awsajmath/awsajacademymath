cd /home/user/awsajacademymath
for s in $(python3 -c "import json;print(' '.join(json.load(open('lessons/_kit/card_text_k3.json'))))"); do [ "$s" = g1-o-clock-and-half-past ] && continue; git show origin/main:lessons/$s/index.html > lessons/$s/index.html; done
python3 - <<'P'
a='It is half past <span class="jbox" data-an="6" style="--js:clamp(85px, 1.75em, 170px)"><span class="jd"><span class="kd ans">6</span>'
import subprocess
t=subprocess.run(['git','show','origin/main:lessons/g1-o-clock-and-half-past/index.html'],capture_output=True,text=True).stdout
assert t.count(a)==1
open('lessons/g1-o-clock-and-half-past/index.html','w').write(t.replace(a,a.replace('data-an="6"','data-an="2"').replace('ans">6<','ans">2<')))
P
python3 lessons/_kit/card_text_k3.py apply | tail -1; python3 lessons/_kit/card_text_k3.py check | tail -2
