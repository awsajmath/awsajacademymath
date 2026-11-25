"""Helpers for year batch yb59, G4 W27 tables and timetables (read and interpret tables; read and interpret
timetables). Not a lesson (the leading underscore keeps it from auto-loading).
Big, plain tables for SPED / ELL students: a shaded heading row and (optionally) a shaded first column, large digits,
few rows; cells can be ringed in red (the cell we read) and whole rows or columns lightly highlighted (finger on the
label, slide across); '?' cells are red; None cells are write-in boxes. Plus the shared tables and timetables used in
the two lessons. Every picture uses svg._svg."""
from defs._yb59 import T, INK, RED, svgw, W, nc  # noqa: F401
from defs._yb56 import tline  # noqa: F401
from defs._yb13 import sized

HEAD = "#dcebfa"
_N = [0]          # each table gets its own width (by 1 px), so the sheet sizes each one to its own cell
SIDE = "#e9f2fb"
HROW = "#fff3b0"


def tab(head, rows, cw=None, rh=58, fs=32, side=True, ring=(), hrow=None, hcol=None, w0=None, pad=22, k=None):
    """a table. head = column titles (None = no heading row); rows = lists of cells. side: shade the first column.
    ring = [(row, col)] cells circled in red (row 0 = first data row). hrow / hcol: a data row / column lightly
    highlighted yellow. None cell = a write-in box. cw: list of widths (or one width for all; w0 = first column)."""
    nc_ = len(head) if head else len(rows[0])
    if cw is None or isinstance(cw, (int, float)):
        c = cw or 120
        cw = [w0 or c] + [c] * (nc_ - 1)
    all_rows = ([head] if head else []) + rows
    cw = list(cw)
    for c in range(nc_):                      # never let text cross a cell edge: widen the column to its longest text
        need = max(len(str(r[c])) * fs * (0.6 if (head and r is head) or c == 0 else 0.56) + pad for r in all_rows if r[c] is not None)
        cw[c] = max(cw[c], need)
    _N[0] = (_N[0] + 1) % 12
    Wd = sum(cw) + 8 + _N[0]
    Hd = rh * len(all_rows) + 8
    off = 1 if head else 0
    b = ""
    write = False
    y = 4
    for r, cells in enumerate(all_rows):
        x = 4
        dr = r - off
        for c, t in enumerate(cells):
            if head and r == 0:
                fillc = HEAD
            elif (hrow is not None and dr == hrow) or (hcol is not None and c == hcol):
                fillc = HROW
            elif side and c == 0:
                fillc = SIDE
            else:
                fillc = "white"
            b += f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{rh}" fill="{fillc}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
            if t is None:
                write = True
                b += (f'<rect x="{x + 7}" y="{y + 7}" width="{cw[c] - 14}" height="{rh - 14}" fill="white" stroke="{INK}" '
                      f'stroke-width="1.4" stroke-dasharray="5 4" data-cell="1"/>')
            else:
                bold = "700" if (head and r == 0) or c == 0 else "400"
                b += T(x + cw[c] / 2, y + rh / 2 + fs * 0.36, t, fs, w=bold, fill=RED if str(t) == "?" else INK)
            if r >= off and (dr, c) in ring:
                b += (f'<rect x="{x + 4}" y="{y + 4}" width="{cw[c] - 8}" height="{rh - 8}" rx="{rh / 2 - 4}" fill="none" '
                      f'stroke="{RED}" stroke-width="3.6"/>')
            x += cw[c]
        y += rh
    out = svgw(Wd, Hd, b, write)
    return sized(out, k) if k else out          # k: print about k answer-box heights tall (fills its cell)


# ---------------------------------------------------------------- data for "Read and interpret tables"
DAYS7 = ["Day", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
POOL = ["Swimmers", "31", "16", "18", "22", "37", "62", "41"]


def pool(hide=None, ring=(), hcol=None):
    """weekly swimming pool visits (a row table, 7 days)."""
    vals = list(POOL[1:])
    if hide is not None:
        vals[hide - 1] = "?"
    rows = [[d, v] for d, v in zip(DAYS7[1:], vals)]
    return tab(["Day", "Swimmers"], rows, cw=[110, 170], rh=50, fs=32, ring=[(c - 1, 1) for r, c in ring])


SPORT = ["Sport", "Children"]
G2S = [["Football", "5"], ["Swimming", "32"], ["Basketball", "18"], ["Running", "3"]]
G4S = [["Football", "15"], ["Swimming", "14"], ["Basketball", "23"], ["Running", "11"]]


def two_tables(ring=(), hrow=None):
    """favorite sports, Grade 2 and Grade 4: two tables side by side with a title over each."""
    a = tab(SPORT, G2S, cw=[180, 130], rh=54, fs=32, ring=ring, hrow=hrow)
    c = tab(SPORT, G4S, cw=[180, 130], rh=54, fs=32, ring=ring, hrow=hrow)
    import re
    inner = lambda s: s[s.index('>') + 1:s.rindex('</svg>')]
    wh = lambda s: [float(v) for v in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s).groups()]
    (wa, ha), (wc, hc) = wh(a), wh(c)
    gap = 40
    b = T(wa / 2, 32, "Grade 2", 34) + T(wa + gap + wc / 2, 32, "Grade 4", 34)
    b += f'<g transform="translate(0,44)">{inner(a)}</g><g transform="translate({wa + gap},44)">{inner(c)}</g>'
    return svgw(wa + gap + wc, 44 + max(ha, hc), b)


