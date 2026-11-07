#!/usr/bin/env python3
"""Put the CCSS BUILD list (dates, units, EE, status, PDF links) into the live site. Idempotent.

    python3 patch_site.py path/to/index.html component.js
Replaces the CCSSBuildList component in the app script and adds a CCSS BUILD LIST button to each
grade header (next to Year at a Glance / Handbook / Pacing Guide)."""
import re, sys
path, comp = sys.argv[1], open(sys.argv[2], encoding='utf-8').read().strip()
s = open(path, encoding='utf-8').read()
a0 = s.index('<script id="__app" type="text/plain">') + len('<script id="__app" type="text/plain">')
a1 = s.index('</script>', a0)
app = s[a0:a1]


def end_of_function(src, start):
    i = src.index('{', src.index(')', start)); depth = 0; q = None
    while True:
        ch = src[i]
        if q:
            if ch == '\\': i += 2; continue
            if ch == q: q = None
        elif ch in '"\'`': q = ch
        elif ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0: return i + 1
        i += 1


st = app.index('function CCSSBuildList(')
app = app[:st] + comp + app[end_of_function(app, st):]
BTN = ('grade.id!=="PK"&&React.createElement("a",{className:"mono",style:{...style,background:"#FFF3E6",color:"#B4530A",border:"1px solid rgba(232,114,12,0.6)"},'
       'href:"preview/docs/"+(grade.id==="K"?"Kindergarten":"Grade-"+grade.id.slice(1))+"-CCSS-Build-Lessons-2026-27.pdf",target:"_blank",rel:"noreferrer",'
       'title:"The CCSS lessons this grade still has to build, by unit and build-by date (PDF)"},"↓ CCSS BUILD LIST")')
if 'CCSS-Build-Lessons-2026-27.pdf",target' not in app:
    k = app.index('"↓ PACING GUIDE")', app.index('function GradeDocLinks('))
    k += len('"↓ PACING GUIDE")')
    app = app[:k] + ',' + BTN + app[k:]
s = s[:a0] + app + s[a1:]
open(path, 'w', encoding='utf-8').write(s)
print('patched', path)
