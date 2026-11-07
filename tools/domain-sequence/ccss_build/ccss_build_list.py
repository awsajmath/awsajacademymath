#!/usr/bin/env python3
"""CCSS BUILD lesson reports, one PDF per grade, from the live site's own data.

    python3 ccss_build_list.py SITE_INDEX_HTML OUT_DIR [--asof YYYY-MM-DD]

Reads the data block of index.html (PACING, CURRICULUM, CCSSMAP, EEMAP, DOMAIN_TESTS), lists every
lesson flagged as a CCSS build ("committee"), and writes OUT_DIR/<Grade>-CCSS-Build-Lessons-2026-27.html.
render_pdfs.js then prints each HTML file to PDF. The site's CCSSBuildList component applies the same rules:
  build by   = the first day of the earliest week any strand (Standard, Priority, Intervention) teaches it
  unit       = the domain run on the pacing map that holds that week (if two runs meet in that week,
               the one the lesson's own domain matches, else the run that starts that week)
"""
import base64, datetime, gzip, html, json, re, sys
E = html.escape
GRADES = [('K', 'Kindergarten', '#F6C96A', '#1A1614'), ('G1', 'Grade 1', '#E86A5C', '#FFF7F3'), ('G2', 'Grade 2', '#9AB88B', '#0F1C10'),
          ('G3', 'Grade 3', '#7A9AC2', '#F3F7FB'), ('G4', 'Grade 4', '#C291B8', '#FBF5FA'), ('G5', 'Grade 5', '#8B7FC0', '#F5F3FB')]
TRACK = {'standard': 'Standard', 'priority': 'Priority', 'intervention': 'Intervention'}


def load(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
    return json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))


def rows_for(d):
    WD, P = d['PACING']['weekDates'], d['PACING']['grades']
    cdom = {}
    for g, gd in d['CURRICULUM']['grades'].items():
        for dm in gd['domains']:
            for u in dm['coreUnits']:
                for s in u['steps']:
                    if s.get('flag') == 'committee':
                        cdom[(g, s['title'])] = dm['code']
    found = {}
    for g, pg in P.items():
        for w in pg['weeks']:
            for tr, tv in w['t'].items():
                for x in tv.get('st', []):
                    if x.get('f') == 'committee':
                        r = found.setdefault((g, x['n']), {'g': g, 't': x['n'], 'c': x.get('c', []), 'wk': {}})
                        r['wk'].setdefault(tr, w['wk'])
    CT = {r['c']: (r['txt'], r.get('pw')) for gv in d['CCSSMAP']['grades'].values() for dm in gv['domains'] for r in dm['rows']}
    EEtxt = {k: v['txt'] for k, v in d['EEMAP']['ee'].items()}
    by = d['EEMAP']['byCC']
    exams = {(g, t['dom']): t['wk'] for g, gv in d['DOMAIN_TESTS'].items() for t in gv}
    out = []
    for (g, t), r in found.items():
        first_tr, first = min(r['wk'].items(), key=lambda kv: WD[kv[1]]['start'])
        units = [(k, u) for k, u in P[g]['units'].items() if u.get('kind') == 'domain' and u['a'] <= first <= u['z']]
        own = [ku for ku in units if ku[1]['dom'] == cdom.get((g, t))]
        uk, u = (own or sorted(units, key=lambda ku: ku[1]['a']))[-1] if units else (None, None)
        ee, ref = [], []
        for c in r['c']:
            for x in by.get(c, {}).get('ee', []):
                if x not in ee: ee.append(x)
            for x in by.get(c, {}).get('refTxt', []):
                if x not in ref: ref.append(x)
        ct = lambda c: CT.get(c) or CT.get(c.rsplit('.', 1)[0]) or ('', False)
        out.append({'g': g, 't': t, 'cc': r['c'], 'cctext': [ct(c)[0] for c in r['c']], 'power': any(ct(c)[1] for c in r['c']),
                    'first': first, 'first_track': first_tr, 'std': r['wk'].get('standard'), 'start': WD[first]['start'], 'q': WD[first]['q'],
                    'unit_no': uk, 'unit': u['n'] if u else '', 'dom': u['dom'] if u else cdom.get((g, t), ''),
                    'ua': u['a'] if u else '', 'uz': u['z'] if u else '', 'exam': exams.get((g, u['dom'])) if u else '',
                    'ee': [(x, EEtxt.get(x, '')) for x in ee], 'eeref': ref})
    order = [g for g, *_ in GRADES]
    out.sort(key=lambda r: (r['start'], order.index(r['g']), r['t']))
    for i, r in enumerate(out, 1):
        r['n'] = i
    return out, WD