def run_table(ring=()):
    """50 m run times in seconds (smaller is faster)."""
    return tab(["Name", "Time (seconds)"], [["Amir", "9"], ["Dana", "11"], ["Rami", "8"], ["Omar", "12"]],
               cw=[150, 250], rh=54, fs=34, ring=ring)


CANTEEN = ["Lunches", "23", "18", "26", "27", "?"]


def canteen():
    return tab(["Day", "Lunches"], [[d, v] for d, v in zip(["Sun", "Mon", "Tue", "Wed", "Thu"], CANTEEN[1:])], cw=[110, 160], rh=52, fs=32)


def books(ring=(), hcol=None):
    """library books borrowed in one week (a column table)."""
    return tab(["Day", "Books"], [["Sunday", "14"], ["Monday", "21"], ["Tuesday", "17"], ["Wednesday", "25"], ["Thursday", "30"]],
               cw=[230, 130], rh=52, fs=34, ring=ring, hcol=hcol)


def classes(ring=()):
    return tab(["Class", "Boys", "Girls"], [["4A", "12", "13"], ["4B", "14", "11"], ["4C", "10", "15"]], cw=[120, 120, 120],
               rh=56, fs=36, ring=ring)


def birds(ring=()):
    return tab(["Birds seen", "Children"], [["0", "4"], ["1", "6"], ["2", "7"], ["3", "3"], ["4", "2"], ["5 or more", "3"]],
               cw=[200, 150], rh=48, fs=32, ring=ring)


def prices():
    return tab(["Food", "Price"], [["sandwich", "QR 6"], ["juice", "QR 3"], ["fruit cup", "QR 4"]], cw=[190, 120], rh=56, fs=34)


def colors():
    return tab(["Color", "Children"], [["blue", "17"], ["red", "3"], ["green", "9"]], cw=[170, 170], rh=56, fs=32)


def fruit():
    return tab(["Fruit", "Children"], [["apple", "8"], ["banana", "12"], ["mango", "6"]], cw=[170, 170], rh=52, fs=30)


# ---------------------------------------------------------------- data for "Read and interpret timetables"
BUS = [["Bus station", "12:30", "13:30", "14:30"],
       ["School", "12:37", "13:37", "14:37"],
       ["Pool", "13:03", "14:03", "15:03"],
       ["Health center", "13:20", "14:20", "15:20"],
       ["Library", "13:35", "14:35", "15:35"]]


def bus(ring=(), hrow=None, hcol=None):
    """a city bus timetable: one row per stop, one column per bus (read down a column to follow one bus)."""
    return tab(None, BUS, cw=[100, 100, 100, 100], rh=54, fs=36, ring=ring, hrow=hrow, hcol=hcol, pad=24)


TRAIN = [["Al Bahar", "08:10", "08:30", "09:10", "09:30"],
         ["Souq Road", "08:41", "–", "09:41", "10:01"],
         ["Park", "09:02", "09:20", "10:02", "10:22"],
         ["Museum", "09:16", "–", "–", "10:36"],
         ["City Center", "09:33", "09:49", "10:31", "10:53"]]


def train(ring=(), hrow=None, hcol=None):
    """a metro-style train timetable (made-up station names); '–' = the train does not stop there."""
    return tab(None, TRAIN, cw=[100] * 5, rh=54, fs=36, ring=ring, hrow=hrow, hcol=hcol, pad=24)


SBUS = [["Palm Street", "06:40", "07:00", "07:20"],
        ["Sports Club", "06:52", "07:12", "07:32"],
        ["Market", "07:05", "07:25", "07:45"],
        ["School", "07:15", "07:35", "07:55"]]


def sbus(ring=(), hcol=None):
    """a small school bus timetable: 4 stops, 3 buses."""
    return tab(None, SBUS, cw=[100] * 4, rh=58, fs=38, ring=ring, hcol=hcol, pad=24)


def day_plan():
    """a school day timetable (Grade 4, Sunday)."""
    return tab(["Time", "Lesson"], [["08:00", "Math"], ["08:50", "English"], ["09:40", "Break"], ["10:00", "Science"]],
               cw=[150, 200], rh=52, fs=30)


def sports3(ring=(), hcol=None):
    """favorite sports in one table: Grade 2 and Grade 4 side by side (compact, fills a half-width cell)."""
    rows = [[a[0], a[1], c[1]] for a, c in zip(G2S, G4S)]
    return tab(["Sport", "Grade 2", "Grade 4"], rows, cw=[170, 130, 130], rh=56, fs=34, ring=ring, hcol=hcol)
