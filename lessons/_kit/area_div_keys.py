#!/usr/bin/env python3
"""Answer keys for the two area model division lessons (12 Dec): the student sheet and the Extra Practice sheet with every
area model filled in and every answer box printed in red, as lessons/<slug>/answers.pdf (sheet pages, then Extra).
The Resources (paperclip) button links it under "This lesson's own files".

  python3 lessons/_kit/area_div_keys.py"""
import os, sys, shutil, tempfile
os.environ['AREA_DIV_KEY'] = '1'                     # before the defs load: _area_div.area_div fills every part
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import render_sheet2
from lessons import LESSONS
from render_test import merge_pdfs

IDS = {'G4_Divide_with_an_area_model': 'g4-divide-with-an-area-model',
       'G5_Divide_by_a_2digit_number_with_an_area_model': 'g5-divide-by-a-2-digit-number-with-an-area-model'}
render_sheet2.KEY = True
for L in LESSONS:
    if L['id'] not in IDS: continue
    slug = IDS[L['id']]; tmp = tempfile.mkdtemp()
    rep = render_sheet2.build_pdf(L, os.path.join(tmp, 'sheet.pdf'))
    parts = [os.path.join(tmp, f) for f in ('sheet.pdf', 'extra.pdf') if os.path.exists(os.path.join(tmp, f))]
    out = os.path.join(B, '..', slug, 'answers.pdf')
    merge_pdfs(parts, out); shutil.rmtree(tmp)
    print(slug, rep['pages'], 'pages + extra', rep.get('extraPages', 0), '->', os.path.relpath(out, os.path.join(B, '..', '..')))
