"""K page cap helpers (24 Nov): K sheets hold 4 pages by content, not by smaller boxes.

- At most 2 fact lines / number sentences per K problem (bigger problems are split in two).
- A picture whose answer is written in the number sentence below it is a picture only: its circles and boxes are
  not write-in cells (data-cell="0"), so it is planned at the K picture size and then grows to fill its cell.
  The answer boxes in the sentence keep the K box size.
"""
import re


def nocell(s):
    """mark every circle and rect of a picture as 'not a write-in cell' (the answer goes in the sentence box)."""
    if not s or '<svg' not in s: return s
    return re.sub(r'<(circle|rect)\b(?![^>]*data-cell=)', r'<\1 data-cell="0"', s)


def pics_only(L, parts=("ido", "wedo", "youdo", "exit"), skip=()):
    """apply nocell to the picture of every problem that is answered below it (a sentence with boxes, or yes / no)."""
    for k in parts:
        for i, p in enumerate(L[k]):
            if (k, i) in skip: continue
            if 'class="frame"' in p.get("work", "") and p.get("svg"):
                p["svg"] = nocell(p["svg"])


def remove(L, part, idx):
    """take problems out of a section (with their teacher notes, which sit on the problem dicts): used to hold the
    K sheet at 4 pages and the Extra Practice sheet at 2 pages without the build leaving any problem out."""
    for i in sorted(idx, reverse=True):
        del L[part][i]


def pair(a, b):
    """2 short number sentences on one line (a K problem keeps at most 2 fact lines; 2 short ones share a line)."""
    return f'<p class="frame">{a}&nbsp;&nbsp;&nbsp;&nbsp;{b}</p>'


def wide_sents(L, parts=("ido", "wedo", "youdo", "exit")):
    """a K number sentence never fits half a row at the K box size, so the problem takes the full row (wide): the
    picture sits on top, the sentence below, and the cell plans shorter than a half cell that is widened later."""
    for k in parts:
        for p in L[k]:
            w = p.get("work", "")
            if re.search(r'<p class="frame">[^<]*(?:<span class="box[^>]*></span>[^<]*)*[+=−][^<]*', w) and 'class="box' in w:
                p["wide"] = True
