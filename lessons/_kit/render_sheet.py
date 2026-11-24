import os, sys
from weasyprint import HTML
sys.path.insert(0, os.path.dirname(__file__))
from lessons import LESSONS, FRESH
REDRAW = os.environ.get('REDRAW') == '1'

B = os.path.dirname(os.path.abspath(__file__))
IMG = f"file://{B}/img/"
FONTS = f"file://{B}/fonts/"

SEC = {"Warm-up": ("D9731A", "FCEBDC"), "Check": ("6A4C93", "EEE8F5"), "Learn": ("1E8C80", "E0F2EF"),
       "I Do": ("1F5FA8", "E3EDF8"), "We Do": ("2E7D32", "E4F1E5"), "You Do": ("C0392B", "F8E3E0"),
       "Exit": ("444444", "EDEDED")}
def sec_of(label):
    for k in SEC:
        if label.startswith(k) or (k == "Learn" and label.startswith("Let")): return SEC[k]
    return ("111111", "F0F0F0")

STYLES = {
    "A_Classic": dict(name="Style A: Classic", mode="line", badge_bg="#111", badge_radius="0", bar_bg="#fff", bar_fg="#111",
                      bar_border="2px solid #111", box_radius="0", ican_bg="#fff", ican_border="2px solid #111",
                      cell_border="1.5px solid #111", body_pt="12.5pt", star="#111"),
    "B_Accent": dict(name="Style B: One accent colour", mode="fill", badge_bg="#1f4e8c", badge_radius="50%", bar_bg="#1f4e8c", bar_fg="#fff",
                     bar_border="2px solid #1f4e8c", box_radius="0", ican_bg="#e8f0fa", ican_border="2px solid #1f4e8c",
                     cell_border="1.5px solid #1f4e8c", body_pt="12.5pt", star="#1f4e8c"),
    "C_Soft": dict(name="Style C: Soft and roomy", mode="tint", badge_bg="#444", badge_radius="50%", bar_bg="#ececec", bar_fg="#111",
                   bar_border="0", box_radius="10px", ican_bg="#f4f4f4", ican_border="0",
                   cell_border="1.5px solid #9a9a9a", body_pt="12.5pt", star="#444"),
}

