"""Answer box size samples (4 Dec, Tim): one box per digit, commas and decimal points printed between boxes,
three size options per grade, the current rendering beside them, and the answer key (digits in red).
Writes one HTML page per grade here; shoot.js screenshots them to PNG.  python3 build.py && node shoot.js"""
import json, re, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "samples.json")))
CUR = json.load(open(os.path.join(HERE, "curmeta.json")))

# current renderer (lessons/_kit/render_sheet2.py): ANS_H = box height in mm, text = ANS_H / 1.35 mm
ANS_H = {"PK4": 22, "K": 20, "G1": 18, "G2": 17, "G3": 16, "G4": 15, "G5": 15}
# size options in mm (A smaller, B recommended, C larger)
OPTS = {"PK4": (16, 20, 24), "K": (16, 20, 24), "G1": (12, 15, 18), "G2": (12, 15, 18),
        "G3": (10, 12, 14), "G4": (10, 12, 14), "G5": (10, 12, 14)}
REC = 1
NAMES = {"PK4": "PK4", "K": "Kindergarten", "G1": "Grade 1", "G2": "Grade 2", "G3": "Grade 3", "G4": "Grade 4", "G5": "Grade 5"}
FONTS = "../../../lessons/_kit/fonts/"


def boxes(ans, key):
    out = []
    for c in ans:
        if c.isdigit():
            out.append(f'<span class="d">{f"<b>{c}</b>" if key else ""}</span>')
        else:
            out.append(f'<span class="sep">{html.escape(c)}</span>')
    return f'<span class="run">{"".join(out)}</span>'


def line(s, key):
    pre = s["pre"]
    # "=" or "→" stays with the boxes (the renderer's rule), the words before may move to the line above
    glue, lead = "", pre
    if pre and pre.rstrip().endswith(("=", "→")):
        lead, glue = pre.rstrip()[:-1].rstrip(), pre.rstrip()[-1]
    elif pre:
        words = pre.rsplit(" ", 1)
        lead, glue = (words[0], words[1]) if len(words) == 2 else ("", pre)
    run = f'<span class="nw">{glue + "&nbsp;" if glue else ""}{boxes(s["ans"], key)}{("&nbsp;" + s["post"]) if s["post"] else ""}</span>'
    return f'{lead} {run}' if lead else run


CSS = """
@font-face { font-family: Andika; font-weight: 400; src: url('%(f)sandika-latin-400-normal.woff'); }
@font-face { font-family: Andika; font-weight: 700; src: url('%(f)sandika-latin-700-normal.woff'); }
@font-face { font-family: Lexend; font-weight: 400; src: url('%(f)slexend-latin-400-normal.woff'); }
@font-face { font-family: Lexend; font-weight: 700; src: url('%(f)slexend-latin-700-normal.woff'); }
:root { --ink: #111; --key: #c62828; --muted: #5a6470; --rule: #c9d1da; --bg: #fff; }
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; color: var(--ink); }
body { width: 210mm; padding: 9mm 11mm 12mm; font: 400 10pt/1.35 Lexend, sans-serif; }
h1 { font: 700 17pt/1.2 Lexend, sans-serif; margin: 0 0 1.5mm; }
.lede { color: var(--muted); margin: 0 0 4mm; font-size: 9pt; }
.sample { border-top: 0.6mm solid #222; padding-top: 3mm; margin-top: 6mm; }
.sample h2 { font: 700 12.5pt/1.25 Lexend, sans-serif; margin: 0; }
.src { color: var(--muted); font-size: 8.5pt; margin: 0.5mm 0 2.5mm; }
.lab { font: 700 9pt Lexend, sans-serif; margin: 3mm 0 1mm; }
.lab .rec { background: #1e8c80; color: #fff; border-radius: 1mm; padding: 0.2mm 1.5mm; margin-left: 1.5mm; font-size: 7.5pt; }
.lab small { font-weight: 400; color: var(--muted); }
.now img { display: block; border: 0.3mm dashed var(--rule); }
.pair { display: flex; flex-wrap: wrap; gap: 3mm; }
.pair figure { margin: 0; }
.pair figcaption { font-size: 7.5pt; color: var(--muted); margin-top: 0.6mm; }
.cellbox { border: 0.3mm solid #1f5fa8; border-radius: 1.5mm; padding: 2mm 3mm; }
.aline { font-family: Andika, sans-serif; font-weight: 400; line-height: 1.25; --b: 12mm; }
.aline .nw, .aline .run { white-space: nowrap; }
.aline .run { display: inline-flex; align-items: flex-end; vertical-align: middle; margin: 0.6mm 0; padding-bottom: calc(var(--b) * 0.14); }
.aline.one { white-space: nowrap; }
.d { display: inline-flex; align-items: center; justify-content: center; width: var(--b); height: var(--b);
     border: 0.45mm solid var(--ink); border-radius: 0.8mm; background: #fff; }
.d + .d { margin-left: calc(var(--b) * 0.12); }
.d b { color: var(--key); font: 700 calc(var(--b) * 0.74)/1 Andika, sans-serif; }
.sep { display: inline-block; width: calc(var(--b) * 0.36); text-align: center; font: 700 calc(var(--b) * 0.8)/1 Andika, sans-serif;
       margin-bottom: calc(var(--b) * -0.12); }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: .62em; line-height: 1.05; }
.fr i { font-style: normal; } .fr i + i { border-top: 0.45mm solid var(--ink); }
.fit { font-weight: 700; color: #8a5a00; }
"""