def fmt(s, long=True):
    d = datetime.date.fromisoformat(s)
    return d.strftime('%a %-d %b %Y' if long else '%a %-d %b')


def status(r, asof):
    st = datetime.date.fromisoformat(r['start'])
    days = (st - asof).days
    if days <= 0: return 'late', 'Week already started'
    if days <= 14: return 'soon', f'Due in {days} day{"s" if days != 1 else ""}'
    return 'later', 'Upcoming'




def page(gid, gname, color, tone, rows, WD, asof, fonts):
    late = sum(status(r, asof)[0] == 'late' for r in rows)
    soon = sum(status(r, asof)[0] == 'soon' for r in rows)
    nxt = next((r for r in rows if status(r, asof)[0] != 'late'), None)
    groups = {}
    for r in rows:  # group by domain unit, units in calendar order, lessons in build order inside each
        groups.setdefault((r['unit_no'], r['unit']), []).append(r)
    units = sorted(groups.items(), key=lambda kv: (WD[kv[1][0]['ua']]['start'] if kv[1][0]['ua'] in WD else kv[1][0]['start']))
    body = []
    for (uno, uname), rs in units:
        r0 = rs[0]
        body.append(f'''<div class="unit"><div class="uhead" style="border-left-color:{color}"><span class="uno">{'DOMAIN ' + E(str(uno)) if uno and uno != 'E' else 'UNIT'}</span>
<b>{E(uname or 'Unit')}</b><span class="umeta">{E(r0['ua'])}–{E(r0['uz'])} · domain exam {E(r0['exam'] or '–')} · {len(rs)} lesson{'s' if len(rs) != 1 else ''} to build</span></div>
<table><tr><th style="width:12%">Build by</th><th style="width:25%">Lesson to build</th><th style="width:31%">CCSS standard</th><th style="width:22%">Essential Element</th><th style="width:10%">Status</th></tr>''')
        for r in rs:
            sk, sl = status(r, asof)
            weeks = f"first taught {r['first']} ({TRACK[r['first_track']]})" + (f"<br>Standard strand {r['std']}" if r['std'] and r['std'] != r['first'] else '')
            cc = '<br>'.join(f'<span class="code">{E(c)}</span> {E(t)}' for c, t in zip(r['cc'], r['cctext']))
            ee = '<br>'.join(f'<span class="code">{E(k.replace("M.EE.", "EE."))}</span> {E(t)}' for k, t in r['ee']) or \
                 ('<span class="muted">No EE for this standard' + (f'; the EE document points to {", ".join(x.replace("M.EE.", "EE.") for x in r["eeref"])}' if r['eeref'] else '') + '</span>')
            body.append(f'''<tr><td><b>{fmt(r['start'], False)}</b><div class="small">{weeks}</div></td>
<td><span class="num">#{r['n']}</span> {'<mark>' if r['power'] else ''}{E(r['t'])}{'</mark>' if r['power'] else ''}</td>
<td class="small">{cc}</td><td class="small">{ee}</td><td><span class="st {sk}">{sl}</span></td></tr>''')
        body.append('</table></div>')
    first_date = fmt(rows[0]['start']) if rows else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{gname} CCSS lessons to build</title><style>{fonts}