def css(s):
    return sec_css(s) + f"""
@font-face {{ font-family: Andika; src: url('{FONTS}andika-latin-400-normal.woff'); font-weight: 400; }}
@font-face {{ font-family: Andika; src: url('{FONTS}andika-latin-700-normal.woff'); font-weight: 700; }}
@font-face {{ font-family: Lexend; src: url('{FONTS}lexend-latin-400-normal.woff'); font-weight: 400; }}
@font-face {{ font-family: Lexend; src: url('{FONTS}lexend-latin-700-normal.woff'); font-weight: 700; }}
@page {{ size: A4 portrait; margin: 27mm 11mm 12mm 11mm;
  @top-center {{ content: element(head); width: 100%; vertical-align: bottom; padding-bottom: 2mm; }}
  @bottom-left {{ content: string(foot); font: 7.5pt Andika, sans-serif; color: #777; }}
  @bottom-right {{ content: "Page " counter(page) " of " counter(pages); font: 7.5pt Andika, sans-serif; color: #777; }} }}
* {{ box-sizing: border-box; }}
body {{ font-family: Andika, 'DejaVu Sans', sans-serif; font-size: {s['body_pt']}; color: #111; margin: 0; }}
.foot {{ string-set: foot content(); height: 0; overflow: hidden; font-size: 1pt; color: white; }}
.runhead {{ position: running(head); }}
.p1 {{ page-break-after: always; }}
.keep {{ page-break-inside: avoid; }}
.hdr {{ display: flex; justify-content: space-between; align-items: flex-end; font-size: 10.5pt; margin-bottom: 1mm; }}
.hdr span {{ display: inline-block; border-bottom: 1.2px solid #111; }}
.title {{ font-family: Lexend, sans-serif; font-weight: 700; font-size: 16pt; text-align: center;
  border-bottom: 2.5px solid #111; padding: 0.5mm 0 1mm; margin-bottom: 2mm; }}
.title small {{ font-family: Andika; font-weight: 400; font-size: 9.5pt; color: #555; display: block; }}
.ican {{ background: {s['ican_bg']}; border: {s['ican_border']}; border-radius: {s['box_radius']}; padding: 1.5mm 3mm;
  font-weight: 700; font-size: 13pt; margin-bottom: 1mm; }}
.bar {{ background: {s['bar_bg']}; color: {s['bar_fg']}; border: {s['bar_border']}; border-radius: {s['box_radius']};
  font-family: Lexend, sans-serif; font-weight: 700; font-size: 12pt; padding: 1mm 3mm; margin: 2.5mm 0 1.5mm; }}
.bar .hint {{ font-family: Andika; font-weight: 400; font-size: 10pt; margin-left: 3mm; }}
table.warm {{ width: 100%; border-collapse: collapse; }}
table.warm th {{ font-family: Lexend; font-size: 10.5pt; text-align: left; padding: 1mm 2mm; color: {s['star']}; }}
table.warm td {{ border: {s['cell_border']}; padding: 1.5mm 2.5mm; vertical-align: top; width: 47%; }}
table.warm td {{ width: 50%; height: 31mm; }}
table.warm .big {{ font-size: 21pt; }}
table.warm .box {{ width: 15mm; height: 12mm; }}
.dtag {{ float: right; font-size: 8pt; color: #777; }}
table.warm td.dom {{ width: 6%; border: 0; font-size: 8pt; color: #666; writing-mode: vertical-rl; transform: rotate(180deg); text-align: center; padding: 0; }}
.grid {{ display: block; }}
table.gt {{ width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 0 2.2mm; margin: -2.2mm 0 0; }}
table.gt tr {{ page-break-inside: avoid; }}
table.gt td.gc {{ vertical-align: top; padding: 0; }}
table.gt td.gap {{ width: 2.5mm; }}
table.wide {{ width: 100%; }} table.wide td {{ vertical-align: middle; }}
.cell {{ border: {s['cell_border']}; border-radius: {s['box_radius']}; padding: 2.5mm 3mm; height: 100%; }}
.cell.youdo {{ min-height: 50mm; }}
.cell.youdo.full {{ min-height: 0; }}
.frame .box {{ width: 12mm; }}
.cell.ex {{ min-height: 62mm; }}
.grid .cell:nth-child(2n) {{ margin-right: 0; }}
.cell.full {{ width: 100%; }}
.grid .cell.third:nth-child(2n) {{ margin-right: 2%; }}
.grid .cell.third:nth-child(3n) {{ margin-right: 0; }}
.num {{ display: inline-block; background: {s['badge_bg']}; color: #fff; border-radius: {s['badge_radius']}; width: 6mm; height: 6mm;
  text-align: center; font-weight: 700; font-size: 10pt; line-height: 6mm; margin-right: 1.5mm; }}
.stars {{ color: {s['star']}; font-size: 10pt; margin-right: 1mm; font-family: 'DejaVu Sans'; }}
.prompt {{ font-weight: 700; }}
.vis {{ text-align: center; margin: 1mm 0; }}
table.warm .vis svg {{ max-height: 15mm; width: auto; }}
.cell.third {{ min-height: 50mm; }}
.cell.third .vis svg {{ max-height: 26mm; }}
.cell.third .big {{ font-size: 20pt; }}
.vis img {{ max-width: 100%; max-height: 25mm; }}
.vis svg {{ max-width: 100%; max-height: 26mm; width: auto; height: auto; }}
.cell.full .vis svg {{ max-height: 30mm; }}
.cell.youdo .vis svg {{ max-height: 22mm; }}
.cell.youdo .vis img {{ max-height: 25mm; }}
.big {{ font-size: 18pt; text-align: center; margin: 1mm 0; letter-spacing: 0.5px; }}
.bigline {{ font-size: 17pt; text-align: center; margin: 2mm 0; word-spacing: 6mm; }}
.box {{ display: inline-block; width: 15mm; height: 12mm; border: 1.6px solid #111; vertical-align: middle; margin: 0 1mm; background: #fff; }}
.box.sm {{ width: 13mm; height: 11mm; }}
.frame {{ margin: 1mm 0; line-height: 13mm; }}
.wline {{ border-bottom: 1.2px solid #111; height: 12mm; }}
.choices {{ text-align: center; margin: 2mm 0; }}
.ch {{ display: inline-block; font-size: 20pt; padding: 0.5mm 3mm; margin: 0 1.2mm; }}
.pick {{ display: inline-block; border: 1.5px solid #111; border-radius: 6px; padding: 1.5mm 6mm; font-size: 14pt; margin-right: 4mm; font-weight: 700; }}
.drawbox {{ border: 1.5px dashed #777; height: 44mm; margin-top: 2mm; }}
.match {{ display: grid; grid-template-columns: 1fr 1fr; align-items: center; justify-items: center; row-gap: 2mm; }}
.match .mt {{ font-size: 18pt; font-weight: 700; border: 1.5px solid #111; padding: 0 4mm; }}
.remember {{ border-left: 8px solid #1E8C80 !important; border: {s['cell_border']}; border-radius: {s['box_radius']}; padding: 2mm 3mm; display: flex; gap: 4mm; align-items: center; }}
.remember {{ border-left: 8px solid #1E8C80; }}
.remember .words {{ flex: 1; }}
.chip {{ display: inline-block; border: 1.3px solid #111; border-radius: 4px; padding: 0.3mm 2mm; margin: 0 1mm 1mm 0; font-size: 10.5pt; }}
.chip b {{ font-weight: 700; }}
.rule {{ font-weight: 700; margin-top: 1mm; }}
.stem {{ font-size: 11pt; margin-top: 1mm; }}
.support {{ font-size: 11pt; margin: 1mm 0 3mm; display: flex; align-items: center; gap: 4mm; page-break-inside: avoid; }}
.support.side {{ float: right; width: 52mm; display: block; text-align: center; border: 1.2px dashed #777; padding: 2mm; margin: 0 0 2mm 3mm; font-size: 9.5pt; }}
.cut {{ border-top: 2px dashed #777; text-align: center; font-size: 9pt; color: #777; margin: 5mm 0; }}
.selfcheck {{ margin-top: 3mm; font-size: 12pt; }}
.selfcheck span {{ display: inline-block; margin-right: 8mm; }}
.selfcheck i {{ display: inline-block; width: 6mm; height: 6mm; border: 1.6px solid #111; vertical-align: middle; margin-right: 2mm; }}
.wrapside .grid .cell {{ width: 100%; }}
"""