JS = """
// Fit rule tried here: (1) the whole line on one line at the chosen size; (2) else shrink the boxes (and text with
// them) down to 80% to keep it on one line; (3) else the words before "=" go to the line above, boxes full size;
// (4) the digit boxes never split; they shrink only if the boxes alone are wider than the cell.
document.fonts.ready.then(() => {
  document.querySelectorAll('.aline').forEach(el => {
    const B = parseFloat(el.dataset.b), T = parseFloat(el.dataset.t), cap = el.closest('figure').querySelector('.how');
    const set = k => { el.style.setProperty('--b', (B * k) + 'mm'); el.style.fontSize = (T * k) + 'mm'; };
    const W = el.clientWidth;
    el.classList.add('one'); set(1);
    if (el.scrollWidth <= W + 0.5) { cap.textContent = 'one line, full size'; return; }
    for (let k = 0.98; k >= 0.8; k -= 0.02) { set(k); if (el.scrollWidth <= W + 0.5) { cap.innerHTML = `<span class="fit">shrunk to ${(B * k).toFixed(1)} mm to stay on one line</span>`; return; } }
    el.classList.remove('one'); set(1);
    const run = el.querySelector('.nw');
    let k = 1; while (run.scrollWidth > W + 0.5 && k > 0.4) { k -= 0.02; set(k); }
    cap.innerHTML = k < 1 ? `<span class="fit">2 lines; boxes shrunk to ${(B * k).toFixed(1)} mm</span>` : '<span class="fit">2 lines (words above, boxes full size)</span>';
  });
  document.body.dataset.ready = '1';
});
"""


def page(grade, items):
    a, b, c = OPTS[grade]
    T = ANS_H[grade] / 1.35
    body = [f'<h1>Answer boxes: {NAMES[grade]}</h1>',
            f'<p class="lede">True print size (A4 width, 188 mm text area; 1 mm here = 1 mm on paper when printed at 100%). '
            f'One box per digit; commas and decimal points printed between the boxes. Options: A {a} mm, B {b} mm (recommended), C {c} mm '
            f'square boxes. Today: one wide box {ANS_H[grade]} mm tall for short answers, a joined strip of '
            f'{max({"PK4":11,"K":11,"G1":11,"G2":11}.get(grade, 9), .8 * ANS_H[grade]):.1f} mm squares for 5+ characters or a decimal. '
            f'Text beside the boxes stays at today\'s size ({T:.1f} mm).</p>']
    for s in items:
        m = CUR[s["id"]]
        kind = "short answer" if s["id"].endswith("short") else ("Tim's example" if s["id"].endswith("tim") else "longest number")
        body.append(f'<section class="sample"><h2>{grade} {kind}: {html.escape(s["ans"])}</h2>'
                    f'<p class="src">{html.escape(s["src"])} · cell width {m["wmm"]} mm</p>')
        body.append(f'<div class="lab">Now <small>(current paper, true size)</small></div>'
                    f'<div class="now"><img src="current/{s["id"]}.png" style="width:{m["wmm"]}mm"></div>')
        for i, B in enumerate(OPTS[grade]):
            rec = '<span class="rec">recommended</span>' if i == REC else ""
            body.append(f'<div class="lab">Option {"ABC"[i]}: {B} mm boxes ({B / 10:.1f} cm){rec}</div><div class="pair">')
            for key in (False, True):
                body.append(f'<figure><div class="cellbox" style="width:{m["wmm"]}mm"><div class="aline" data-b="{B}" data-t="{T:.2f}">'
                            f'{line(s, key)}</div></div><figcaption>{"Answer key (digits in red)" if key else "Student paper"}, '
                            f'{B} mm boxes: <span class="how"></span></figcaption></figure>')
            body.append('</div>')
        body.append('</section>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>Answer Boxes {grade}</title><style>{CSS % {"f": FONTS}}</style></head><body>{"".join(body)}'
            f'<script>{JS}</script></body></html>')


if __name__ == "__main__":
    for g in OPTS:
        its = [s for s in S if s["grade"] == g]
        open(os.path.join(HERE, f"boxes-{g.lower()}.html"), "w").write(page(g, its))
        print("wrote", g, len(its))
