#!/usr/bin/env python3
"""A unit assessment for a pacing that now teaches the same lessons as another pacing: the other one's checked papers, with
this pacing's name, color and weeks. No question changes, so its answers, help and level words stay as they were read.

  python3 lessons/_kit/same_unit_test.py G4.NBT.3 essential priority      (from, to)

Used on 29 Dec 2026: Grade 4 Priority has the 3 big multiplying and dividing lessons in Base Ten now (calendar_june.py).
After it: build_assess_help.py, form_pictures.py, render_unit_test.py --page, publish.py --write."""
import glob, json, os, re, shutil, sys

B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); ROOT = os.path.dirname(os.path.dirname(B))
import render_unit_test as RU
from tests import tracks as T

UID, A, Z = sys.argv[1:4]
D = os.path.join(RU.OUT, RU.slug(UID)); P = os.path.join(D, 'items.json')
raw = open(P, encoding='utf-8').read(); J = json.loads(raw); V = J['versions']
by, tw, _ = T.lessons_by_track(UID); bor = T.borrowed_by_track(UID)
ids = lambda tr: {l.L['id']: l.week for l in by[tr] + bor[tr]}
assert set(ids(A)) == set(ids(Z)) == {x['id'] for x in V[A]['lessons']}, 'the two pacings do not teach the same lessons'
name, color, per = {}, {}, {}
for tr in (A, Z):
    h = open(os.path.join(D, f'{tr}-post.html'), encoding='utf-8').read()
    color[tr], name[tr] = re.search(r'class="trk" style="background:(#\w+)">([^<]+)<', h).groups(); per[tr] = V[tr]['lessons_per_week']
wA, wZ = ids(A), ids(Z)
slug = {T.lesson_slug(l.L): l.L['id'] for l in by[Z] + bor[Z]}


def words(s):
    s = s.replace(f'background:{color[A]}">{name[A]}', f'background:{color[Z]}">{name[Z]}').replace(name[A], name[Z])
    s = s.replace(f'({per[A]} new lessons a week)', f'({per[Z]} new lessons a week)')
    s = re.sub(r'(<a href="\.\./\.\./([a-z0-9-]+)/">[^<]*</a>(?:<br>| )<span style="?color:#555"?>)W\d\d', lambda m: m.group(1) + f'W{wZ[slug[m.group(2)]]:02d}' if m.group(2) in slug else m.group(0), s)
    return re.sub(r'( teaches by )W\d\d', rf'\g<1>W{tw[Z]:02d}', s)


v = json.loads(json.dumps(V[A], ensure_ascii=False).replace(f'-{A}-', f'-{Z}-').replace(f'/{A}-', f'/{Z}-').replace(f'{UID} {A.title()}', f'{UID} {Z.title()}'))
v.update(name=name[Z], lessons_per_week=per[Z], test_week=f'W{tw[Z]:02d}')
for x in v['lessons']: x['week'] = f'W{wZ[x["id"]]:02d}' if isinstance(x['week'], str) else wZ[x['id']]
for f in v['forms'].values():
    for it in f['items']:
        s = it.get('source_lesson') or {}
        if s.get('id') in wZ and s.get('week'): s['week'] = f'W{wZ[s["id"]]:02d}' if isinstance(s['week'], str) else wZ[s['id']]
for x in (v.get('gate') or {}).get('findings') or []: x['msg'] = re.sub(r'\((\w+), W\d\d\)', lambda m: f'({m.group(1)}, W{wZ[m.group(1)]:02d})' if m.group(1) in wZ else m.group(0), x['msg'])
V[Z] = v
for f in glob.glob(os.path.join(D, 'img', f'*-{Z}-*')): os.remove(f)
for f in glob.glob(os.path.join(D, 'img', f'*-{A}-*')): shutil.copy(f, f.replace(f'-{A}-', f'-{Z}-'))
done = []
for f in sorted(glob.glob(os.path.join(D, f'{A}-*.html'))):
    z = f.replace(f'{A}-', f'{Z}-'); s = words(open(f, encoding='utf-8').read()); assert name[A] not in s, f
    open(z, 'w', encoding='utf-8').write(s); shutil.copy(f[:-5] + '.pdf', z[:-5] + '.pdf'); done.append(os.path.relpath(z, ROOT))   # the old print gives reprint its page count
open(P, 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
import fix_box_sums
fix_box_sums.reprint(done)