def sec_css(s):
    out = ""
    for k, (c, t) in SEC.items():
        cls = "sec-" + k.split()[0].replace("-", "").lower() + ("" if k.split()[0] not in ("I","We","You") else k.split()[1].lower())
        if s["mode"] == "fill":
            out += f".bar.{cls} {{ background:#{c}; color:#fff; border:2px solid #{c}; }}\n"
        elif s["mode"] == "tint":
            out += f".bar.{cls} {{ background:#{t}; color:#{c}; border:0; border-left:7px solid #{c}; }}\n"
        else:
            out += f".bar.{cls} {{ background:#fff; color:#{c}; border:2px solid #{c}; border-left:8px solid #{c}; }}\n"
    return "<!--x-->" if False else out

def header(L):
    return f'''<div class="runhead"><div class="hdr"><div>Name: <span style="width:78mm">&nbsp;</span></div>
<div>Date: <span style="width:34mm">&nbsp;</span></div></div>
<div class="title">{L['title']}<small>{L['grade']} · Awsaj Academy</small></div></div>'''

def visual(p):
    if REDRAW and p.get("img") and p["img"][:-4] in FRESH:
        sv = FRESH[p["img"][:-4]]
        if p.get("h"): sv = sv.replace("<svg ", f'<svg style="max-height:{p["h"]}mm" ', 1)
        return f'<div class="vis">{sv}</div>'
    if p.get("img"):
        h = f' style="max-height:{p["h"]}mm"' if p.get("h") else ""
        return f'<div class="vis"><img src="{IMG}{p["img"]}"{h}></div>'
    if p.get("svg"):
        return f'<div class="vis">{p["svg"]}</div>'
    if p.get("big"):
        return ""
    return ""

def cell(p, n, cls="", stars=None):
    st = f'<span class="stars">{"★"*stars}</span>' if stars else ""
    if p.get("wide") and "full" not in cls: cls += " full"
    if "full" in cls and p.get("img"):
        return (f'<div class="cell {cls}"><span class="num">{n}</span>{st}<span class="prompt">{p["prompt"]}</span>'
                f'<table class="wide"><tr><td style="width:55%">{visual(p)}</td><td>{p.get("work","")}</td></tr></table></div>')
    return (f'<div class="cell {cls}"><span class="num">{n}</span>{st}<span class="prompt">{p["prompt"]}</span>'
            f'{visual(p)}{p.get("work","")}</div>')

