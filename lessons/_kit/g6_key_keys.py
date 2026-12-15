#!/usr/bin/env python3
"""Answer keys for the three G5 key lessons with G6 content (13 Dec, built like area_div_keys.py): the student sheet and the Extra Practice sheet with every
area model filled in and every answer box printed in red, as lessons/<slug>/answers.pdf (sheet pages, then Extra).
The Resources (paperclip) button links it under "This lesson's own files".

  python3 lessons/_kit/g6_key_keys.py"""
import os, sys, shutil, tempfile
os.environ['G6_KEY'] = '1'                     # before the defs load: _g6_key pictures fill every answer
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import render_sheet2
from lessons import LESSONS
from render_test import merge_pdfs

IDS = {'G5_Find_a_percent_of_a_number_with_a_percent_bar': 'g5-find-a-percent-of-a-number-with-a-percent-bar',
       'G5_Solve_ratio_problems_with_a_ratio_table': 'g5-solve-ratio-problems-with-a-ratio-table',
       'G5_Solve_one_step_equations_with_a_bar_model': 'g5-solve-one-step-equations-with-a-bar-model'}
render_sheet2.KEY = True
for L in LESSONS:
    if L['id'] not in IDS: continue
    slug = IDS[L['id']]; tmp = tempfile.mkdtemp()
    rep = render_sheet2.build_pdf(L, os.path.join(tmp, 'sheet.pdf'))
    parts = [os.path.join(tmp, f) for f in ('sheet.pdf', 'extra.pdf') if os.path.exists(os.path.join(tmp, f))]
    out = os.path.join(B, '..', slug, 'answers.pdf')
    merge_pdfs(parts, out); shutil.rmtree(tmp)
    print(slug, rep['pages'], 'pages + extra', rep.get('extraPages', 0), '->', os.path.relpath(out, os.path.join(B, '..', '..')))
