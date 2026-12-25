#!/usr/bin/env python3
"""lessons/player/classgrade.js: the grade a lesson is TAUGHT in, when it is not the grade of its folder.

Some grade calendars borrow lessons from another grade's folder (Grade 3 teaches g2-the-8-times-table). Number Fluency and
the homework's quick facts must follow the class, not the folder. This lists every borrowed lesson from home/calendar.js:
  "G3"            only that grade's calendars teach it
  ["G2", "G3"]    the folder's own grade teaches it too: the page the teacher came from, else My class, decides

Run from the repo root after the pacing calendar changes, with the fluency builders:
  node lessons/_kit/build_calendar.js && python3 lessons/_kit/build_nf_ccss.py && python3 lessons/_kit/build_number_fluency.py
  python3 lessons/_kit/build_classgrade.py [--check]
"""
import os, re, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'lessons', 'player', 'classgrade.js')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']


def borrowed():
    txt = open(os.path.join(ROOT, 'home', 'calendar.js'), encoding='utf-8').read()
    cal = json.JSONDecoder().raw_decode(txt[txt.index('{', txt.index('window.AWSAJ_CAL')):])[0]
    on = {}
    for k, blocks in cal['grades'].items():
        g = k.split('|')[0]
        for b in blocks:
            for l in b['l']:
                on.setdefault(cal['lk'][g][l[0]], set()).add(g)
    out = {}
    for slug, gs in sorted(on.items()):
        own = slug.split('-')[0].upper()
        if own not in GRADES or not gs - {own}:
            continue
        gs = sorted(gs, key=GRADES.index)
        out[slug] = gs[0] if len(gs) == 1 else gs
    return out


HEAD = '''/* The grade a lesson is taught in (made by lessons/_kit/build_classgrade.py from home/calendar.js: do not edit by hand).
   AwsajClassGrade(slug): the class's grade for a lesson. A calendar can borrow a lesson from another grade's folder: Number
   Fluency (numfluency.js) and the homework's quick facts (paper.js, homework.js) then follow the class, not the folder.
   On the Intervention pathway it is the folder's grade: those lessons are chosen for their level. */
(function () {
  'use strict';
  if (window.AwsajClassGrade) return;
  var MAP = window.AWSAJ_BORROWED = '''
TAIL = ''';
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function json(k) { try { return JSON.parse(get(k) || 'null') || {}; } catch (e) { return {}; } }
  window.AwsajClassGrade = function (slug) {
    slug = String(slug || ''); var own = slug.split('-')[0].toUpperCase(), to = Object.prototype.hasOwnProperty.call(MAP, slug) ? MAP[slug] : null;
    if (!to) return own;
    var c = (location.search.match(/[?&]cg=([^&]+)/) || [])[1];   // a student's link carries the class's grade (../student/parts.js)
    if (c && (c === own || [].concat(to).indexOf(c) >= 0)) return c;
    var m = (location.search + '&' + location.hash.replace('#', '&')).match(/[?&]pw=([^&]+)/);   // the lesson bar's pathway, as seqbar.js reads it
    if (m ? m[1] !== 'grade' : get('awsaj_pathway') === 'intervention') return own;
    if (typeof to === 'string') return to;
    var seen = [json('awsaj_route').g, json('awsaj_class').grade].filter(function (g) { return to.indexOf(g) >= 0; });
    return seen[0] || (to.indexOf(own) >= 0 ? own : to[0]);
  };
})();
'''


def main():
    txt = HEAD + json.dumps(borrowed(), separators=(',', ':')) + TAIL
    now = open(OUT, encoding='utf-8').read() if os.path.isfile(OUT) else ''
    if '--check' in sys.argv:
        print('classgrade.js:', 'up to date' if now == txt else 'OUT OF DATE: run python3 lessons/_kit/build_classgrade.py')
        return 0 if now == txt else 1
    open(OUT, 'w', encoding='utf-8').write(txt)
    print('classgrade.js:', len(borrowed()), 'borrowed lessons')
    return 0


if __name__ == '__main__':
    sys.exit(main())