import re
def gridify(html):
    def conv(m):
        inner = m.group(1)
        cells, depth, start = [], 0, None
        for t in re.finditer(r'<div\b[^>]*>|</div>', inner):
            if t.group().startswith('<div'):
                if depth == 0: start = t.start()
                depth += 1
            else:
                depth -= 1
                if depth == 0: cells.append(inner[start:t.end()])
        cols = 3 if cells and 'third' in cells[0] else 2
        w = f'{100//cols - 1}%'
        rows, pend = [], []
        def flush():
            if not pend: return
            tds = '<td class="gap"></td>'.join(f'<td class="gc" style="width:{w}">{c}</td>' for c in pend)
            if len(pend) < cols: tds += '<td class="gap"></td><td class="gc"></td>' * (cols - len(pend))
            rows.append(f'<tr>{tds}</tr>'); pend.clear()
        for c in cells:
            if re.match(r'<div class="cell[^"]*\bfull\b', c):
                flush(); rows.append(f'<tr><td class="gc" colspan="{2*cols-1}">{c}</td></tr>')
            else:
                pend.append(c)
                if len(pend) == cols: flush()
        flush()
        # first row sets column widths for a fixed table
        head = '<tr style="height:0">' + '<td class="gap" style="height:0;padding:0"></td>'.join(f'<td style="width:{w};height:0;padding:0"></td>' for _ in range(cols)) + '</tr>'
        return '<table class="gt">' + head + ''.join(rows) + '</table>'
    # grids are emitted as <div class="grid"> ... </div> with balanced inner divs
    out, i = [], 0
    key = '<div class="grid">'
    while True:
        j = html.find(key, i)
        if j < 0: out.append(html[i:]); break
        out.append(html[i:j])
        k, depth = j + len(key), 1
        for t in re.finditer(r'<div\b[^>]*>|</div>', html[k:]):
            depth += 1 if t.group().startswith('<div') else -1
            if depth == 0:
                end = k + t.start(); break
        out.append(conv(re.match(r'(.*)', html[k:end], re.S)))
        i = end + len('</div>')
    return ''.join(out)

