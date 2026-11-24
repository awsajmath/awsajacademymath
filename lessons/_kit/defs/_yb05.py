"""Helpers for year batch yb05 (G4 W11 upgrades, G5 expressions, K 1 more and 1 less).

intros(L, prereq=[...], ido=[...], ...): add the student-facing "Introduce" line first in each problem's teacher note,
    as _gd(intro=...) would (lessons._gd puts it first, after any tools strip).
fit_boxes(L): every small answer box (SBOX) in a problem becomes a landscape box fitted to its answer
    (width the bigger of 1.5 x the grade box height and the answer's width), and fixed 10 mm frame line heights go
    (they squeezed the box). Tim, 24 Nov: answer boxes are landscape like a picture frame.
B(w): a landscape box w mm wide, for frames whose answer is long.
"""
import re

_H = {"Grade 4": 15, "Grade 5": 15, "Grade 3": 16, "Grade 2": 17, "Grade 1": 18, "Kindergarten": 20}


def B(w=24, h=14):
    """landscape box w mm wide; min-height keeps it at least 0.9 x the G4/G5 box height when the sheet is compacted."""
    return f'<span class="box" style="min-width:{w}mm;min-height:{h}mm"></span>'


def _intro_html(t):
    return f'<h4>Introduce</h4><p>{t}</p>'


def intros(L, **parts):
    for k, lst in parts.items():
        if k in ("warm", "learn"):
            key = "warm_guide" if k == "warm" else "learn_guide"
            L[key] = _add(L.get(key, ""), lst)
            continue
        for p, t in zip(L[k], lst):
            p["guide"] = _add(p.get("guide", ""), t)


def _add(g, t):
    if not t or "<h4>Introduce</h4>" in g:
        return g
    m = re.match(r'(<div class="gtools"[^>]*></div>)', g)
    if m:
        return m.group(1) + _intro_html(t) + g[m.end():]
    return _intro_html(t) + g


def _ans_w(a, n):
    """width in mm for a box holding the answer (the first n answers of the answer text)."""
    toks = re.findall(r'\d+ r \d+|[\d][\d,./]*', a or "")
    t = max(toks[:max(n, 1)], key=len) if toks else ""
    return min(max(len(t.replace(' ', '')) * 6.4 + 6, 0), 34)


def fit_boxes(L, minw=None):
    h = _H.get(L.get("grade"), 15)
    base = minw or round(1.5 * h + 2)
    for k in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L.get(k, []):
            for f in ("q", "work"):
                s = p.get(f)
                if not s or "box sm" not in s and "line-height:10mm" not in s:
                    continue
                n = s.count('class="box sm"')
                w = max(base, round(_ans_w(p.get("a", ""), n)))
                s = s.replace('<span class="box sm"></span>', B(w))
                s = s.replace(' style="line-height:10mm"', '')
                p[f] = s
    return L


def warm_guide(L, strands, extra_tier2="Read each box aloud. Allow a times table square."):
    """the 4-box warm-up: teacher note and the guide's Warm-up section (Tim, 24 Nov, Q1, Q2, Q11)."""
    from lessons import _gd
    L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
        steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
        point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
        ell="Point to the key word in each box as you read it. Frame: “The answer is ___.”",
        tier2=extra_tier2,
        watch="A student stuck on one box for a long time. Say: “Leave it. Go to the next box. We check together.”")
    L.setdefault("guide", {})["Warm-up"] = (f"<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. "
        f"4 minutes. Read every box aloud. Rotate: {', '.join(strands)}.</p>")


def rect(wl, hl, w=200, h=110):
    """a plain rectangle with its side lengths labelled (for perimeter)."""
    from svg import _svg
    F = 'font-family="Andika, sans-serif"'
    x0, y0 = 70, 14
    body = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#e6f0fa" stroke="#1f4e8c" stroke-width="3"/>'
            f'<text x="{x0 + w/2}" y="{y0 + h + 30}" {F} font-size="24" text-anchor="middle">{wl}</text>'
            f'<text x="{x0 - 10}" y="{y0 + h/2 + 8}" {F} font-size="24" text-anchor="end">{hl}</text>')
    return _svg(x0 + w + 20, y0 + h + 40, body)


_CH2 = '<span style="border:1.4px solid #7a8794;border-radius:3mm;padding:0.2mm 1.2mm;margin:0 0.4mm;white-space:nowrap">{}</span>'
# the four remainder cards as small chips that may wrap to two lines in a narrow cell
DEC2 = ('<p class="frame" style="font-size:9pt;line-height:6.5mm">'
        + " ".join(_CH2.format(t) for t in ["Round up", "Drop it", "The answer", "Share it"]) + '</p>')


def objs(kind, n, add=0, take=0, per=5, s=46, gap=10, row_gap=14):
    """K pictures: n simple icons in rows of `per` (fives, easy to count), then `add` new ones in a yellow ring;
    take = the last `take` icons crossed out (they leave or are eaten)."""
    from svg import _svg
    from defs._k_addition import icon
    total = n + add
    body = ""
    rows = (total + per - 1) // per
    for i in range(total):
        r, c = i // per, i % per
        cx, cy = 8 + s / 2 + c * (s + gap), 8 + s / 2 + r * (s + row_gap)
        if i >= n:
            body += f'<circle cx="{cx}" cy="{cy}" r="{s*0.62}" fill="#fff3b0" stroke="#e0a800" stroke-width="3"/>'
        body += icon(kind, cx, cy, s * 0.9)
        if take and n - take <= i < n:
            d = s * 0.5
            body += (f'<line x1="{cx-d}" y1="{cy-d}" x2="{cx+d}" y2="{cy+d}" stroke="#1f5fbf" stroke-width="4"/>'
                     f'<line x1="{cx+d}" y1="{cy-d}" x2="{cx-d}" y2="{cy+d}" stroke="#1f5fbf" stroke-width="4"/>')
    cols = min(total, per)
    return _svg(16 + cols * s + (cols - 1) * gap, 16 + rows * s + (rows - 1) * row_gap, body)