@page{{size:11in 8.5in;margin:0.45in 0.5in 0.55in}}
body{{font-family:Archivo,Helvetica,Arial,sans-serif;color:#1A1614;font-size:9.5pt;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.band{{background:{color};color:{tone};padding:16px 20px 14px;border-radius:10px;display:flex;align-items:flex-end;gap:18px}}
.band .big{{font-size:64px;font-weight:800;letter-spacing:-.05em;line-height:.8}}
.band h1{{font-family:Fraunces,serif;font-style:italic;font-weight:400;font-size:26pt;margin:0;letter-spacing:-.01em}}
.band .sub{{font-family:"JetBrains Mono",monospace;font-size:8pt;letter-spacing:.1em;opacity:.8;margin-top:4px}}
.stats{{display:flex;gap:0;margin:12px 0 4px}} .stat{{padding:0 22px;border-left:1px solid #D6CDBD}} .stat:first-child{{border:0;padding-left:0}}
.stat .k{{font-size:22pt;font-weight:700;letter-spacing:-.03em}} .stat .v{{font-family:"JetBrains Mono",monospace;font-size:7.5pt;letter-spacing:.08em;color:#6B6158}}
.intro{{font-size:9pt;color:#3B322A;line-height:1.45;margin:6px 0 4px;max-width:9.6in}}
.unit{{margin-top:14px;break-inside:auto}} .uhead{{display:flex;align-items:baseline;gap:10px;background:#FBF7EF;border:1px solid #E5DED1;border-left:6px solid;border-radius:6px;padding:7px 10px;break-after:avoid}}
.uno{{font-family:"JetBrains Mono",monospace;font-size:7.5pt;letter-spacing:.1em;color:#6B6158}} .uhead b{{font-size:11pt}} .umeta{{margin-left:auto;font-family:"JetBrains Mono",monospace;font-size:7.5pt;color:#6B6158}}
table{{width:100%;border-collapse:collapse;margin-top:4px;table-layout:fixed}} th{{background:#1A1614;color:#FBF7EF;font-family:"JetBrains Mono",monospace;font-size:7pt;letter-spacing:.06em;text-align:left;padding:4px 6px;font-weight:600}}
td{{border-bottom:1px solid #E5DED1;padding:5px 6px;vertical-align:top}} tr{{break-inside:avoid}}
.small{{font-size:8pt;line-height:1.35;color:#3B322A}} .muted{{color:#8A7F6D}} .code{{font-family:"JetBrains Mono",monospace;font-size:7.3pt;font-weight:600;color:#1A1614}}
.num{{font-family:"JetBrains Mono",monospace;font-size:7.5pt;color:#8A7F6D}} mark{{background:#F6C96A;padding:0 2px;border-radius:2px}}
.st{{font-family:"JetBrains Mono",monospace;font-size:7pt;font-weight:700;letter-spacing:.04em;padding:2px 5px;border-radius:4px;display:inline-block}}
.st.late{{background:#FDECEA;color:#B71C1C}} .st.soon{{background:#FFE3C4;color:#B4530A}} .st.later{{background:#EEF3E8;color:#2E7D32}}
.foot{{margin-top:14px;font-size:7.5pt;color:#8A7F6D;font-family:"JetBrains Mono",monospace}}
</style></head><body>
<div class="band"><div class="big">{E(gname.split()[-1][0] if gid == 'K' else gname.split()[-1])}</div><div><div class="sub">AWSAJ MATH · CCSS BUILD LESSONS · 2026–27</div><h1>{E(gname)}: lessons to build</h1>
<div class="sub">STATUS AS OF {fmt(asof.isoformat()).upper()}</div></div></div>
<div class="stats"><div class="stat"><div class="k">{len(rows)}</div><div class="v">LESSONS TO BUILD</div></div>
<div class="stat"><div class="k" style="color:#B71C1C">{late}</div><div class="v">WEEK ALREADY STARTED</div></div>
<div class="stat"><div class="k" style="color:#B4530A">{soon}</div><div class="v">DUE IN THE NEXT 2 WEEKS</div></div>
<div class="stat"><div class="k">{fmt(nxt['start'], False) if nxt else '–'}</div><div class="v">NEXT BUILD-BY DATE</div></div></div>
<p class="intro">Every lesson below is required by the Common Core but is not in White Rose Maths, so it has to be written before it is taught. They are grouped by the domain unit they are taught in, and listed in the order they are needed.
<b>Build by</b> is the first day of the earliest week any of the three strands (Standard, Priority, Intervention) teaches the lesson; the strand is named, with the Standard strand's week when it is later.
A <mark>highlighted</mark> title teaches a power standard. EE = the Essential Element from the school's CCEE document.
The # number is the lesson's place in the K–5 build order on the site (Standards page).</p>
{''.join(body)}
<div class="foot">Source: the Awsaj Math site's pacing map (2026–27 calendar). Dates are teaching weeks; the site keeps this list up to date on each grade's Standards tab.</div>
</body></html>'''


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    asof = datetime.date.fromisoformat(sys.argv[sys.argv.index('--asof') + 1]) if '--asof' in sys.argv else datetime.date.today()
    fonts = sys.argv[sys.argv.index('--fonts') + 1] if '--fonts' in sys.argv else None
    fonts = open(fonts).read() if fonts else ''
    d = load(src)
    rows, WD = rows_for(d)
    json.dump(rows, open(f'{out}/ccss_build_rows.json', 'w'), indent=1)
    for gid, gname, color, tone in GRADES:
        gr = [r for r in rows if r['g'] == gid]
        fn = gname.replace(' ', '-') + '-CCSS-Build-Lessons-2026-27.html'
        open(f'{out}/{fn}', 'w', encoding='utf-8').write(page(gid, gname, color, tone, gr, WD, asof, fonts))
        print(fn, len(gr))