def build(L, s):
    o = [f'<html><head><meta charset="utf-8"><style>{css(s)}</style></head><body>',
         f'<div class="foot">{L["grade"]} · {L["wrm"]} · {L["ccss"]} · Awsaj Academy</div>', header(L)]
    # Page 1: I can + warm-up + check, filling the page
    o.append('<div class="p1">')
    o.append(f'<div class="ican">I can: {L["ican"][6:] if L["ican"].startswith("I can ") else L["ican"]}</div>')
    o.append('<div class="bar sec-warmup">Warm-up<span class="hint">Do one side. Try the ★★ side if you can.</span></div>')
    o.append(f'<table class="warm" style="--h:0"><tr><th>★ Try this</th><th>★★ Challenge</th></tr>')
    for i, (row, dom) in enumerate(zip(L["warm"], L["warm_domains"])):
        tag = f'<span class="dtag">{dom}</span>'
        wh = L.get("warm_h", 31)
        o.append(f'<tr><td style="height:{wh}mm"><span class="num">{i+1}</span>{tag}{row["low"]["q"]}</td>'
                 f'<td style="height:{wh}mm"><span class="num">{i+1}</span>{tag}{row["high"]["q"]}</td></tr>')
    o.append('</table>')
    o.append('<div class="bar sec-check">Check: what do I already know?</div><div class="grid">')
    for i, p in enumerate(L["prereq"]):
        o.append(f'<div class="cell third" style="min-height:{L.get("check_h", 50)}mm"><span class="num">{chr(65+i)}</span>{p["q"]}</div>')
    o.append('</div></div>')
    # From here sections flow; a section may start mid-page
    I = L["intro"]
    chips = "".join(f'<span class="chip"><b>{w}</b> = {m}</span>' for w, m in I["vocab"])
    o.append(f'<div class="remember keep"><div class="words">{chips}<div class="rule">Rule: {I["rule"]}</div>'
             f'<div class="stem">Say it: “{I["stem"]}”</div></div></div>')
    o.append(L.get("support_p2", ""))
    def plain_cell(p, n):
        cls = "cell full" if p.get("wide") else "cell"
        return f'<div class="{cls}"><span class="num">{n}</span><span class="prompt">{p["prompt"]}</span>{p["work"]}</div>'
    o.append('<div class="bar sec-ido">I Do<span class="hint">Watch. Then write it with me.</span></div><div class="grid">')
    for i, p in enumerate(L["ido"]):
        o.append(cell(p, i + 1) if not p.get("big") else plain_cell(p, i + 1))
    o.append('</div><div class="bar sec-wedo">We Do<span class="hint">Work with your partner.</span></div><div class="grid">')
    for i, p in enumerate(L["wedo"]):
        o.append(cell(p, i + 1) if not p.get("big") else plain_cell(p, i + 1))
    o.append('</div>')
    o.append('<div class="bar sec-youdo">You Do<span class="hint">★ start here &nbsp; ★★ next &nbsp; ★★★ challenge</span></div>')
    o.append(L.get("support_p3", ""))
    o.append('<div class="grid">')
    ys = L["youdo"]; half = [p for p in ys if not p.get("wide")]
    for i, p in enumerate(ys):
        full = " full" if (not p.get("wide") and len(half) % 2 == 1 and p is half[-1]) else ""
        o.append(cell(p, i + 1, "youdo" + full, p["stars"]))
    o.append('</div>')
    # Exit ticket kept together
    o.append('<div class="keep"><div class="cut">✂ cut here</div><div class="bar sec-exit">Exit ticket</div><div class="grid">')
    for i, p in enumerate(L["exit"]):
        o.append(cell(p, i + 1, "ex"))
    o.append('</div><div class="selfcheck"><span><i></i>I can do this.</span><span><i></i>I need one more day.</span></div></div>')
    o.append('</body></html>')
    return gridify("\n".join(o))

def answer_key(L):
    s = STYLES["A_Classic"]
    rows = []
    def sec(t): rows.append(f'<tr><th colspan="2">{t}</th></tr>')
    sec("Warm-up")
    for i, r in enumerate(L["warm"]):
        rows.append(f'<tr><td>{i+1}</td><td>★ {r["low"]["a"]} &nbsp;&nbsp;|&nbsp;&nbsp; ★★ {r["high"]["a"]}</td></tr>')
    sec("Check")
    for i, p in enumerate(L["prereq"]): rows.append(f'<tr><td>{chr(65+i)}</td><td>{p["a"]}</td></tr>')
    for name, key in (("I Do", "ido"), ("We Do", "wedo"), ("You Do", "youdo"), ("Exit ticket", "exit")):
        sec(name)
        for i, p in enumerate(L[key]):
            st = "★" * p.get("stars", 0)
            rows.append(f'<tr><td>{i+1} {st}</td><td>{p["a"]}</td></tr>')
    return (f'<html><head><meta charset="utf-8"><style>{css(s)} table.k{{width:100%;border-collapse:collapse;font-size:11pt}}'
            f' table.k td,table.k th{{border:1px solid #999;padding:1.2mm 2mm;text-align:left}} table.k th{{background:#eee}}'
            f' table.k td:first-child{{width:18mm}}</style></head><body><div class="foot">{L["grade"]} · {L["wrm"]} · Teacher only</div>'
            f'<div class="title">{L["title"]}: Answer key<small>{L["grade"]} · {L["wrm"]} · {L["ccss"]} · Teacher only</small></div>'
            f'<table class="k">{"".join(rows)}</table></body></html>')

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else f"{B}/out"
    os.makedirs(out, exist_ok=True)
    for L in LESSONS:
        if REDRAW:
            HTML(string=build(L, STYLES["B_Accent"]), base_url=B).write_pdf(f"{out}/{L['id']} - Student - B_Accent - REDRAWN.pdf")
            continue
        for key, s in STYLES.items():
            fn = f'{out}/{L["id"]} - Student - {key}.pdf'
            HTML(string=build(L, s), base_url=B).write_pdf(fn)
        HTML(string=answer_key(L), base_url=B).write_pdf(f'{out}/{L["id"]} - Answer key.pdf')
    print("done")
