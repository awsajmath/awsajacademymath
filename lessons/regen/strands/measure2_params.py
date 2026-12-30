"""Round 2 of the measurement matches: which lesson problem gets which maker of area2.js, units2.js, time2.js, money2.js ...

Read by lessons/player/build_regen_matches.py (collect) for the measurement problems that no wording rule knows. The first
rule of RULES that fits wins:
    (lesson words, problem words, type, params)
lesson words and problem words are regexes (the problem's words are "prompt | work", as coverage_strands reads them).
A named group is a number of the lesson's own sentence: "A garden is (?P<L>\\d+) m long" becomes "A garden is {L} m long",
the maker puts new numbers in, so a new problem keeps the lesson's own words (params.q). params.q = 0: the maker's own words.
params may be a function (match, row) -> dict, or None for no match. mx = the lesson problem's biggest number: it picks the level that is Same.
"""
import measure_params as mp
import re

INT = re.compile(r"\d[\d,]*(?:\.\d+)?")
KEEP = re.compile(r"\b(?:1 (?:small )?squares? (?:=|is) 1 (?:square )?\w+|each square is 1 (?:square )?\w+|all 4 sides|4 equal sides|1 side|the 4 |[12]\. (?=[A-Z])|the 2 shapes|\d half squares? makes? 1|Each cube is 1 [a-z³ ]+|1 square cm|this is 1 square unit|24-hour|12-hour)", re.I)


def nums(s):
    return [float(x.replace(",", "")) for x in INT.findall(s or "")]


def unit(s):
    m = re.search(r"(?<![a-z])(mm|cm|km|m|feet|inches|units)(?=[²³]|\b)", s)
    return {"inches": "inch"}.get(m.group(1), m.group(1)) if m else "cm"


def square(s):
    return "sup" if "²" in s else "units" if "square units" in s else "squares" if re.search(r"(?<!of )\bsquares", s) and not re.search(r"square (?:cm|m|mm)\b", s) else "sq"


def look(r):
    t = r.get("pictext") or ""
    return "lab" if re.search(r"\d ?(?:mm|cm|m|feet|inches)?\b", re.sub(r"\b1 cm\b|= 1 cm", "", t)) else "grid" if (getattr(r.get("pic"), "svg", "") or "") else ""


# ---------------------------------------------------------------- the lesson's own answer frame, by its words
def per_frame(f):
    for rx, n in ((r"\d+ \+ \d+ \+ \d+ \+ \d+ =", "given"), (r"^\s*\+ \+ \+ =", "sum4"), (r"2 × \d+ \+ 2 × \d+", "two"), (r"2 × \(\d", "br"), (r"2 × \d+ = .*2 × \d+ = .*\+ =", "dbl2"),
                  (r"\d+ \+ \d+ = .*2 × ", "then"), (r"4 × \d+ =", "x4"), (r"[Pp]erimeter is", "the"), (r"Perimeter =", "eq")):
        if re.search(rx, f):
            return n
    return "eq"


def area_frame(f):
    f = f.strip()
    for rx, n in ((r"rows of .*× =", "rows"), (r"rows of .*area is", "rowsthe"), (r"× =.*Area =", "xeq"), (r"^× =", "x"), (r"area is", "the"), (r"Area =", "eq"), (r"\d × \d+ =", "given")):
        if re.search(rx, f):
            return n
    return "one"


def rect(ask, **k):
    def go(m, r):
        p, f = parts(r["text"])
        lk = look(r)
        d = dict(ask=ask, u=unit(f + " " + p + " " + (r.get("pictext") or "")), au=square(f + " " + p), pic=lk)
        d["fr"] = per_frame(f) if ask == "P" else area_frame(f) if ask == "A" else None
        d["mx"] = max([x for x in m_nums(m)] or [x for x in nums(r.get("pictext")) if x < 100] or [x for x in nums(r["answer"]) if x <= 12] or [6])
        d.update(k)
        return d
    return go


def m_nums(m):
    return [float(v.replace(",", "")) for k, v in m.groupdict().items() if v and re.fullmatch(r"\d[\d,]*(?:\.\d+)?", v)]


def parts(t):
    b = t.split(" | ", 1)
    return (b[0].strip(), b[1].strip()) if len(b) == 2 else (t.strip(), "")


def shp(ask, **k):   # an L or T shape
    def go(m, r):
        p, f = parts(r["text"])
        lk = look(r)
        d = dict(ask=ask, u=unit(f + " " + p + " " + (r.get("pictext") or "")), au=square(f + " " + p), pic="grid" if lk == "grid" else None)
        d["fr"] = "sides" if "has sides" in f else "the" if "The perimeter is" in f else None
        d["mx"] = max([x for x in nums(r.get("pictext")) if x < 30] or [6])
        d.update(k)
        return d
    return go


def cnt(ask=None, ix=0, **k):   # squares on a grid, the area is the ix-th number of the answer
    def go(m, r):
        p, f = parts(r["text"])
        a = nums(r["answer"]) or [8]
        d = dict(ask=ask, au=square(f + " " + p + (" squares" if ask in ("cmp",) and "square" not in f else "")), u=unit(f), mx=a[min(ix, len(a) - 1)])
        d["fr"] = "eq" if "Area =" in f else "the" if "area is" in f else "one"
        d.update(k)
        return d
    return go


def vol(**k):
    def go(m, r):
        p, f = parts(r["text"])
        d = dict(u="inch" if "inch" in p + f or "cubic in" in f else unit(f + " " + p + " " + (r.get("pictext") or "")), cu="units" if "cubic units" in f else "cubes" if re.search(r"^\s*cubes", f) else None)
        d["fr"] = "xx" if re.search(r"× ×", f) else "x" if re.search(r"× =", f) else "sum" if re.search(r"\+ .*=", f) else "one"
        d["mx"] = max([x for x in m_nums(m)] or nums(r["answer"]) or [10])
        d.update(k)
        return d
    return go


