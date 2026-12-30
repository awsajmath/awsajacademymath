"""Round 2 of the measurement matches: which lesson problem gets which maker of area2.js, units2.js, time2.js, money2.js ...

Read by lessons/player/build_regen_matches.py (collect) for the measurement problems that no wording rule knows. The first
rule of RULES that fits wins:
    (lesson words, problem words, type, params)
lesson words and problem words are regexes (the problem's words are "prompt | work", as coverage_strands reads them).
A named group is a number of the lesson's own sentence: "A garden is (?P<L>\\d+) m long" becomes "A garden is {L} m long",
the maker puts new numbers in, so a new problem keeps the lesson's own words (params.q). params.q = 0: the maker's own words.
params may be a function (match, row) -> dict, or None for no match. mx = the lesson problem's biggest number: it picks the level that is Same.
"""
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
    (r"G3_Perimeter_of_reg", r"octagon.* has 8 equal sides\. Each side is (?P<s>\d+) inches\. (?:Find the perimeter|What is the perimeter)", "ms_poly", lambda m, r: dict(kind="reg", n=8, u="inch", fr="the", nopic=1, mx=5, q="An octagon has 8 equal sides. Each side is {s} inches. Find the perimeter.")),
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


RULES = AREA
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
        P = {k: v for k, v in P.items() if v not in (None, "", 0) or k in ("mx",)}
        if "mx" in P:
            P["mx"] = int(P["mx"]) if P["mx"] == int(P["mx"]) else round(P["mx"], 2)
        P["grade"] = r["grade"]
        return t, P
    return None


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
