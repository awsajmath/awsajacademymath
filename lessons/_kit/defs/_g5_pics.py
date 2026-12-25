"""Small helpers for the G5 picture fixes (Dec 2026). Not a lesson (the leading underscore stops auto-loading)."""
import re


def ylist_prompts(L, lead="Work out", tail=""):
    """You Do calculation problems whose prompt has no numbers ("Find the value.", "") show nothing on the You Do
    list slide (it prints the prompt only). Put the expression in the prompt: "Work out 8,113 + 3,926."."""
    for p in L.get("youdo", []):
        if not p.get("calc") or re.search(r"\d", p.get("prompt") or ""):
            continue
        ex = re.sub(r"<[^>]+>", " ", str(p.get("work") or ""))
        ex = re.sub(r"\s+", " ", ex).strip()
        ex = re.sub(r"\s*=\s*(□)?\s*$", "", ex).strip()
        if not re.search(r"\d", ex):
            continue
        p["prompt"] = f"{lead} {ex}.{(' ' + tail) if tail else ''}"


def group_bars(d, groups, per, w=420, h=42, cols=("#5b9bd5", "#f4a940")):
    """fraction bars cut into d equal parts (one bar under another), with `groups` groups of `per` parts shaded,
    each group in its own color (blue, orange, blue ...), so 2/5 × 4 shows 4 groups of 2 fifths."""
    k = groups * per
    n = max(1, -(-k // d))
    gap, x0 = 10, 10
    cw = w / d
    body = ""
    for r in range(n):
        y = 10 + r * (h + gap)
        for i in range(d):
            j = r * d + i
            fill = cols[(j // per) % len(cols)] if j < k else "white"
            body += f'<rect x="{x0 + i * cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>'
    H = round(20 + n * (h + gap) - gap)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w + 2 * x0} {H}" width="{w + 2 * x0}" height="{H}">{body}</svg>'


def timeline(t0, t1, marks=(), w=560, fs=26):
    """an open time number line from t0 to t1 ("2:45", "3:30") drawn to scale, with the times in marks (for example
    the next hour, "3:00") marked as well, to count on along. Replaces the sheet's bare line with 2 end tick marks."""
    def mins(t):
        h, m = t.split(":")
        return int(h) * 60 + int(m)
    a, b = mins(t0), mins(t1)
    x0, x1, y = 40, w - 40, 40
    X = lambda t: x0 + (mins(t) - a) / (b - a) * (x1 - x0)
    s = f'<line x1="{x0 - 20}" y1="{y}" x2="{x1 + 20}" y2="{y}" stroke="#222" stroke-width="3"/>'
    for t in (t0, *marks, t1):
        x = X(t)
        s += (f'<line x1="{x:.1f}" y1="{y - 14}" x2="{x:.1f}" y2="{y + 14}" stroke="#222" stroke-width="3"/>'
              f'<text x="{x:.1f}" y="{y + 14 + fs}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" '
              f'fill="#222" text-anchor="middle">{t}</text>')
    h = y + 24 + fs
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{s}</svg>'