A3 = r"^G[2345]_"
SHAPE = r"^(?:G3_(?:Perimeter_of_rectilinear|Find_missing|Calculate_the)|G4_Perimeter_of_rectilinear|G4_Area_of_compound|G5_Area_and_per|G3_Distributive)"
RECTL = r"^(?:G3_(?:Perimeter_of_a_rect|Perimeter_on|Area_as|Calculate_the)|G4_(?:Perimeter_of_rectangles|Area_of_rect)|G5_(?:Area_and|Shapes)|G2_What_is_per|G3_Perimeter_of_rectil|G3_Count_sq|G3_What_is|G4_Estimate|G4_Perimeter_of_poly|G5_Volume_of_a|G3_Perimeter_of_reg|G4_Area_of_comp)"
D = r"(?P<%s>\d+)"
AREA = [
    # ---- rectangles: perimeter
    (RECTL, r"^A square has a perimeter of (?P<P>\d+) c?m\. .*\| (.*)", "ms_rect", lambda m, r: rect("S", pic="", fr="check" if "Check" in m.group(2) else "eq", mx=int(m.group("P")) / 4)(m, r)),
    (RECTL, r"perimeter of a square is (?P<P>\d+) mm", "ms_rect", lambda m, r: rect("S", pic="", mx=int(m.group("P")) / 4)(m, r)),
    (RECTL, r"^The perimeter of a rectangle is (?P<P>\d+) cm\. The length is (?P<L>\d+) cm\. Find the width", "ms_rect", lambda m, r: rect("W", mx=int(m.group("L")))(m, r)),
    (r"G3_Perimeter_of_a_rect", r"^The perimeter is (?P<P>\d+) cm\. Find the width", "ms_rect", lambda m, r: rect("W", fr="the", mx=10, pic="lab")(m, r)),
    (r"G[34]_Perimeter|G3_Calc", r"^(?:The school garden|A garden|A rug) is a rectangle\. It is (?P<L>\d+) \w+ long(?:\. It is| and) (?P<W>\d+) \w+ wide\. Find the perimeter", "ms_rect", rect("P", pic="")),
    (r"G4_Perimeter_of_poly", r"^A rectangle is (?P<L>\d+) cm long and (?P<W>\d+) cm wide\. What is its perimeter\? Circle", "ms_rect", rect("P", pic="", fr="abc")),
    (r"G2_What_is_per", r"^Each side is (?P<L>\d+) cm\. Find the perimeter", "ms_rect", rect("P", sq=1, pic="lab")),
    (r"G3_Calculate_the", r"^All sides are (?P<L>\d+) cm\. Find the perimeter", "ms_rect", rect("P", sq=1, pic="lab")),
    (RECTL, r"Circle the calculation for the perimeter", "ms_rect", rect("P", fr="calc", pic="lab", mx=10)),
    (r"G3_Perimeter_of_a_rect|G4_Perimeter_of_rectangles", r"Circle all the rectangles with a perimeter|Which rectangles have a perimeter", "ms_rect", rect("rows", mx=8, q=0)),
    (r"G4_Area_of_rect", r"Which rectangles have an area", "ms_rect", rect("rows", of="A", mx=8, q=0)),
    (r"G4_Perimeter_of_rect|G3_Perimeter_of_reg", r"Find the perimeter of the square\.", "ms_rect", rect("P", sq=1, pic="lab")),
    (r"G4_Perimeter_of_rectangles", r"A square has 4 equal sides\. Find the perimeter", "ms_rect", rect("P", sq=1, pic="lab", mx=7)),
    (r"G4_Perimeter_of_poly", r"^A square has sides of (?P<L>\d+) cm\. Find the perimeter", "ms_rect", rect("P", sq=1, pic="")),
    (r"G3_Perimeter_on", r"^Tiny counts the squares around the edge", "ms_count", cnt("per", fr="yn", mx=10, q=0)),
    (r"G3_Perimeter_on|G2_What_is_per|G3_Perimeter_of_a_rect", r"[Pp]erimeter of the shape\. \| Perimeter|^(?:\| )?Each square is 1 cm\. Circle the perimeter of the shape", "ms_count", lambda m, r: cnt("per", mx=9, fr="abc" if "Circle" in m.group(0) else "eq", q=0)(m, r)),
    (r"G3_Perimeter_of_rectil|G4_Perimeter_of_rectil", r"Find the perimeter\. 1 square = 1 cm", "ms_shape", shp("P", pic="grid")),
    (r"G3_Perimeter_on|G2_What_is_per|G3_Perimeter_of_a_rect|G4_Perimeter_of_rectangles|G4_Perimeter_of_poly|G3_Perimeter_of_reg", r"Find the perimeter(?: of the rectangle)?\.", "ms_rect", lambda m, r: None if (r["text"].startswith("Find the perimeter. | Perimeter = cm") and "3.5" in (r.get("pictext") or "")) or "3 cm 5 cm" in (r.get("pictext") or "") and "4 cm 3 cm 5" in r["pictext"] or re.search("triangle|regular|Perimeter = 7", r["text"]) or "Perimeter_of_poly" in r["lesson"] and "rectangle" not in r["text"] and r["part"][0] != "p" else rect("P")(m, r)),
    (r"G3_Calculate_the", r"^Find the perimeter\.", "ms_shape", lambda m, r: rect_type(m, r)),
    # ---- rectangles: area
    (r"G3_Area_as|G4_Area_of_rect|G5_Shapes", r"^A (?:rug|garden|mat|room|rectangle) is (?P<W>\d+) c?m (?:wide and|by|long and) (?P<L>\d+) c?m(?: long| wide)?\. Find (?:the|its) area", "ms_rect", rect("A", pic="")),
    (r"G3_Count_sq", r"^A rectangle has (?P<W>\d+) rows of (?P<L>\d+) squares\. Find the area", "ms_rect", rect("A", pic="", fr="the")),
    (r"G3_Area_as", r"^(?:Tiny|Khalid) says, “The area is \d+ square units", "ms_rect", rect("A", fr="yn", pic="grid", mx=7, q=0)),
    (r"G3_Area_as", r"^The area is (?P<A>\d+) square cm\. Find the missing side length", "ms_rect", rect("WA", fr="x", pic="lab", mx=8)),
    (r"G5_Area_and", r"^A rectangle has an area of (?P<A>\d+) square cm\. It is (?P<L>\d+) cm long\.", "ms_rect", lambda m, r: rect("WAP", mx=int(m.group("L")), q=0)(m, r)),
    (r"G5_Area_and", r"^A square has sides of (?P<L>\d+) m\. Find the area and the perimeter", "ms_rect", rect("AP", sq=1, pic="")),
    (r"G4_Area_of_rect|G5_Area_and", r"^Find the area and the perimeter(?: of the rectangle)?\.", "ms_rect", lambda m, r: rect("AP")(m, r) if len(nums(r.get("pictext"))) == 2 else shp("AP", au="sq")(m, r) | {"_t": "ms_shape"}),
    (r"G5_Area_and", r"Find the area and the perimeter of the rectilinear shape", "ms_shape", shp("AP", au="sq")),
    (r"G5_Area_and|G5_Volume_of_a", r"^\| Find the area\. ", "ms_rect", rect("A", pic="lab")),
    (r"G5_Area_and", r"^\| Find the perimeter\. ", "ms_rect", rect("P", pic="lab")),
    (r"G4_Area_of_comp|G4_Estimate", r"^\| Find the area(?: of the rectangle)?\. ", "ms_rect", lambda m, r: rect("A")(m, r) if look(r) == "lab" else cnt(None)(m, r) | {"_t": "ms_count", "kind": "rect"}),
    (r"G3_(?:Area_as|What_is|Count_sq|Distrib)|G4_Area_of_rect|G5_Shapes", r"[Ff]ind the area(?: of the (?:rectangle|square))?\.", "ms_rect", lambda m, r: rect("A", pic=look(r) or "grid", sq=1 if "square." in m.group(0) else None)(m, r) if re.search(r"rectangle|square\.|× =|rows|Use the side|Area = square units", r["text"]) and not re.search(r"half|L shape|split|Each shape|Tiny|Draw|2 ", r["text"]) else None),
    # ---- squares on a grid
    (r"G3_Count_sq", r"half squares\. Find the area", "ms_count", cnt("half", ix=2)),
    (r"G5_Area_of_a_tri", r"^Count the squares\. Find the area\. \| full", "ms_count", cnt("half", ix=2, kind="tri", au="sq", fr="eq", q="Count the squares. Find the area of the triangle.")),
    (r"G4_Estimate", r"cuts some squares in half|2 half squares make 1", "ms_count", cnt("half", ix=2, au="sup", fr="eq")),
    (r"G3_(?:What|Compare)", r"[Ff]ind each area\. Then write <", "ms_count", cnt("cmp", fr="sign", eq=1)),
    (r"G3_(?:What|Compare)", r"[Ww]hich shape has the greater area\?|^Circle the shape with the (?P<z>greater|smaller) area", "ms_count", lambda m, r: cnt("cmp", fr="small" if m.group("z") == "smaller" else "big", mx=9, q="Which shape has the greater area? Circle." if not m.group("z") else "Circle the shape with the " + m.group("z") + " area.")(m, r)),
    (r"G3_(?:What|Count|Make)|G5_Shapes", r"^(?:Which shape has|Circle the shape with) an area of (?P<A>\d+) square", "ms_count", lambda m, r: cnt("which", mx=int(m.group("A")))(m, r)),
    (r"G3_Make", r"^Shade more squares\. Make the area (?P<A>\d+) square units", "ms_count", lambda m, r: cnt("more", mx=int(m.group("A")))(m, r)),
    (r"G3_Make", r"^Look at the 2 shapes\. Find each area", "ms_count", cnt("two")),
    (r"G3_What", r"^Each square is 1 square unit\. Find the area", "ms_count", lambda m, r: cnt(fr="cover" if "covers" in r["text"] else "the")(m, r)),
    (r"G3_(?:Count|Make|What)|G5_Shapes", r"Find the area of the (?:shape|rectilinear shape)|Number each square\. Find the area|^Find the area\. Each square is 1 cm² ?\.|^Find the area\. \| cm", "ms_count", cnt()),
    (r"G3_(?:Partition|Make|Area_as)|G4_Area_of_rect|G5_(?:Shapes|Area_of_a|Volume)|G4_(?:Cub|Est)", r"^\| (?:Count the squares|How many squares are shaded)", "ms_count", cnt(kind="rect")),
    (r"G5_Shapes", r"^Huda says", "ms_count", cnt(mx=12, q="Find the area.")),
    # ---- L shapes
    (r"G3_Distrib", r"Find the area of each part\. Add", "ms_split", lambda m, r: dict(mx=8)),
    (r"G3_Distrib", r"^Use the split to find (?P<W>\d+) × (?P<L>\d+)\.|^Split (?P<w>\d+) × (?P<l>\d+) into", "ms_split", lambda m, r: dict(mx=8, q="Use the split to find {W} × {L}.")),
    (r"G3_Distrib", r"L shape|split the shape", "ms_shape", lambda m, r: shp("AB", fr="sum", au="sq", mx=6, pic=None, q=0)(m, r) if "Draw an" not in r["text"] else None),
    (r"G4_Area_of_comp", r"Split the shape into A and B|Split it another way", "ms_shape", shp("AB", q="Find the area. Split the shape into A and B.")),
    (r"G4_Area_of_comp", r"Whole(?: rectangle)? − cut-out", "ms_shape", lambda m, r: shp("cut", fr="full" if "whole =" in r["text"] else "one")(m, r)),
    (r"G4_Area_of_comp", r"^Find the area\. Each square is 1 cm", "ms_shape", shp("A", fr="one", pic="grid")),
    (r"G4_Area_of_comp", r"^Find the area of the shape|Split it into rectangles", "ms_shape", shp("A", fr="one")),
    (r"G4_Area_of_comp", r"Find the missing length\. 2\. Find the area", "ms_shape", shp("mA", nm="?", mx=9)),
    (r"G4_Area_of_comp", r"^Which calculation finds the area", "ms_shape", shp("calcA", mx=9)),
    (r"G4_Perimeter_of_rectil", r"^Which sum gives the perimeter", "ms_shape", shp("calcP", mx=7)),
    (SHAPE, r"^Tiny adds.*The perimeter is", "ms_shape", shp("P", fr="tf", mx=7, q=0)),
    (SHAPE, r"^Circle the perimeter\.", "ms_shape", shp("P", fr="abc", mx=6)),
    (r"G4_Perimeter_of_rectil", r"^Find a and b", "ms_shape", shp("abP", q=0)),
    (r"G4_Perimeter_of_rectil", r"^Find a\..*find the perimeter", "ms_shape", shp("mP", nm="a", q=0)),
    (r"G4_Perimeter_of_rectil", r"^Find a\. \|", "ms_shape", shp("m", nm="a", fr="nm")),
    (r"G3_Find_mis", r"^Find side a and side b", "ms_shape", shp("ab", q="Find side a and side b.")),
    (r"G3_Find_mis", r"Circle the number sentence for the missing side", "ms_shape", shp("m", fr="abc", mx=9)),
    (r"G3_Find_mis|G3_Calculate_the", r"(?:Find|Write) the (?:missing side|missing part)\.", "ms_shape", lambda m, r: None if re.search(r"^\| Write the missing part|^\| Write the missing side", r["text"]) else shp("m", mx=9, fr="calc" if re.search(r"\d [+−] \d+ =", r["text"]) else None, long=1 if re.search(r"\d \+ \d+ =", r["text"]) else None, q="Find the missing side.")(m, r)),
    (r"G[34]_Perimeter_of_rectil", r"^\| Find the perimeter\. ", "ms_rect", rect("P")),
    (r"G[34]_Perimeter_of_rectil|G3_Calculate_the", r"^Find the perimeter\. (?:Check off each side as you add it\. )?\|", "ms_shape", lambda m, r: shp("P", fr="given" if re.search(r"\d \+ \d \+", r["text"]) else "sides" if "has sides" in r["text"] else "the" if "The perimeter is" in r["text"] else None, kind="T" if len(nums(r.get("pictext"))) == 8 else None)(m, r)),
    # ---- polygons
    (r"G4_Perimeter_of_poly", r"^A regular (?P<n>octagon|pentagon|hexagon) has sides of (?P<s>\d+) cm\. Find the perimeter", "ms_poly", lambda m, r: reg(m, r, nopic=1)),
    (r"G4_Perimeter_of_poly", r"^A regular (?P<n>octagon|pentagon|hexagon) has a perimeter of (?P<P>\d+) cm\. How long is 1 side", "ms_poly", lambda m, r: reg(m, r, ask="side")),
    (r"G3_Perimeter_of_(?:reg|poly)", r"[Rr]egular (?P<n>octagon|pentagon|hexagon|triangle)|The (?P<n2>triangle) is regular", "ms_poly", lambda m, r: reg(m, r) if re.search(r"^(?:\| )?(?:Find the perimeter|This is a regular|A regular \w+ has sides)", r["text"]) and "Find the perimeter" in r["text"] + ("Find the perimeter" if "Circle the perimeter" in r["text"] else "") else None),
    (r"G3_Perimeter_of_reg", r"octagon.* has 8 equal sides\. Each side is (?P<s>\d+) inches\. (?:Find the perimeter|What is the perimeter)", "ms_poly", lambda m, r: dict(_t="ms_poly", kind="reg", n=8, u="inch", fr="the", nopic=1, mx=5, q="An octagon has 8 equal sides. Each side is {s} inches. Find the perimeter.")),
    (r"G[34]_Perimeter_of_poly|G2_What_is_per", r"Find the perimeter of the (?P<k>triangle|pentagon)\.|^The perimeter is \d+ cm\. Find the missing side|^Find the perimeter\. (?:Add all the sides\. )?\| Perimeter = cm|^Sides with the same mark|^Find the perimeter\. \|$", "ms_poly", lambda m, r: poly(m, r)),
    (r"G4_Perimeter_of_poly", r"^A triangle has sides of", "ms_poly", lambda m, r: dict(kind="tri", mx=10, q="Find the perimeter of the triangle.")),
    (r"G4_Perimeter_of_rectangles", r"^Circle True or False\. \| 5 cm by 3 cm: perimeter", "ms_rect", rect("rows", mx=6, q=0)),
    (r"G3_(?:What|Count|Make)|G5_Shapes", r"^Circle all the shapes with an area of (?P<A>\d+) (?:square|cm)", "ms_count", lambda m, r: cnt("which", mx=int(m.group("A")), q=0)(m, r)),
    # ---- volume
    (r"G4_Cub", r"Circle the shape with the greater volume", "ms_cubes", vol(kind="cmp", mx=8)),
    (r"G4_Cub|G5_Vol", r"hidden", "ms_cubes", lambda m, r: vol(kind="steps", q=0, mx=int(nums(r["answer"])[0]) if "+" not in r["answer"] else 12)(m, r)),
    (r"G5_Vol", r"^A cuboid has (?P<b>\d+) cubes in each layer\. It has (?P<h>\d+) layers", "ms_cubes", vol(kind="layers", nopic=1, mx=18)),
    (r"G4_Cub|G5_Vol", r"(?:Each cube is 1 (?:cm³|cubic inch)\..*Find the volume|Count the cubes\.)(?! Count the cubes in)", "ms_cubes", lambda m, r: vol(kind="layers" if "×" in r["text"] or "G5" in r["lesson"] else None, q=re.sub(r"^\| ", "", r["text"]).split(" | ")[0].split(" [PIC]")[0].replace(" Count 1 layer. Count the layers.", "").replace(" Multiply the 3 lengths.", ""))(m, r) if "in A" not in r["text"] and "Draw" not in r["text"] else None),
    (r"G5_Volume_of_c", r"Count the cubes in A", "ms_solid", lambda m, r: dict(kind="cubes", mx=nums(r["answer"])[-1], q="Count the cubes in A. Count the cubes in B. Find the total.")),
    (r"G5_Volume_of_c", r"^Prism A is .*Find the total volume", "ms_solid", lambda m, r: dict(words=1, mx=44)),
    (r"G5_Volume_of_c", r"^\| Find the volume", "ms_box", vol(fr="one", mx=4)),
    (r"G5_Volume_of_c", r"^(?:Find the volume of the solid|Split the solid into 2 prisms\. Find the volume|The school stage is 2 blocks)", "ms_solid", lambda m, r: dict(u="m" if "m³" in r["answer"] and "cm³" not in r["answer"] else "cm", mx=nums(r["answer"])[-1] or 54, q="Find the volume of the solid.")),
    (r"G5_Volume_of_a", r"^The volume is (?P<V>\d+) c?m³\. The base is (?P<l>\d+) c?m by (?P<w>\d+) c?m\. Find the height", "ms_box", vol(ask="h", fr="x", mx=5)),
    (r"G5_Volume_of_a", r"^The volume is (?P<V>\d+) cm³\. The length is (?P<l>\d+) cm\. The width is (?P<w>\d+) cm\. Find the height", "ms_box", vol(ask="h", fr="x", mx=6)),
    (r"G5_Volume_of_a", r"^A box is (?P<l>\d+) cm long, (?P<w>\d+) cm wide and (?P<h>\d+) cm tall\. Find the volume", "ms_box", vol(nopic=1)),
    (r"G5_Volume_of_a", r"^A classroom is", "ms_box", vol(nopic=1, mx=9, q="A classroom is {h} m tall, {w} m wide and {l} m long. Find its volume.")),
    (r"G5_Volume_of_a", r"^Find the volume\. ", "ms_box", lambda m, r: vol(mx=max(nums(r.get("pictext")) or [6]))(m, r)),
]


def rect_type(m, r):
    """G3 perimeter of rectilinear shapes has rectangles too"""
    f = parts(r["text"])[1]
    if re.search(r"\d+ \+ \d+ = × 2", f):
        return None
    n = len(nums(r.get("pictext")))
    if n <= 2:
        return rect("P")(m, r) | {"_t": "ms_rect"}
    return shp("mP" if "Missing side" in f else "P", q=0, mx=10)(m, r)


def reg(m, r, **k):
    g = m.groupdict()
    n = {"triangle": 3, "pentagon": 5, "hexagon": 6, "octagon": 8}[(g.get("n") or g.get("n2")).lower()]
    p, f = parts(r["text"])
    fr = "both" if re.search(r"\d \+ .*× \d+ =", f) else "given" if re.search(r"\d \+ \d", f) else "sidesx" if "has sides" in f else "x" if re.search(r"\d × \d+ =", f) else "abc" if "Circle" in p else "the" if "perimeter is" in f else "eq"
    d = dict(kind="reg", n=n, fr=fr, u=unit(f + " " + p + " " + (r.get("pictext") or "")), mx=max([x for x in nums(p + " " + f) if x < 13] or [6]))
    if re.search(r"\d", p) and not k:
        d["q"] = re.sub(r"\d+(?= cm)", "{s}", p)
    d.update(k)
    if k.get("ask") == "side":
        d["mx"] = nums(p)[0] / n
    return d


def poly(m, r):
    pt = nums(r.get("pictext"))
    if any(x != int(x) for x in pt):
        return None
    kind = "tri" if len(pt) == 3 else "quad" if len(pt) == 4 else "pent"
    miss = "missing side" in r["text"]
    if "Sides with" in r["text"]:
        return None
    if not pt and not miss:
        return None
    if "Add all the sides" in r["text"] and len(pt) != 3:
        return None
    d = dict(kind="pent" if miss else kind, u=unit(r["text"]), mx=max(pt or [8]))
    if miss:
        d.update(ask="miss", q=0)
    return d




# ---------------------------------------------------------------- length, mass, capacity: units, amounts and stories
UNITS = {"mm": "mm", "cm": "cm", "m": "m", "km": "km", "g": "g", "kg": "kg", "mL": "mL", "L": "L", "dh": "dh", "QR": "QR", "second": "s", "minute": "min", "hour": "h", "day": "day", "week": "week",
         "month": "month", "year": "year", "inch": "inch", "inches": "inch", "foot": "ft", "feet": "ft", "yard": "yd", "ounce": "oz", "pound": "lb", "cup": "cup", "pint": "pt", "quart": "qt", "gallon": "gal"}
UW = r"(mm|cm|km|kg|mL|dh|°C|inches|inch|feet|foot|yards?|ounces?|pounds?|cups?|pints?|quarts?|gallons?|seconds?|minutes?|hours?|days?|weeks?|months?|years?|m|g|L)(?![\w²³])"
AM = re.compile(r"QR (\d+)(?! and)|(\d[\d,]*(?:\.\d+)?) " + UW)
SIZE = {"mm": 1, "cm": 10, "m": 1000, "km": 10 ** 6, "g": 1, "kg": 1000, "mL": 1, "L": 1000, "s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800, "month": 1, "year": 12, "inch": 1, "ft": 12, "yd": 36,
        "oz": 1, "lb": 16, "cup": 1, "pt": 2, "qt": 4, "gal": 16, "dh": 1, "QR": 100}


def key(w):
    return "C" if w == "°C" else UNITS.get(w) or UNITS.get(w.rstrip("s"))


def ams(t):
    """every amount of a text: [(number, unit)]"""
    return [(float(a or b.replace(",", "")), "QR" if a else key(u)) for a, b, u in AM.findall(t)]


def eqs(t):
    """the unit pairs of "3 kg = 3,000 g" lines, the bigger unit first, and the biggest number of the bigger unit"""
    out, mx = [], 1
    A = [(m.start(), m.end(), "QR" if m.group(1) else key(m.group(3)), float((m.group(1) or m.group(2)).replace(",", ""))) for m in AM.finditer(t)]
    for x, y in zip(A, A[1:]):
        if t[x[1]:y[0]].strip() in ("=", "≈") and x[2] != y[2]:
            b, sm = (x, y) if SIZE[x[2]] > SIZE[y[2]] else (y, x)
            out.append([b[2], sm[2]])
            mx = max(mx, b[3])
    return out, mx


def claim(**k):
    def go(m, r):
        p, f = parts(r["text"])
        if len(re.findall("True False", f)) > 1:
            pr, mx = eqs(f)
            if len(pr) < 2 or re.search(r"[+−≈]|\d\.\d", f):
                return None
            return dict(ask="rows", pairs=pr, mx=mx, q=0)
        pr, mx = eqs(p + " " + f)
        if not pr or re.search(r"\d\.\d", p):
            return None
        two = re.search(r"\d+ (m|kg|L|cm|km) \d+ (cm|g|mL|mm|m) =", p + " " + f)
        d = dict(ask="mixed" if two else "one", pairs=[[key(two.group(1)), key(two.group(2))]] if two else pr[:1], mx=mx, q=0)
        if not two and re.search(r"= ?(?:%s)\s*$" % UW, f):
            d["box"] = 1
        d.update(k)
        return d
    return go


def circle(say=None, of=None, **k):
    """Circle the longer length: the amounts are the choices"""
    def go(m, r):
        p, f = parts(r["text"])
        whole = (p + " " + f).strip()
        a = ams(re.sub(r"\d[\d,]* \w+ = \w+|QR \d+ = dh", "", f) or whole)
        if len(a) < 2 and not f:
            a = ams(whole)
        q = re.sub(r"\s*(?:\d+\. )", " ", p).strip()
        w = re.search(r"(longest|shortest|coldest|longer|shorter|heavier|lighter|greatest|greater|smaller)", whole)
        us = {u for _, u in a}
        if not w or len(a) < 2 or None in us or any(x != int(x) for x, _ in a):
            return None
        d = dict(say=w.group(1), of=of or ("length" if us & {"mm", "cm", "m", "km", "inch", "ft"} else "mass" if us & {"g", "kg"} else "amount" if us & {"cup", "pt", "qt", "gal"} else "capacity" if us & {"mL", "L"} else "value" if us & {"dh", "QR"} else "temperature" if "C" in us else "time"))
        if len(us) == 1:
            d.update(u=a[0][1], n=min(4, len(a)), mx=max(x for x, _ in a))
        else:
            us = sorted(us, key=lambda u: -SIZE[u])
            if len(us) != 2:
                return None
            d.update(pair=us, mx=max(x for x, u in a if u == us[0]))
            if re.search(r"\d \w+ = \w+|QR \d+ = dh", f):
                d["box"] = 1
        d["q"] = "Circle the %s %s." % (d["say"], d["of"])
        d.update(k)
        return d
    return go


def ordr(m, r):
    p, f = parts(r["text"])
    a = ams(f or p)
    us = sorted({u for _, u in a}, key=lambda u: -SIZE.get(u, 0))
    if len(a) != 3 or len(us) > 2 or any(x != int(x) for x, _ in a):
        return None
    down = bool(re.search(r"Start with the (?:longest|greatest)|longest to shortest", p))
    d = dict(q=0, mx=max(x for x, u in a if u == us[0]), down=int(down))
    d.update({"u": us[0]} if len(us) == 1 else {"pair": us})
    return d


THING = r"(?:The |A |An )?((?:[A-Za-z]+['’]s )?[a-z ]+?) (?:is|has a mass of) \{"


def story(names, e, u=None, bar=0, **k):
    """the lesson's story: its numbers in order get the names (a "." keeps a number as it is)"""
    def go(m, r):
        p, f = parts(r["text"])
        p = re.sub(r"\s*(?:Write the lengths in the bars\.|Draw a bar model\.|Use the column method\.|Subtract in columns\.|Write it in m and cm\.|Write the answer in g\.|Circle it\.|\d\. (?=[A-Z]).*)", "", p).strip()
        it = list(INT.finditer(p))
        if len(it) != len(names):
            return None
        q, last, v = "", 0, {}
        for x, nm in zip(it, names):
            if nm == ".":
                continue
            n = float(x.group().replace(",", ""))
            if n != int(n):
                return None
            v[nm] = int(n)
            q += p[last:x.start()] + "{" + nm + "}"
            last = x.end()
        q += p[last:]
        us = u or next((w for w in (key(y) for y in re.findall(UW + r"\s*$", f)) if w), None) or (ams(p) or [(0, "cm")])[-1][1]
        ee = e
        if e == "diff":
            ee = "a-b" if v["a"] > v["b"] else "b-a"
        d = dict(q=q, v=v, e=ee, u=us)
        g = re.match(r"^(\d+)( %s)? ([+−×]) (\d+)( %s)? =" % (UW, UW), f)
        back = {n: nm for nm, n in v.items()}
        if g and not bar:
            x, y = int(g.group(1)), int(g.group(5))
            if x in back and y in back and x != y:
                w1, w2 = (g.group(2) or ""), (g.group(6) or "")
                d["f"] = "{%s}%s %s {%s}%s = [] %s" % (back[x], w1, g.group(4), back[y], w2, {"inch": "inches"}.get(us, us))
        if bar:
            n2 = [re.sub(r"(?i)^the ", "", x) for x in re.findall(THING, q)]
            if len(n2) == 2:
                d["bar"] = n2 + (["find"] if bar == 2 else [])
                d["f"] = "? = [] " + {"inch": "inches"}.get(us, us)
        d.update(k)
        return d
    return go


def best(k, ask):
    return lambda m, r: dict(fact=k, ask=ask, q=0, mx=0)


def kind_of(t):
    t = t.lower()
    if re.search(r"inches|feet|foot", t) and not re.search(r"\bcm|meters", t.split("|")[-1]) or re.search(r"inches.*feet", t):
        return "clen"
    if re.search(r"ounces|pounds", t):
        return "cmass"
    if re.search(r"seconds|minutes|hours", t):
        return "time"
    if re.search(r"\bml\b|\bl\b", t):
        return "cap"
    if re.search(r"\b(g|kg)\b", t):
        return "mass"
    return "len"


def best_any(m, r):
    p, f = parts(r["text"])
    est = len(re.findall(r"\d", f)) > 0 and not re.search(r"___", p)
    return dict(fact=kind_of(p + " | " + f), ask="est" if est else "unit", q=0)


def sumf(**k):
    """one unit or two, from the numbers of the lesson's calculation"""
    def go(m, r):
        p, f = parts(r["text"])
        t = p + " " + f
        a = ams(t)
        d = dict(q=0, op="−" if re.search(r"−|[Ss]ubtract|difference|left", t) else "+")
        two = re.findall(r"(\d+) (L|kg|m) (\d+) (mL|g|cm)", t)
        if two:
            d.update(kind="two", pair=[two[0][1], two[0][3]], mx=max(int(x[0]) for x in two))
            d["fr"] = "steps" if re.search(r"\d+ (?:L|kg) [+−] \d+ (?:L|kg) =", f) else "line" if re.match(r"\d", f) else None
        elif len({u for _, u in a}) == 1:
            u, mx = a[0][1], max(x for x, _ in a)
            rd = 100 if all(x % 100 == 0 for x, _ in a) else 50 if mx > 100 and all(x % 50 == 0 for x, _ in a) else 0
            d.update(kind="one", u=u, mx=mx // 100 if rd else mx, round=rd, col=int(bool(re.search("column", t))))
        elif re.search(r"= (?:mm|cm|m) \d+ (?:mm|cm|m) [+−]|^\d+ (?:mm|cm) [+−]", f) or "Convert first" in p:
            us = sorted({u for _, u in a}, key=lambda u: -SIZE[u])
            d.update(kind="mix", pair=us, mx=max(x for x, u in a if u == us[0]))
        else:
            return None
        d.update(k)
        return d
    return go


def whole(pair, w=1000, **k):
    def go(m, r):
        p, f = parts(r["text"])
        b = [x for x, u in ams(p + " " + f) if u == pair[1] and x < w]
        if not b:
            return None
        x = b[0]
        # the level of the lesson's own number: whole hundreds, then 50s, then 10s
        d = dict(kind="whole", op="−", w=w, pair=pair, mx=0, fr=None if re.search(r"−.*=", f) else "abc" if re.search(r"\ba\)", f) else "one", q=0)
        d.update(k)
        if d.get("q") == 1:
            d["q"] = re.sub(r"(?<![\d,])%d(?= %s)" % (int(x), pair[1]), "{b}", p)
            d["q"] = re.sub(r" Circle it\.", "", d["q"])
        return d
    return go


def rate(k):
    def go(m, r):
        p, f = parts(r["text"])
        back = bool(re.search(r"cm to inches|km (?:≈|to) ?miles|km is about miles|lb to kg|cm is about inches", p + " " + f))
        a = ams(f) or ams(re.sub(r"\d+ \w+ ≈ [\d.]+ \w+", "", p))
        n = re.search(r"(\d+) (?:miles|km|cm|inches|kg)", f) or re.search(r"(?:Convert|[.] )\s*(\d+)", p)
        return dict(fact=k, back=int(back), q=0, mx=0)
    return go


L_ALL = r"."
UNIT_RULES = [
    # the best unit and the best estimate
    (L_ALL, r"Circle the best unit (?:to measure|for)|Circle the better unit for a pencil|___ .*Circle the unit|^Circle the unit\. \| (?:Sleep|Clap|A school)", "ms_best", best_any),
    (L_ALL, r"[Cc]ircle the bes?t?t?e?r? ?(?:best |better )?estimate for the (?:length|mass|height|capacity|time)|A big bottle of water\. Circle the best estimate|Find the best estimate for the mass|^About how (?:long|tall) is .*Circle|A paper clip has a mass of about|What is the best estimate for a school day|Circle the time (?:it takes to brush|for 5 star)", "ms_best", best_any),
    (L_ALL, r"Circle g or kg for each", "ms_best", best("mass", "unit")),
    (L_ALL, r"^Circle the better estimate\. \| A cup of water", "ms_best", best("cap", "est")),
    # changing units: True or False
    (L_ALL, r"True False", "ms_claim", claim()),
    (L_ALL, r"Yes No.*=|Is Tiny right.*Yes No", "ms_claim", claim()),
    # the longer amount
    (L_ALL, r"[Cc]ircle the (?:longer|longest|shorter|shortest|heavier|greater|coldest|lighter) (?:length|time|mass|capacity|amount|money|unit|lengths)?.*\d", "ms_circle", circle()),
    (L_ALL, r"^Circle the longest\.|Which temperature is the coldest", "ms_circle", circle()),
    (L_ALL, r"Which is longer: \d", "ms_circle", circle()),
    (L_ALL, r"^Order (?:the lengths|the heights|from shortest|the times)\b.*\d", "ms_ord", ordr),
    # add and subtract
    (r"Add_lengths|Subtract_lengths", r"\d+ cm [+−] \d+ cm = cm$|Add the lengths|^Subtract\. \||in columns\.|Convert first|^Add \d+ mm and", "ms_sum", sumf()),
    (r"Add_lengths", r"Complete the column addition", "ms_sum", dict(kind="one", u="cm", col=1, mx=50, q=0)),
    (r"Subtract_lengths", r"Complete the column subtraction", "ms_sum", dict(kind="one", u="cm", col=1, op="−", mx=70, q=0)),
    (r"Subtract_lengths", r"ribbon is 1 m long\. \d+ cm is cut", "ms_sum", whole(["m", "cm"], 100, q=1)),
    (r"capacity_and_volume", r"^Find 1 L − \d+ mL|Which is the same as 1 L −", "ms_sum", whole(["L", "mL"], q=1)),
    (r"capacity_and_volume|subtract_mass", r"^(?:Add|Subtract|Complete)\b.*\d+ m?[Lg]|^Find the total mass\. \| \d+ g \+|Find the difference between \d+ g", "ms_sum", sumf()),
    (r"capacity_and_volume", r"A bottle has 1 L of water\. Ali drinks", "ms_sum", whole(["L", "mL"], q=1)),
    (r"subtract_mass|capacity_and_volume", r"^(?P<w>A \w+|Flour) (?:is|has) (?P<A>\d+) (kg|L) (?P<a>\d+) (g|mL)(?P<o> of water)?\. (?P<x>A \w+|Sugar|Huda) (?:is|uses) (?P<B>\d+) (?:kg|L) (?P<b>\d+)", "ms_sum",
     lambda m, r: dict(kind="two", pair=[m.group(3), m.group(5)], op="+" if "total" in r["text"] else "−", fr="abc" if "Circle" in r["text"] else None, mx=max(int(m.group("A")), int(m.group("B"))))),
    # stories with the lesson's own words
    (r"bar_models", r"\d+ (?:cm|inches) (?:longer|shorter)\. Find the length", "ms_story", lambda m, r: story("ab", "a+b" if "longer" in m.group() else "a-b", bar=2)(m, r)),
    (r"bar_models", r"Find how much (?:longer|shorter)", "ms_story", story("ab", "diff", bar=1)),
    (r"bar_models|Subtract_lengths", r"(?:starts on the|line)", "ms_story", story("ab", "diff", u="m")),
    (r"Add_lengths", r"^A .*Find the total", "ms_story", lambda m, r: story("ab", "a+b", u="cm", two=1 if "m and cm" in r["text"] else 0)(m, r)),
    (r"subtract_mass", r"The glass and juice", "ms_story", story("ab", "b-a")),
    (r"subtract_mass", r"Noor has \d+ g of dates", "ms_story", story("ab", "a-b", u="g")),
    (r"Measure_and_estimate_mass", r"A bag of rice is|A pitcher has \d+ mL", "ms_story", lambda m, r: story("ab", "a+b" if "total" in r["text"] else "a-b")(m, r)),
    (r"Measurement_word", r"walks \d+ m to school", "ms_story", story("aa", "2a", u="m")),
    (r"Measurement_word", r"bus goes \d+ km", "ms_story", story("aa", "2a", u="km")),
    (r"Measurement_word", r"1 L of (?:water|juice)\. .*Each cup is", "ms_story", story(".nb", "W-nb", u="mL", sm="n")),
    (r"Measurement_word|metric_measures", r"mass of \d kg\. Sara uses|has \d kg of rice\. Ali uses", "ms_story", story("ab", "kW-b", u="g", sm="a")),
    (r"Measurement_word", r"holds \d L of water\. Each cup", "ms_story", story("ab", "kW/b", u="none", un="cups", sm="a")),
    (r"Measurement_word", r"minutes each day", "ms_story", story("an", "n*a", u="min")),
    (r"Measurement_word", r"^1 apple has", "ms_story", story(".an", "n*a", u="g")),
    (r"metric_measures", r"A package has a mass of", "ms_story", story("an", "n*a", u="g", dec="kg")),
    (r"metric_measures", r"bag of apples has a mass", "ms_story", story("an", "n*a", u="g", dec="kg")),
    (r"metric_measures", r"times as long", "ms_story", story("an", "n*a", u="cm", dec="m", w=100)),
    (r"metric_measures", r"running track is", "ms_story", story("an", "n*a", u="m", dec="km")),
    (r"metric_measures", r"swims \d+ lengths", "ms_story", story("an", "n*a", u="m")),
    (r"Estimate_capacity", r"half full\. \d+ mL is inside\. Estimate", "ms_story", story("a", "half", u="mL")),
    (r"Estimate_capacity", r"quarter full(?: with|\.) \d+ mL(?: is)? inside\. Estimate", "ms_story", lambda m, r: None if "= L" in r["text"] else story("a", "4a", u="mL")(m, r)),
    (r"Temperature", r"It gets \d+ °C (?:warmer|colder)", "ms_story", lambda m, r: story("ab", "a+b" if "warmer" in m.group() else "a-b", u="C", un="°C")(m, r)),
    (r"Measure_capacity", r"cups fill 1 \w+\. How many cups fill \d", "ms_story", story("a.n", "n*a", u="cup", sm="an")),
    (r"millilitres", r"^1 spoon holds", "ms_story", story(".an", "n*a", u="mL", sm="n")),
    # metric and customary
    (r"metric_and_imperial", r"inch(?:es)?\b.*cm|cm to inches", "ms_rate", rate("inch")),
    (r"metric_and_imperial", r"1 kg ≈ 2\.2 lb.*\d kg is about", "ms_rate", rate("kg")),
    (r"metric_and_imperial", r"1 mile ≈ 1\.6 km", "ms_rate", rate("mile")),
    (r"Miles_and_kilometres", r"Convert \d+ (?:km|miles)|\d+ miles ≈ km|\d+ km ≈ miles", "ms_rate", rate("m58")),
]
# ---------------------------------------------------------------- scales, rulers, cubes and the things to compare
def svg_of(r):
    return getattr(r.get("pic"), "svg", "") or ""


def low(ask, pic, **k):
    return dict(ask=ask, pic=pic, q=0, **k)


SCALE_RULES = [
    (r"Use_scales", r"^Find what each interval is worth", "ms_scale", dict(ask="worth", q=0)),
    (r"Use_scales", r"^Write the numbers the arrows point to", "ms_scale", dict(ask="two", q=0)),
    (r"Use_scales", r"^Find 1 interval", "ms_scale", dict(ask="both", q=0)),
    (r"Use_scales", r"^Write the numbers on the marks", "ms_scale", dict(ask="fill", q=0)),
    (r"Use_scales", r"^Write the number the arrow points to", "ms_scale", dict(ask="read", q=0)),
    (r"Measure_mass_in_kilo", r"^Find what each interval is worth", "ms_scale", dict(ask="worth", q=0)),
    (r"Measure_mass_in_kilo", r"^Write the mass\. \| kg$", "ms_dial", dict(kind="kg", q=0)),
    (r"Measure_mass_in_kilo", r"^Write the mass\. \| (Each interval is g\. )?kg g$", "ms_dial", lambda m, r: dict(kind="kgg", q=0) if "<circle" in svg_of(r) else dict(_t="ms_scale", ask="both" if m.group(1) else "read", u="kg", q=0)),
    (r"Measure_in_grams", r"^Read the scale\. \| g$", "ms_dial", dict(kind="g", q=0)),
    (r"Measure_in_grams", r"^Add the weights", "ms_weights", lambda m, r: dict(q=0, bare=0 if "+" in r["text"] else 1)),
    (r"Measure_in_millilitres", r"^Read the volume\. \| mL$", "ms_pitcher", dict(kind="ml", q=0)),
    (r"Measure_capacity_and_volume", r"^(?:Write|Find) the volume\. \| (Each interval is mL\. )?(?:The volume is )?(L )?mL\.?$", "ms_pitcher",
     lambda m, r: dict(kind="L2" if m.group(2) else "L1", both=1 if m.group(1) else 0, half=0 if m.group(2) or "500 mL" not in (r.get("pictext") or "") + svg_of(r) else 1, q=0)),
    (r"Temperature", r"^Read the thermometer\. \| 1 mark|^Each mark is worth the same", "ms_therm", dict(q=0)),
    (r"Temperature", r"^Read the thermometer", "ms_therm", dict(bare=1, q=0)),
    (r"Temperature", r"^Which is (warmer|colder)\?", "ms_therm", lambda m, r: dict(ask="warm", cold=int(m.group(1) == "colder"), q=0)),
    (r"inch", r"nearest (half|quarter) inch.*\| inches$|^\| Find the length to the nearest (half) inch", "ms_inch", lambda m, r: dict(d=4 if m.group(1) == "quarter" else 2, q=0)),
    (r"inch", r"^Write the mark the arrow points to", "ms_inch", dict(ask="mark", d=4, q=0)),
    (r"Measure_in_millimetres", r"arrow A points to", "ms_inch", dict(ask="mm", one=1, q=0)),
    (r"Measure_in_millimetres", r"^Find the lengths that the arrows", "ms_inch", dict(ask="mm", q=0)),
    (r"length_using_objects", r"says: .*Yes or No", "ms_cubelen", lambda m, r: None if re.search(r"gaps|different obj", r["answer"]) else dict(ask="claim", off=1 if "start" in r["answer"] else 0, q=0)),
    (r"length_using_objects", r"^Count the paper clips|^Now measure the same pencil with paper clips", "ms_cubelen", dict(unit="clips", q="Count the paper clips. How long is the {x}?")),
    (r"length_using_objects", r"^Count the cubes\. How long", "ms_cubelen", dict(q="Count the cubes. How long is the {x}?")),
    (r"G1_Measure_in_centimetres", r"starts over cube", "ms_cubelen", dict(look="g1", off=1, q=0)),
    (r"G1_Measure_in_centimetres|K_Measure_length_in", r"How many cubes long", "ms_cubelen", dict(look="g1", q=0)),
    (r"G1_Measure_in_centimetres", r"How tall is the tower", "ms_cubelen", dict(tall=1, q=0)),
    (r"PK_Compare_height", r"^Count the cubes in the tower", "ms_cubelen", dict(tall=1, q=0)),
    (r"on_a_number_line", r"^Find \d+ ([+−]) \d+\.|^\d+ ([+−]) \d+ = \?", "ms_jumps", lambda m, r: dict(op=m.group(1) or m.group(2), tens=int(bool(re.search(r"[+−] \d0\b", r["text"]))), q=0)),
    (r"on_a_number_line", r"^Write the number sentence for these jumps\. \| ([+−])", "ms_jumps", lambda m, r: dict(ask="write", op=m.group(1), q=0)),
    (r"on_a_number_line", r"^\w+ has (?P<a>\d+) riyals\. \w+ gets (?P<b>\d+) riyals more\. Draw", "ms_jumps",
     lambda m, r: dict(tens=1, u="riyals", q=re.sub(r"\d+", "{b}", re.sub(r"\d+", "{a}", r["text"].split(" Draw")[0], count=1), count=1) + " How many riyals now?")),
]
THING_RULES = [
    (r"Order_lengths", r"^Order the (bars|lines|towers)\b.*?(?:Start with the|from) (\w+)", "ms_abc", lambda m, r: low("order", {"bars": "bar", "lines": "line", "towers": "tower"}[m.group(1)], down=int(m.group(2) in ("tallest", "longest")), lab=int(" cm" in svg_of(r)))),
    (r"Order_lengths|objects|Compare_height", r"^(?:\| )?Circle the (taller|tallest) tower", "ms_abc", lambda m, r: low("most", "tower", n3=int(m.group(1) == "tallest"))),
    (r"Compare_lengths_and_heights", r"^Order the lengths\. Start with the (\w+)\. \|$", "ms_abc", lambda m, r: low("order", "bar", down=int(m.group(1) == "longest"), lab=1)),
    (r"with_a_string", r"^Order the lengths\. Start with the (\w+)", "ms_abc", lambda m, r: low("order", "bar", down=int(m.group(1) == "longest"))),
    (r"Compare_lengths_and_heights", r"^Circle the word\. \| (?:A|B) is (?:___ than|longer shorter than|shorter longer than)", "ms_abc", lambda m, r: low("word", "bar", lab=int(r["grade"] == "G1"))),
    (r"Compare_lengths_and_heights", r"^Measure both.*Write <", "ms_both", dict(q=0)),
    (r"in_centimetres", r"^Which (?:line|ribbon) is longer", "ms_both", dict(ask="longer", q=0)),
    (r"bar_models", r"^\| Circle the longer bar", "ms_abc", low("most", "bar")),
    (r"Compare_lengths", r"^\| Circle the longer bar", "ms_abc", low("most", "bar")),
    (r"objects|Compare_length", r"^\| Circle the longer (?:ribbon|one)|^Circle the longer one", "ms_abc", low("most", "bar")),
    (r"with_a_string", r"The string is as long as.*Which is (longer|shorter)|^Which is (longer|shorter), the.*string", "ms_string", lambda m, r: dict(ask=m.group(1) or m.group(2), same=int(bool(m.group(1))), q=0)),
    (r"[Vv]olume|[Cc]apacity", r"^(?:Glass|Bottle|Pitcher) [AB] has ___ water|^Circle the word\. \| The volume in A", "ms_abc", low("word", "water")),
    (r"[Vv]olume|[Cc]apacity", r"^(?:\| )?Circle the glass with (the most|the least|more|less)", "ms_abc", lambda m, r: low("least" if "l" == m.group(1).split()[-1][0] else "most", "water", n3=int("the" in m.group(1)))),
    (r"[Vv]olume|[Cc]apacity", r"^Order (?:from (least|most)|the glasses\. Start with the (least|most))", "ms_abc", lambda m, r: low("order", "water", down=int("most" in (m.group(1), m.group(2))))),
    (r"G1_Compare_volume", r"^Write <, > or =\. \| A B$", "ms_abc", low("sign", "water")),
    (r"[Vv]olume|[Cc]apacity|empty", r"^(?:\| )?Circle the (?:glass that is|full|empty|nearly full|nearly empty) ?(?:glass)?", "ms_full", dict(ask="which", q=0)),
    (r"[Vv]olume|[Cc]apacity|empty", r"^(?:\| )?Circle the words?\. (?:\| )?(?:\[PIC\] )?(.*(?:full|empty))$", "ms_full", lambda m, r: dict(q=0, nohalf=int("half" not in m.group(1)))),
    (r"Measure_capacity", r"^Count the full cups(?: that fill the \w+)?\. \| (.*)", "ms_cups", lambda m, r: dict(q=0, cap=int("capacity" in m.group(1)))),
    (r"Compare_capacity|Measure_capacity", r"Count the cups\. Write <", "ms_cups", dict(ask="sign", q=0)),
    (r"Compare_capacity|Measure_capacity", r"greater capacity|(greatest) capacity", "ms_cups", lambda m, r: dict(ask="more", q=0, n=3 if m.group(1) else 0)),
    (r"Compare_capacity|Measure_capacity", r"smaller capacity", "ms_cups", dict(ask="less", q=0)),
    (r"PK_Compare_capacity_spring|K_Compare_capacity", r"^(?:\| )?How many cups (?:of water )?fill the", "ms_cups", dict(q=0)),
    (r"PK_Compare_capacity_spring", r"holds the most", "ms_cups", dict(ask="more", n=3, q=0)),
    (r"Sort_count", r"^Count each .*Find the total", "ms_groups", dict(q=0)),
    (r"Sort_count", r"^Count each group\. Circle the group with (more|fewer)", "ms_groups", lambda m, r: dict(ask=m.group(1), q=0)),
    (r"Compare_mass", r"^How much heavier", "ms_bal", dict(fr=1, q=0)),
    (r"Compare_mass", r"^Count the cubes\. Circle the (heavier|lighter) one", "ms_bal", lambda m, r: dict(ask=m.group(1), q=0)),
    (r"Compare_mass", r"^Order from lightest", "ms_bal", dict(ask="order", q=0)),
    (r"Compare_mass", r"balances? \d+ cubes\. .*Circle the (heavier|lighter)", "ms_bal", lambda m, r: dict(ask=m.group(1), words=1, q=0)),
    (r"Measure_mass", r"^Circle the heavier one", "ms_bal", dict(ask="heavier", q=0)),
]
# ---------------------------------------------------------------- time
def kind_t(w):
    """the kind of clock time of the words "quarter to 6", "25 minutes past 3", "4 o'clock" (time2.js KINDS)"""
    if re.search(r"o.clock", w):
        return "hour"
    for a, b in (("half past", "half"), ("quarter past", "qp"), ("quarter to", "qt")):
        if a in w:
            return b
    m = re.search(r"(\d+) minutes? (past|to) \d+", w)
    return (("" if int(m.group(1)) % 5 == 0 else "m") + (m.group(2) if int(m.group(1)) % 5 == 0 else m.group(2)[0])) if m else None


def tclock(ask):
    def go(m, r):
        w = m.group(1) if m.lastindex else re.sub(r"^(?:True|False)\.? ?", "", r["answer"])
        k = kind_t(w)
        f = re.search(r"(half past|quarter past|quarter to|o.clock)", r["text"].split(" | ", 1)[-1])
        if not k and f and ask == "write":
            k = kind_t(f.group(1) + " 1")
        return dict(kind=k, ask=ask, q=0) if k else None
    return go


TM = r"\d{1,2}:\d\d"


def tdur(ask):
    """the start, the length and the end of the lesson's own problem: its size and its words"""
    def go(m, r):
        p, f = parts(r["text"])
        t = p + " " + f
        tt = re.findall(r"(?<!\d)" + TM + r"(?: [ap]\.m\.)?", t)
        ap = re.search(r"[ap]\.m\.", t)
        svg = svg_of(r)
        dig = re.findall(r">(%s)<" % TM, svg)
        d = dict(ask=ask, ap=ap.group(0) if ap else None, q=0)
        mn = lambda x: int(x.split(":")[0]) % 12 * 60 + int(x.split(":")[1][:2])
        if ask == "dur":
            if not tt:
                d["pic"] = "digital" if len(dig) == 2 and "clock showing" not in svg else "clocks"
                x = [int(v) for v in re.findall(r"\d+", r["answer"])]
                d["mx"] = 3 if "hour" in r["answer"] else 2 if len(x) > 2 else 1
                return d
            if len(tt) != 2:
                return None
            a, b = mn(tt[0]), mn(tt[1])
            ln = (b - a) % 720
            d["pic"] = "line" if "time line" in p else "clocks" if "<circle" in svg else None
            if not re.search(r"Find the duration", p):
                d["q"] = p.replace(tt[0], "{s}", 1).replace(tt[1], "{e}", 1)
        else:
            L = re.search(r"(?:(\d+) hours?)?(?: and )?(?:(\d+) minutes)?(?=\. (?:Find|It ends|Circle))|lasts (?:(\d+) hours?)?(?: and )?(?:(\d+) minutes)?", p)
            L = re.search(r"(?:lasts|reads for) ((?:(\d+) hours?)?(?: and )?(?:(\d+) minutes)?)", p)
            if not L or len(tt) != 1:
                return None
            ln = 60 * int(L.group(2) or 0) + int(L.group(3) or 0)
            a = mn(tt[0]) - (ln if ask == "start" else 0)
            d["q"] = p.replace(L.group(1), "{d}", 1).replace(tt[0], "{s}" if ask == "end" else "{e}", 1)
            if "Circle" in p:
                d["abc"] = 1
                d["q"] = re.sub(r"Circle the (end|start) time", r"Circle the \1 time", d["q"])
        o = a % 60 + ln % 60
        d["mx"] = (3 if o < 60 else 4) if ln >= 60 else 2 if o > 60 else 0 if a % 10 == 0 and ln % 10 == 0 else 1
        return d
    return go


TIME = [
    (r".", r"^Circle the clock that shows ([^.]+)\.", "ms_tclock", tclock("clock")),
    (r"time|clock|past|quarter", r"^Circle the time\. \||^\| What time is it\? \[PIC\] quarter|^Circle past or to\. Write", "ms_tclock", tclock("words")),
    (r"[Tt]ime|clock|past|quarter|hour", r"says: “It is .*Circle True or False|draws half past", "ms_tclock", tclock("tf")),
    (r"hour|clock|past|quarter|Tell", r"^What time is it\? \| (?!.*:)|^\| (?:It is quarter past what|Write the hour)|^Write the time\. \| (?:It is half past|minutes (?:past|to))", "ms_tclock", tclock("write")),
    (r".", r"^Find the duration|gets to the park at|A lesson starts at.*ends at|^\| Find the minutes from|^\| From \d+:\d+ to", "ms_tdur", tdur("dur")),
    (r".", r"Find the end time|Circle the end time", "ms_tdur", tdur("end")),
    (r".", r"Find the start time", "ms_tdur", tdur("start")),
    (r".", r"Circle the longer time\. \|", "ms_tcmp", dict(q=0)),
    (r".", r"^Compare the durations", "ms_tcmp", dict(ask="sign", q=0)),
    (r"[Dd]ay|time", r"^Today is \w+\. (?:Circle|Find) (yesterday|tomorrow)\. (?!Find)", "ms_day", lambda m, r: dict(ask=m.group(1), q=0)),
    (r".", r"^(?:Which|Circle the missing) (day|month)(?: is missing\?|\.)|^\| Write the missing (month)", "ms_day", lambda m, r: dict(of=m.group(1) or m.group(2), ask="missing", q=0)),
    (r".", r"(?:Circle|Find|Write|Which(?: is)?) the (day|month) (after|before) [A-Z]|(?:What|Which) (day|month) (?:comes|is) (after|before) [A-Z]", "ms_day", lambda m, r: dict(of=m.group(1) or m.group(3), ask=m.group(2) or m.group(4), q=0)),
    (r"Minutes_in", r"^How many minutes in (?:a quarter|half|three)", "ms_part", dict(q=0)),
    (r"Minutes_in", r"^Circle the time for", "ms_part", dict(ask="pick", q=0)),
    (r"Minutes_in", r"^Write <, > or =", "ms_part", dict(ask="sign", q=0)),
    (r"24_hour|24", r"^Which is \d+:\d\d p|^Which is the same as \d\d:", "ms_t24", lambda m, r: dict(dir="from24" if "same as" in m.group(0) else None, ask="pick", q=0)),
    (r"24_hour|24", r"True False", "ms_t24", lambda m, r: dict(dir="from24" if "from_the" in r["lesson"] else None, ask="tf", q=0) if ".m." in r["text"] else None),
]
# ---------------------------------------------------------------- money
QD = r"QR \d+ and \d+ dh"


def cash_lv(r):
    a = r["answer"]
    return 2 if "QR" in a or "150" in a else 0 if r["grade"] == "K" else 1


def big(e, **k):
    """riyals and dirhams: the lesson's words with {x} {y} for its amounts, in order"""
    def go(m, r):
        p, f = parts(r["text"])
        p = re.sub(r" (?:Circle it\.|Count (?:on|up) to (?:find the difference|subtract)\.)", "", p)
        a = [x.group() for x in re.finditer(r"QR \d+(?: and \d+ dh)?", p)]
        d = dict(e=e, q=0)
        c = [int(re.search(r"QR (\d+)", x).group(1)) * 100 + int((re.search(r"and (\d+) dh", x) or [0, 0])[1]) for x in a]
        if e == "diff":
            if len(c) != 2 or c[0] == c[1]:
                return None
            up = c[1] > c[0]
            e2 = "w-y" if max(c) % 100 == 0 else "x-y"
            d.update(e=e2)
            if k.get("words"):
                d["q"] = p.replace(a[0], "{y}" if up else "{x}", 1).replace(a[1], "{x}" if up else "{y}", 1)
        elif k.get("words"):
            q = p
            for x, nm in zip(a, "xy"):
                q = q.replace(x, "{" + nm + "}", 1)
            q = re.sub(r"(?<=cost of )\d(?= )", "{n}", q)
            if re.search(r"\d", re.sub(r"\{\w\}", "", q.replace("buys 2 drinks", "buys drinks"))) or len(a) > 2:
                return None
            d["q"] = q
        if d["e"] in ("x+y", "x-y") and len(c) == 2:
            carry = c[0] % 100 + c[1] % 100 >= 100 if d["e"] == "x+y" else max(c) % 100 < min(c) % 100
            d["easy"] = 0 if carry else 1
        d.update({x: y for x, y in k.items() if x != "words"})
        return d
    return go


MONEY = [
    (r"Recognise_coins", r"^(?:Name each coin\. )?Circle the \d+ dh coin|^\| Circle the number", "ms_coin", lambda m, r: None if "number" in m.group(0) else dict(q=0)),
    (r"Count_in_coins", r"^\| Circle the 5 dh coin", "ms_coin", dict(q=0)),
    (r"coins|money|pence", r"^Circle the coin (?:with the (greatest|smallest) value|worth the most)", "ms_coin", lambda m, r: dict(ask="least" if m.group(1) == "smallest" else "most", q=0)),
    (r"pence", r"^\| Circle the coin with the greater value", "ms_coin", dict(ask="most", q=0)),
    (r"coins", r"^How many \d+ dh coins\?", "ms_coin", dict(ask="count", q=0)),
    (r"coins", r"^Coins and notes\. How many", "ms_coin", dict(ask="kinds", q=0)),
    (r"Count_in_coins", r"^Count the (\d+) dh coins|^Count in (\d+)s\. Find the total", "ms_same", lambda m, r: dict(d=int(m.group(1) or m.group(2)), mx=int(re.findall(r"(\d+) dirhams", r["answer"])[-1]) // int(m.group(1) or m.group(2)), q=0)),
    (r"Count_in_coins", r"costs (\d+) dirhams\. How many 10 dh coins", "ms_same", lambda m, r: dict(d=10, ask="need", mx=int(m.group(1)) // 10, q=0)),
    (r"Count_money_pence", r"^How much money\? \| (?:4 coins of 10 dh )?dh$", "ms_same", lambda m, r: same_coins(r)),
    (r"Count_in_coins", r"^Which is more\?", "ms_cash", dict(q=0)),
    (r"pence|money", r"^Who has more money\?|^Which is more money: \d", "ms_cash", dict(lv=2, q=0)),
    (r"money", r"^Count each box\. Then write|^Write <, > or =\. \| A B$", "ms_cash", dict(lv=2, ask="sign", q=0)),
    (r"Pounds_and_pence", r"^Circle the money with the greater value", "ms_circle", dict(pair=["QR", "dh"], say="greater", of="value", q="Circle the money with the greater value.", mx=5)),
    (r"Compare_amounts", r"^Order from (smallest|greatest)", "ms_mord", lambda m, r: dict(n=4, down=int(m.group(1) == "greatest"), big=int("55" in r["answer"]), q=0)),
    (r"Compare_amounts", r"^Which amount is the greatest", "ms_mord", dict(n=4, ask="most", big=1, q=0)),
    (r"Estimate_with", r"^Round QR .* nearest riyal", "ms_mround", dict(q=0)),
    (r"Estimate_with", r"^Round \d+ dh to the nearest 10", "ms_mround", dict(to=10, q=0)),
    (r"Estimate_with", r"^Estimate the total cost", "ms_mround", dict(ask="sum", q=0)),
    (r"Estimate_with", r"^Estimate(?: the total\.|:)", "ms_mround", dict(ask="sum", one=1, q=0)),
    (r"Estimate_with", r"^What is the best estimate", "ms_mround", dict(ask="sum", abc=1, q=0)),
    (r"Estimate_with", r"^Sara has QR 10.*enough", "ms_mround", dict(ask="enough", q=0)),
    (r"decimals", r"^Write QR \d+ and \d+ dh as a decimal|^There is QR|^Write each amount as a decimal", "ms_mdec", dict(q=0)),
    (r"decimals", r"^Which shows QR", "ms_mdec", dict(ask="pick", q=0)),
    (r"pence", r"^Which is equal to (QR)?", "ms_msame", lambda m, r: dict(back=int(bool(m.group(1))), q=0)),
    # add, subtract, change, stories
    (r"money", r"^Complete the bar model\. Write the (total|missing part)|^Find the missing part\. \| QR", "ms_mbig", lambda m, r: dict(e="x+y" if m.group(1) == "total" else "x-y", bar=1, q=0)),
    (r"money|change", r"^QR \d+ and \d+ dh ([+−]) QR.*Circle the (?:total|answer)|^QR 10 − QR 4 and 35 dh\. Circle", "ms_mbig", lambda m, r: dict(e={"+": "x+y", "−": "x-y"}.get(m.group(1), "w-y"), ask="pick", q=0)),
    (r"money", r"^True or false\? QR \d+ and \d+ dh ([+−])", "ms_mbig", lambda m, r: dict(e="x+y" if m.group(1) == "+" else "x-y", ask="tf", easy=1, q=0)),
    (r"money|change", r"^Subtract\. QR \d+ −|^Count (?:on to find the difference|back on the number line\. Write the answer|up to subtract)\. QR \d+ −", "ms_mbig", dict(e="w-y", q=0)),
    (r"money", r"^Find the total cost|^\w+ buys 2 books\. How much|^Pencils cost", "ms_mbig", lambda m, r: big("nx", words=1)(m, r) if "Pencils" in m.group(0) else dict(e="x+y", easy=1, q=0)),
    (r"money", r"^Find the difference between QR", "ms_mbig", big("diff", words=1)),
    (r"money", r"altogether\?|Find the total\. \||more than the pen\. How much is the book", "ms_mbig", big("x+y", words=1)),
    (r"money", r"How much is left\?|How much more does the bat cost", "ms_mbig", big("diff", words=1)),
    (r"money", r"buys 2 drinks for", "ms_mbig", big("2x+y", words=1)),
    (r"change", r"^A \w+(?: \w+)? costs QR \d+ and \d+ dh\. (?:\w+ pays|You pay) (?:with a )?QR 5(?: note)?\. (?:How much change|Circle the change)", "ms_mbig",
     lambda m, r: dict(e="w-y", ask="pick" if "Circle" in r["text"] else None, q=re.sub(r"QR \d+ and \d+ dh", "{y}", re.sub(r"QR 5(?: note)?\.", "{x}.", parts(r["text"])[0].replace(" Circle the change.", " How much change?")).replace("with a {x}", "{x}"), count=1))),
    (r"change", r"^Dana pays with a QR 5 note\. She gets", "ms_mbig", dict(e="w-y", q="Dana pays {x}. She gets {y} change. How much does the juice cost?")),
]


def same_coins(r):
    v = [int(x) for x in re.findall(r">(\d+) dh<", svg_of(r))]
    if len(set(v)) == 1 and len(v) > 1 and v[0] in (1, 5, 10):
        return dict(d=v[0], dh=1, mx=len(v), q=0)
    return dict(_t="money_count", kind="dhs", s=1 if len(v) > 3 else 0, af="box", ask="How much money?") if v else None


# ---------------------------------------------------------------- line plots and tables of lengths
def plot(m, r):
    t, a = r["text"], r["answer"]
    p = parts(t)[0]
    g = {"G2": 1, "G3": 4, "G4": 8, "G5": 4}[r["grade"]]
    ds = re.findall(r"/(\d)", (t + " " + a).replace("¼", "1/4").replace("¾", "3/4").replace("½", "1/2").replace("⅛", "1/8").replace("⅜", "3/8").replace("⅝", "5/8"))
    d = max([int(x) for x in ds if x in "248"] or [g])
    th = re.search(r"\b(crayon|pencil|ribbon|shell|stick|straw|leaf|leave|spoon|bag|bottle|lace|bug|eraser|paper strip)s?\b", p)
    w = {"leave": "leaf", "bug": "stick", "lace": "ribbon"}.get(th.group(1), th.group(1)) if th else None
    k = dict(d=d if r["grade"] != "G2" else 1, th=w if w != "leaf" else "stick", q=0)
    if "½-kg" in p or "bag" in p:
        k.update(u="kg", long="heaviest", th="bag")
    if "liter" in p:
        k.update(u="liter", th="bottle")
    if re.search(r"^\d\.|Draw|Show the data", p):
        return None
    ask = "diff" if re.search(r"difference between", p) else "longer" if "longer than" in p else "more" if "how many more" in p else "most" if re.search(r"most Xs|most common", p) else "all" if re.search(r"Count all", p) else "total" if "total" in p else "count"
    k["ask"] = ask
    return k


PLOT = [
    (r"line_plot|Line_plot", r"Count the \w+(?: \w+)? that are|Find how many (?:more )?\w+ are|Count all|difference between the|most Xs|^Find the most common length|Find the total (?:juice|flour)|Find their total|above 3\.", "ms_plot", lambda m, r: None if r["part"] in ("p", "warmup") and "above" not in r["text"] else plot(m, r)),
    (r"Record_measurement", r"^Circle the (longest|shortest) object in", "ms_ltab", lambda m, r: dict(ask=m.group(1), u="cm" if "cm" in r["answer"] else None, q=0)),
    (r"Record_measurement", r"^Circle the name with the (longest|shortest)", "ms_ltab", lambda m, r: dict(ask=m.group(1), who=1, q=0)),
    (r"Record_measurement", r"^Count the pencils", "ms_ltab", dict(ask="count", q=0)),
    (r"Record_measurement", r"^Find how much longer", "ms_ltab", dict(ask="diff", who=1, th="ribbon", q=0)),
]
# ---------------------------------------------------------------- changing units (measure.js)
PN = r"(QR|seconds?|minutes?|hours?|days?|weeks?|months?|years?|mm|cm|m|km|g|kg|mL|L|inch(?:es)?|feet|foot|yards?|ounces?|pounds?|cups?|pints?|quarts?|gallons?|dh)"


def conv(m, r):
    """one line "3 kg = [] g", "QR 4 = [] dh", "49 days = [] weeks": the 2 units"""
    p, f = parts(r["text"])
    a = re.fullmatch(r"(?:(QR) [\d,]+|[\d,]+ %s) = (?:(QR)|%s)" % (PN, PN), f.strip())
    if not a:
        return None
    u, v = [("QR" if x == "QR" else key(x)) for x in (a.group(1) or a.group(2), a.group(3) or a.group(4))]
    if not u or not v or u == v or not mp.factor(u, v) or "month" in (u, v) and "year" not in (u, v):
        return None
    return dict(pairs=[[u, v]], ask="convert", q=0)


def fact(u, v):
    return lambda m, r: dict(pairs=[[u, v]], ask="convert", q=0)


def joined(m, r):
    t = r["text"]
    a = re.search(r"(?:QR \d+|\d+ (minutes?|m|kg|L|cm|hours?|weeks?|days?)) (?:and )?\d+ (dh|seconds?|cm|g|mL|mm|minutes?|days?|hours?)\b", t)
    if not a:
        return None
    return dict(pair=[key(a.group(1)) if a.group(1) else "QR", key(a.group(2))], ask="change", q=0)


def split(m, r):
    a = re.search(r"\d+ (dh|cm|mm|minutes?|seconds?|g|mL|days?)\b.*?= (?:QR and dh|(\w+) (?:and )?(\w+)$)|^Convert \d+ dh to riyals", r["text"])
    if not a:
        return None
    pr = [key(a.group(2)), key(a.group(3))] if a.group(2) else ["QR", "dh"]
    return dict(pair=pr, ask="bare", q=0) if None not in pr and SIZE[pr[0]] > SIZE[pr[1]] else None


def compared(m, r):
    t = r["text"] + " " + " ".join(re.findall(r">([^<]*\d[^<]*)<", svg_of(r)))
    a = [(x, u) for x, u in ams(t) if u]
    us = sorted({u for _, u in a}, key=lambda u: -SIZE.get(u, 0))
    if len(a) < 2 or len(us) != 2 or "month" in us and "year" not in us:
        return None
    return dict(pair=us, q=0)


def unit_words(r):
    """a row of customary units: the 2 units it names (its question, then its picture's words), big one first"""
    t = r["text"] + " " + " ".join(re.findall(r">([^<]+)<", svg_of(r))) + " " + (r.get("answer") or "")
    us = [key(w) for w in re.findall(r"\b(inch(?:es)?|foot|feet|yards?|ounces?|pounds?|cups?|pints?|quarts?|gallons?)\b", t)]
    return list(dict.fromkeys(u for u in us if u))


def custom(m, r):
    """"Convert 3 gallons to quarts.", "Convert pounds to ounces.", "How many quarts are in 1 gallon?", a table of 2 units"""
    us = unit_words(r)[:2]
    if len(us) < 2 or not mp.factor(*us):
        return None
    t, big = r["text"], us if mp.FACT.get(tuple(us)) else us[::-1]
    a = re.search(r"([Hh]ow many|Circle the) \w+ (?:are )?in 1 ", t)
    back = not a and "table." not in t.split("|")[0][:20] and us != big and not re.search(r"How many gallons is that", t)
    pr = us if not a and (us == big or back) else big
    if re.search(r"holds 12 quarts", t):
        pr = big[::-1]
    return dict(pairs=[pr], ask="arein" if a else "convert", q=0)


def lines(m, r):
    """several lines "3 kg = [] g   [] kg = 5,000 g": each line's 2 units"""
    f = parts(r["text"])[1]
    ps, n = [], [0]
    for a in re.finditer(r"([\d,.]+) (%s) = (%s)\b|(?<![\d.] )\b(%s) = ([\d,.]+) (%s)\b" % (PN[1:-1], PN[1:-1], PN[1:-1], PN[1:-1]), f):
        g = [key(x) for x in a.groups() if x and key(x)]
        g = g if a.group(1) else g[::-1]
        if len(g) == 2 and mp.factor(*g) and g not in ps:
            ps.append(g)
    return dict(pairs=ps[:3], ask="bare" if "Convert" in r["text"] else "complete", q=0, small=1) if len(ps) > 1 else None


def warm_fact(m, r):
    """a warm-up fact: "How many mm make 1 cm?", "Circle the grams in 1 kg.", "1 L = ? mL": the 2 units"""
    a = [key({"liter": "L", "riyal": "QR", "milliliters": "mL"}.get(x, x)) for x in m.groups() if x]
    a = ["dh" if x == "dirhams" else y for x, y in zip([x for x in m.groups() if x], a)]
    if len(a) != 2 or not a[0] or not a[1] or not mp.factor(*a):
        return None
    return dict(pairs=[a if mp.FACT.get(tuple(a)) else a[::-1]], ask="make" if "QR" in a else "arein", q=0)


CONV = [
    (r".", r"^\| (?:How many|Circle the|Write the) (\w+) (?:make|in) 1 (\w+)\b|^\| 1 (L) = \? (mL)", "measure_convert", warm_fact),
    (r"G[45]_(?:Customary|Convert_customary)", r"Convert (?:\d+ )?\w+ to \w+\.|[Hh]ow many \w+ are in 1 |^Complete the table\. ?\|$|^\| Circle the \w+ in 1 |A water cooler holds", "measure_convert", custom),
    (r"G[45]_(?:Customary|Convert_customary)", r"^Compare\. Circle >, ", "measure_compare", lambda m, r: dict(pair=unit_words(r)[:2], q=0) if len(unit_words(r)) > 1 and mp.factor(*unit_words(r)[:2]) else None),
    (r"G4_(?:Kilo|Milli|Convert_units)|G5_Convert_metric", r"^(?:Complete the (?:table|facts)|Convert|Use the ladder\. Convert)\b", "measure_convert", lines),
    (r"G3_Years|G5_Convert_metric", r"^Write <, > or =", "measure_compare", lambda m, r: dict(pair=["week", "day"] if "week" in r["text"] else ["m", "cm"], q=0)),
    (r"G5_Convert_metric", r"^Which is greater: ", "ms_circle", dict(pair=["m", "cm"], say="longer", of="length", q="Circle the longer length.", mx=5)),
    (r"G4_Convert_units_of_length", r"^Order from shortest", "ms_ord", dict(pair=["m", "cm"], first="shortest", q="Order the lengths. Start with the shortest.", mx=2)),
    (r"G4_Convert_units_of_length", r"^Circle the length that is equal to 2 m", "ms_claim", dict(ask="one", pairs=[["m", "cm"]], mx=3, q=0)),
    (r"G4_Measurement_word", r"^A (?:movie|class trip) starts at (?P<s>[\d:]+ [ap]\.m\.)", "ms_tdur", dict(ask="end", ap="p.m.", q="A movie starts at {s} It is {d} long. Find the end time.", mx=3)),
    (r"G4_Measurement_word", r"^Lunch starts at", "ms_tdur", dict(ask="dur", ap="p.m.", q="Lunch starts at {s} It ends at {e} Find how long lunch is.", mx=1)),
    (r".", r"\| (?:QR )?\d[\d,]*(?: \w+)? = (?:QR|\w+)$", "measure_convert", conv),
    (r"Years", r"^Write the months in 1 year", "measure_convert", fact("year", "month")),
    (r"Years|weeks", r"^Find the days in \d weeks", "measure_convert", fact("week", "day")),
    (r"weeks", r"for 49 days\. How many weeks", "measure_convert", fact("day", "week")),
    (r"Days_and_hours|Hours_in", r"^Find the hours in \d day", "measure_convert", fact("day", "h")),
    (r"seconds", r"^Change 2 minutes to seconds|^Write the seconds in 1 minute", "measure_convert", fact("min", "s")),
    (r"minutes|seconds|hour", r"^\| (?:How many minutes in 1 hour|Write the minutes in 1 hour)", "measure_convert", fact("h", "min")),
    (r".", r"^(?:Change|Convert) (?:QR \d+|\d+ \w+) and \d+ \w+ to \w+|\d+ m (?:and )?\d+ cm = cm$|^\w+ goes to camp for 2 weeks and 3 days", "measure_join", joined),
    (r".", r"\d+ (?:dh|cm|mm|minutes?|seconds?|g|mL) = (?:QR and dh|\w+ (?:and )?\w+)$|^Convert \d+ dh to riyals and", "measure_split", split),
    (r"Units_of_time|Years|seconds|Convert|metre|weeks", r"^(?:Compare\. |\d\. )?Write <, > or =\.|^Compare .*Write <", "measure_compare", compared),
    (r"Units_of_time", r"^Order the times\. Start with the shortest", "ms_ord", lambda m, r: dict(pair=(compared(m, r) or {}).get("pair") or ["h", "min"], first="shortest", q="Order the times. Start with the shortest.", mx=2)),
    (r"Units_of_time", r"^Circle the longest time", "ms_circle", dict(pair=["h", "min"], say="longer", of="time", q="Circle the longer time.", mx=1)),
]
# ---------------------------------------------------------------- small families, and problems that borrow an older maker's type
def borrow(text=None):
    """the older type reads its parameters from the lesson's words (coverage_strands.params_for); text: simpler words for it"""
    return lambda m, r: dict(_text=text(m, r) if callable(text) else text or r["text"], q=0)


MORE = [
    (r"PK_|K_", r"^(?:\| )?Circle the (big|small|biggest) (?!car)|^Which (?:cup|plate|spoon) is for the (big|small) bear", "ms_size", lambda m, r: dict(small=int("small" in (m.group(1), m.group(2))), q=0)),
    (r"PK_Compare_size", r"^This bear is small", "ms_size", dict(small=1, q=0)),
    (r"am_and_pm", r"^Circle the (earli|late)", "ms_ampm", lambda m, r: dict(ask="latest" if m.group(1) == "late" else None, q=0)),
    (r"am_and_pm", r"^Order the times", "ms_ampm", dict(ask="order", q=0)),
    (r"am_and_pm|analogue|24_hour", r"^(?:\| )?(?:School ends|Sara eats lunch|Noor goes to bed|You eat lunch|It is dark outside)", "time_ampm", borrow("Noor goes to bed in the evening. Circle a.m. or p.m. | a.m. p.m.")),
    (r"week|year|day|hour|Hour|Day|month|Year|seconds", r"says: “(?:A year has \d+ months|A day is \d+ hours|There are \d+ minutes in an hour)|^Circle True or False\. 1 day is|^A leap year has", "ms_tfact", dict(ask="tf", q=0)),
    (r"week|year|day|hour|Hour|Day|month|Year|seconds|am_and_pm", r"^(?:\| )?(?:How many (?:days|months|minutes) (?:are )?in (?:a week|a year|1 hour)|Circle the (?:hours|minutes) in 1 (?:day|hour)|Start on Wednesday)", "ms_tfact", dict(ask="pick", q=0)),
    (r"Hours_in|month|am_and_pm", r"^Count the months|^\| Write the hours in 1 day", "ms_tfact", dict(q=0)),
    (r"change", r"costs QR \d+\. (?:\w+ pays|You pay) (?:with a )?QR 10", "ms_change", dict(mx=1, q=0)),
    (r"change", r"costs \d+ dh\. You pay", "ms_change", dict(dh=1, q=0)),
    (r"Pounds_tens", r"\d+ notes of QR 1 and", "ms_notes", dict(q=0)),
    (r"money|change", r"^\| (?:QR \d+|\d+ dh) ([+−]) (?:QR \d+|\d+ dh) =", "ms_sum", lambda m, r: None if "QR" in r["text"] and "dh" in r["text"] else dict(kind="one", u="QR" if "QR" in r["text"] else "dh", op=m.group(1), small=1, ten=int("dh" in r["text"]), q=0)),
    (r"Subtract_money|Calculate", r"^Subtract in columns\. 85", "ms_sum", dict(kind="one", u="dh", op="−", col=1, mx=85, q=0)),
    (r"Add_lengths|Subtract_lengths", r"\d+ (?:cm|m) [+−] \d+ (?:cm|mm) = \d.*True False.*True False", "ms_claim", dict(ask="sums", pairs=[["cm", "mm"], ["m", "cm"]], mx=6, q=0)),
    (r"capacity_and_volume", r"says: “\d+ mL is more than", "ms_claim", dict(ask="one", pairs=[["L", "mL"]], box=1, mx=3, q=0)),
    (r"centimetres_and_mill|metres", r"^Circle the length that is the same as|^Is 85 mm", "ms_claim", dict(ask="mixed", pairs=[["cm", "mm"]], mx=5, q=0)),
    (r"Add_and_subtract_mass", r"^Find the total mass\. \| kg g$", "ms_sum", dict(kind="two", pair=["kg", "g"], mx=3, q=0)),
    (r"Add_and_subtract_mass", r"^Find the (total mass|difference in mass)\. \| (g|kg)$", "ms_sum", lambda m, r: dict(kind="one", u=m.group(2), op="+" if "total" in m.group(1) else "−", round=0 if m.group(2) == "kg" else 50, mx=6, q=0)),
    (r"Add_and_subtract_cap", r"^Pitcher A has", "ms_sum", dict(kind="one", u="mL", round=50, mx=6, q=0)),
    (r"Add_and_subtract_mass|Solve_|bar_models", r"^Find how much longer the \w+ is than the", "ms_ltab", dict(ask="diff", q=0)),
    # older types
    (r"K_Measure_length_in|G2_Measure_in_centimetres_and|Record_measurement|G2_Measure_in", r"^(?:How long is the \w+(?: \w+)?|Find the length of the \w+)\?? ?\.? ?\| (?:The \w+ is )?(cm|inches)\b(?: long)?\.?$", "rj_ruler",
     borrow(lambda m, r: "How long is the pencil? | " + m.group(1))),
    (r"K_Measure_length_in|Subtract_lengths", r"does not start at 0", "rj_ruler", borrow("The pencil does not start at 0. Find its length. | cm")),
    (r"Record_measurement|Show_measurement", r"^\| (?:Find the length to|How long is the pencil)", "rj_ruler", borrow("How long is the pencil? | inches")),
    (r"Add_and_subtract_cap", r"^\| Read the pitcher", "rj_jug", borrow("Read the pitcher. | mL")),
    (r"Measure_mass_in", r"^\| Write the mass", "rj_scale", borrow("Read the mass. | g")),
    (r"[Mm]oney|[Pp]ounds|pence|decimals", r"^(?:How much money\?|Count the money\.) Write it 2 ways|^Count the money\. Write the amount\. \| QR and dh QR", "money_count", borrow("How much money? | QR and dh")),
    (r"[Mm]oney|pence", r"^Count the money\.? \| (?:riyals|QR)|^How much money\? \| QR and dh$|^Count the coins in dirhams|^Find the total\. 50 dh", "money_count",
     borrow(lambda m, r: "How much money? | dh" if "50 dh, 25" in r["text"] else "How much money? | QR and dh" if "Count the coins" in r["text"] else r["text"])),
    (r"decimals", r"^Count the money\. Write the amount\. \| QR$", "money_count", borrow()),
    (r"PK_Explore_length", r"^Which object is (long|short)", "cmp_length", borrow(lambda m, r: "Circle the %s ribbon." % m.group(1))),
    (r"PK_Compare_height", r"^(?:Find|Circle) the (taller|shorter) (?:animal|one)", "cmp_height", borrow(lambda m, r: "Circle the %s tower." % m.group(1))),
    (r"lengths_and_heights", r"^Circle the taller one|^\| Circle the taller one", "cmp_height", borrow("Circle the taller tower. | A B")),
    (r"Explore_capacity", r"^Which pitcher holds more", "cmp_capacity", borrow("Which bottle holds more?")),
    (r"volume_and_capacity", r"^Circle the one with the greater capacity", "cmp_capacity", borrow("Circle the one that holds more. | A B")),
    (r"in_centimetres", r"^\| Circle the longer pencil", "cmp_length", borrow("Circle the longer pencil.")),
]
RULES = AREA + UNIT_RULES + SCALE_RULES + THING_RULES + TIME + MONEY + PLOT + CONV + MORE
_C = [(re.compile(a), re.compile(b), t, p) for a, b, t, p in RULES]


def match(r):
    """(type, params) for one measurement row, or None"""
    for a, b, t, p in _C:
        if not a.search(r["lesson"]):
            continue
        m = b.search(r["text"])
        if not m:
            continue
        P = p(m, r) if callable(p) else dict(p)
        if P is None:
            continue
        P = dict(P)
        t = P.pop("_t", t)
        if "q" not in P:
            P["q"] = own_words(m, r["text"])
        if "_text" in P:
            return t, {"_text": P["_text"], "grade": r["grade"]}
        P = {k: v for k, v in P.items() if v not in (None, "", 0) or k in ("mx",)}
        if "q" in P:
            P["q"] = re.sub(r"\. minutes$", ".", P["q"].strip("| ").strip())
            if t == "ms_tdur" and re.fullmatch(r"From \{s\} to \{e\} is minutes\.", P["q"]):
                P["q"] = "Find the minutes from {s} to {e}."
        if t.startswith("measure_"):
            P.update(own_size(t, P, r["text"]))
        if "mx" in P:
            P["mx"] = int(P["mx"]) if P["mx"] == int(P["mx"]) else round(P["mx"], 2)
        P["grade"] = r["grade"]
        return t, P
    return None


def own_size(t, P, text):
    """measure.js ladders: the step of the lesson's own amount, so that Same stays its size (a warm-up fact: the smallest)"""
    ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", text)]
    if P.pop("small", 0):
        return dict(tier=0)
    if t == "measure_convert":
        a, b = P["pairs"][0]
        w = re.search(r"([\d,]+) \w+ = [a-zA-Z]+$|QR ([\d,]+) = dh$", text) or re.search(r"(\d+) (?:day|week|minute|year)", text)
        n = int((w.group(1) or w.groups()[-1]).replace(",", "")) if w else 1
        s = mp.conv_class(n if mp.FACT.get((a, b)) or not n % mp.factor(a, b) == 0 else n // mp.factor(a, b))
        return dict(tier=s)
    if t == "measure_join":
        m = re.search(r"(\d+) (?:[a-zA-Z]+ )?(?:and )?\d+", text)
        a = int(m.group(1)) if m else 1
        return dict(tier=2) if a >= 10 else dict(tier=1) if a >= 4 else dict(tier=0)
    if t == "measure_split":
        a = max(ns) // mp.factor(*P["pair"])
        s = 2 if a >= 10 else 1 if a >= 4 else 0
        return dict(tier=3 * s + 1)
    return {}


def own_words(m, text):
    """the lesson's own prompt with {names} for its numbers; None when a number has no name (the maker's own words then)"""
    b = text.split(" | ", 1)
    end = len(b[0])
    q, last = "", 0
    for k, v in sorted(((k, v) for k, v in m.groupdict().items() if v and re.fullmatch(r"\d[\d,]*(?:\.\d+)?", v)), key=lambda kv: m.start(kv[0])):
        if m.end(k) > end:
            return None
        q += text[last:m.start(k)] + "{" + k + "}"
        last = m.end(k)
    q = (q + text[last:end]).strip()
    if text.startswith("| ") or not q:
        return None
    q = re.sub(r" (?:Circle it|Write (?:them|it) on the shape)\.", "", q)
    return None if re.search(r"\d", KEEP.sub("", re.sub(r"\{\w+\}", "", q))) else q


# warm-up problems (part p) of the skills that come before the lesson: they borrow the number strands' own problems
WARM = {"compare", "sequence", "cmp_most", "addsub_bond", "addsub_missing", "addsub_diffis", "addsub_fill", "multdiv_lines", "multdiv_array", "digitvalue", "round", "fractions_shaded", "pv_half", "count", "order"}


def warm(r, cs, rules, classify, pic=()):
    """(type, text) of the number strands for one warm-up row, or None; rules: the rule files loaded once"""
    if r["part"] not in ("p", "warmup", "prereq") or re.search(r"QR|dh\b|minutes|o.clock|days|11\?|yes or no", r["text"]):
        return None
    t = classify(r["text"], r["grade"], r.get("answer", ""))
    for name, ny, ru in () if t else rules:
        if name != "measurement" and not t:
            t = cs.classify(r["text"], r["grade"], ny, ru, r["answer"] or "")
    return t if t in WARM else None


def finish(t, P, r, cs):
    """the parameters of a borrowed type (match gave "_text"), as the older strands' rules make them"""
    if "_text" not in P:
        return P
    return cs.params_for(t, P["_text"], r["grade"], r.get("answer", ""), r.get("pic", ()))
