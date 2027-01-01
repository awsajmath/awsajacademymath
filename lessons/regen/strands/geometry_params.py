"""The geometry lesson problems, matched to the geometry types (geometry.js, geometry2d.js, geometry3d.js, geometrypos.js).

    match(text, answer, svg)  -> (type, params) or None: one table of the lessons' own wordings. The answer and the picture
                                 decide what the words leave open (a line or a point, a flat shape or a 3D shape, the size)
    ok(type, text, pic)       -> coverage_strands._chart_ok: a rule's match stands only when match() names that type
    wording(type, text, answer, svg, grade) -> its params: tier (the lesson problem's own size), the look, the lesson's
                                 own instruction (lead) where the type's is another one
Left out on purpose: problems with many answers ("Find 3 ways"), talk and play, pictures of real scenes and maps, sorting
tables, reasoning in words. The type's new problem would train another skill.
"""
import re

SOLID = r"cubes?|cuboids?|rectangular prisms?|spheres?|cylinders?|cones?|(?:square-based |triangle-based |triangular |square )?pyramids?|(?:triangular|hexagonal|pentagonal) prisms?"
FLAT = r"circle|triangle|square|rectangle|pentagon|hexagon|octagon|rhombus|quadrilateral|polygon|regular polygon|right triangle"
WORD = {"one": 1}


def nums(s):
    return [int(x) for x in re.findall(r"\d+", s or "")]


def norm(text):
    t = re.sub(r"\[PIC\]", " ", text or "")
    a, _, b = t.partition("|")
    c = lambda s: re.sub(r"\s+([.?!])", r"\1", re.sub(r"\s+", " ", s)).strip()
    if not c(a):  # "| Circle the cube. [PIC] A B": the instruction is in the work
        m = re.match(r"(.*?[.?!:](?=\s|$)(?: (?:Circle|Write|Count|Touch)[^.?]*[.?])*)(.*)$", c(b))
        a, b = (m.group(1), m.group(2)) if m else (b, "")
    return c(a), c(b)


def labels(svg):
    return [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<text[^>]*>(.*?)</text>", svg or "", re.S)]


def sidetier(n):
    return 0 if n <= 3 else 1 if n == 4 else 2 if n <= 6 else 3 if n <= 8 else 4


def unit(ns):
    return 0 if all(x % 10 == 0 for x in ns) else 1 if all(x % 5 == 0 for x in ns) else 2


def lead(P, q):
    """the lesson's own instruction, without names, numbers of its own or a claim"""
    P["lead"] = q
    return P


def pick_target(x):
    """"all the triangles" / "a cube" -> (type, target, all)"""
    x = x.strip().rstrip(".?").strip()
    many = bool(re.match(r"(?:all )?(?:the )?(.*s)$", x)) and not re.search(r"(?:rhombus|sides|faces|rolls|stacks|vertices)$", x)
    many = many or bool(re.match(r"all\b", x) or re.match(r"(?:the )?shapes\b", x))
    y = re.sub(r"^(?:all )?(?:the |a |an )?", "", x)
    y = re.sub(r"^shapes (?:that are )?", "shape ", y)
    y = re.sub(r"^shape (parallelogram|rhombus|rectangle|square|triangle|hexagon|pentagon)s$", r"\1", y)
    y = re.sub(r"^shape that have ", "shape with ", y).replace("rhombuses", "rhombus").replace("3-D", "3D")
    y = re.sub(r"^(?:shape that )?(rolls?|stacks?)$", lambda m: "shape that " + m.group(1).rstrip("s") + "s", y)
    y = re.sub(r"^shape (roll|stack)$", r"shape that \1s", y)
    y = y.replace("shape with 1 line", "shape with a line")
    solid = {"cube", "sphere", "cylinder", "cone", "pyramid", "rectangular prism", "shape that rolls", "shape that stacks", "shape with a curved surface", "shape with only flat faces", "3D shape", "2D shape"}
    flat = {"circle", "triangle", "square", "rectangle", "pentagon", "hexagon", "octagon", "rhombus", "shape with 3 sides", "shape with 4 sides", "shape with 5 sides", "shape with 6 sides",
            "shape with 4 vertices", "shape with 5 vertices", "shape with 6 vertices", "quadrilateral", "polygon", "regular polygon", "right triangle", "acute angle", "right angle", "obtuse angle", "line", "ray",
            "line segment", "horizontal line", "vertical line", "diagonal line", "pair of parallel lines", "pair of perpendicular lines", "shape with a line of symmetry", "shape with parallel sides", "shape with a right angle"}
    if re.fullmatch(r"(?:pairs of )?(parallel|perpendicular) lines", y):
        return "geo_pick", "pair of " + re.sub(r"^pairs of ", "", y), bool(re.match(r"all", x))
    z = y if y in solid | flat else y[:-1] if y.endswith("s") and y[:-1] in solid | flat else None
    if z is None:
        return None
    return ("geo_solidpick" if z in solid else "geo_pick"), z, many


ONLYONE = {"line", "ray", "line segment", "horizontal line", "vertical line", "diagonal line"}
QUAD = r"rhombus|trapezoid|parallelogram|kite"
TURNQ = {"quarter": 1, "half": 2, "three-quarter": 3, "full": 4}


def turn_match(q, w, ans, svg):
    opts = re.findall(r"(three-quarter|quarter|half|full)(?: turn)?( clockwise| counterclockwise)?", w)
    names = list(dict.fromkeys(o[0] for o in opts))
    a = re.search(r"three-quarter|quarter|half|full", ans or "")
    if not a or not opts:
        return None
    lab = labels(svg)
    look = "compass" if {"N", "E", "S", "W"} <= set(lab) else "clock" if {"12", "3", "6", "9"} <= set(lab) else "arrow"
    P = {"look": look}
    if re.search(r"a\) ", w):
        P["form"] = "list"
    k = TURNQ[a.group(0)]
    if any(o[1] for o in opts):
        P["dir"] = 1
        if look == "clock":
            if "counter" in ans:
                return None
            P["tier"] = min(k, 3) - 1
        else:
            P["tier"] = 2 if k == 3 else 1 if "counter" in ans else 0
        return ("geo_turn", P) if k < 4 else None
    if len(names) == 2:
        s = set(names)
        P["two"] = 1
        P["tier"] = 0 if s == {"half", "full"} else 1 if s == {"quarter", "half"} else 2 if s == {"quarter", "three-quarter"} else 1
    else:
        P["tier"] = 0 if k == 4 else 2 if k == 3 else 1
    return "geo_turn", P


def angle_match(q, w, ans, svg):
    lab = labels(svg)
    given = [int(m.group(1)) for x in lab for m in [re.fullmatch(r"(\d+)°", x)] if m]
    clean = re.sub(r"\(.*?\)", " ", ans or "")
    if re.search(r"·|;.*;|Way|ways", clean) or not nums(clean):
        return None
    A = nums(clean)[-1]
    m = re.search(r"[Ff]ind (?:angle )?([a-z])\b", q)
    L = m.group(1) if m else None
    P = {}
    if L:
        P["L"] = L
    calc = bool(re.search(r"\d+°? [−+] .*=|° − °", w))
    m = re.match(r"The (\d+) angles are equal", q)
    if m:
        n = int(m.group(1))
        if n * A not in (90, 180, 360):
            return None
        P["k"] = {90: "right", 180: "line", 360: "point"}[n * A]
        if "÷" in w:
            P["fr"] = "calc"
        P.pop("L", None)  # a few sizes only: the letter changes too
        P["tier"] = {"right": lambda: 0 if n == 2 else 1 if n == 3 else 2, "point": lambda: 0 if n <= 4 else 1 if n <= 6 else 2, "line": lambda: 0 if n <= 3 else 1 if n <= 6 else 2}[P["k"]]()
        return "geo_equal", P
    if "marked" in q or not given:
        return None
    if "whole angle" in q and not re.search(r"The whole angle is", q):
        P["k"], ns = "whole", given
        P["tier"] = min(unit(ns), 2) if len(ns) == 2 else 3 if unit(ns) < 2 else 4
        P["q"] = 1
    else:
        s, sq = A + sum(given), False
        first = re.search(r"(\d+)°? [−-] \d", w + " ; " + clean)
        if first and int(first.group(1)) == max(given) and max(given) - A == s - A - max(given):
            k = "part"  # the whole angle is given: 90° − 60°
            given = [s - A - max(given)]
        elif s == 180:
            k = "line"
        elif s == 360:
            k = "point"
        elif s == 90 and re.search(r"180°? − 90", w + ans):
            k, sq = "line", True
        elif s == 90 and 90 not in given:
            k = "right"
        elif max(given) - A == sum(given) - max(given) and len(given) == 2:
            k = "part"
            given = [min(g for g in given if g != max(given))] if len(set(given)) > 1 else given[:1]
        else:
            return None
        P["k"] = k
        if sq:
            P["sq"] = 1
        u, n = unit(given), len(given)
        if n > 2:
            n, u = 2, max(u, 1)
        if sq or k == "part":
            P["tier"] = u
        elif k == "right":
            P["tier"] = u if n == 1 else 3
        else:
            P["tier"] = u if n == 1 else 3 if u < 2 else 4
        if not L:
            P["q"] = 1
    if calc:
        P["fr"] = "calc"
    return "geo_angle", P


def pattern_match(q, w, ans, grade_pk, svg):
    al = (ans or "").lower()
    solid = re.search(r"\b(?:cube|cuboid|sphere|cylinder|cone|pyramid)s?\b", al + " " + w.lower())
    color = re.search(r"\b(?:red|blue|green|yellow|orange|purple)\b", al) and not re.search(r"\b(?:circle|square|triangle|star|heart|ball|car|cup|counter)\b", al)
    if "5th cube" in al:
        color, solid = True, False
    P = {"look": "solid" if solid else "color" if color else "shape"}
    if re.search(r"What is the \d+th shape|Count to the \d+\w\w shape", q):
        P["ask"] = "nth"
    elif re.search(r"[Mm]issing shape", q):
        P["ask"] = "miss"
    elif re.search(r"(?:part that repeats|the repeat|repeating part)\.$", q):
        P["ask"] = "rep"
        a = re.sub(r"\(.*?\)|the |card.*", "", al)
        n = len([x for x in re.split(r",| and ", a) if x.strip()])
        P["tier"] = 0 if n <= 2 else 1 if n == 3 else 2
    elif re.search(r"[Mm]istake", q):
        P["ask"] = "err"
    else:
        P["ask"] = "next"
    if P["ask"] in ("next", "miss") and (grade_pk or re.search(r"\bA B\b|\bA B C\b", w)):
        P["ans"] = "pic"
    return "geo_pat", P


def match(text, answer="", svg=""):
    q, w = norm(text)
    ans, al = answer or "", (answer or "").lower()
    if re.search(r"Find \d|Find 2 ways|Find both|in 2 ways", q + w):
        return None
    pk = " " not in w and not w  # no words to circle: the choices are pictures
    m = re.match(r"Tiny |([A-Z][a-z]+) says", q)

    # ---- turns, before the plain names
    if re.fullmatch(r"(?:Look at the start and the end\. )?(?:Circle the (?:size of the )?turn\.|(?:The arrow turns\. )?What turn is it\?|Complete the sentence\.(?: Circle the turn\.)?|The (?:arrow turns|minute hand turns) from \S+ to \S+\. Circle the turn\.|The arrow turns all the way around\. Circle the turn\.)", q):
        return turn_match(q, w, ans, svg) if "each time" not in w and len(re.findall(r"turn", w)) else (turn_match(q, w, ans, svg) if q == "Circle the turn." and re.search(r"quarter|half", w) else None)
    if re.match(r"The arrow faces [NESW]\. It makes a (\S+) turn (?:counter)?clockwise\. Circle where it faces now\.", q):
        t = re.search(r"a (\S+) turn (c\w+)", q)
        return "geo_face", {"ans": "letter", "who": "arrow", "tier": 2 if t.group(1) == "three-quarter" else 0 if t.group(1) == "quarter" and t.group(2) == "clockwise" else 1}
    if re.match(r"The arrow points \w+\. It does a (?:quarter|half) turn(?: \w+)?\. Circle the arrow after\.", q):
        return "geo_face", {"ans": "arrow", "who": "arrow", "tier": 0 if "quarter turn clockwise" in q else 1}
    m = re.match(r"\w+ faces [NESW]\. \w+ makes a (quarter|half|three-quarter) turn (\w+)\. Circle where", q)
    if m:
        return "geo_face", {"ans": "letter", "tier": 2 if m.group(1) == "three-quarter" else 0 if (m.group(1), m.group(2)) == ("quarter", "clockwise") else 1}
    m = re.match(r"\w+ faces (?:north|east|south|west)\. \w+ turns (\d+)°(?: (\w+))?\. Which way", q)
    if m:
        return "geo_face", {"unit": "deg", "tier": 0 if m.group(1) == "90" and m.group(2) == "clockwise" else 2 if m.group(1) == "270" else 1}
    m = re.match(r"The minute hand turns from \d+ to \d+\. How many degrees|The minute hand turns from \d+ to \d+(?:: a quarter turn)?\. (?:Find|Circle) the degrees\.|\w+ faces \w+\. \w+ turns clockwise to face \w+\. How many degrees", q)
    if m and nums(ans):
        n = [x for x in nums(ans) if x in (90, 180, 270)]
        return ("geo_turndeg", {"k": "compass" if "faces" in q else "clock", "tier": n[-1 if "÷" in ans else 0] // 90 - 1}) if n else None
    both = (q + " " + w).strip()
    m = re.match(r"(?:1 right angle = °|1 straight line = °|A right angle (?:=|is) °|A straight line = °|A full turn is °|Write the degrees in a (?:right angle|straight line)\.|Write how many degrees are in a full turn\.|Find the degrees in a \S+ turn\.)", both)
    if m and nums(ans) and nums(ans)[0] in (90, 180, 270, 360):
        return "geo_turndeg", {"k": "fact", "tier": nums(ans)[0] // 90 - 1}

    # ---- angles
    if re.match(r"Find (?:angle )?[a-z]\.$|Find the (?:missing|whole) angle\.|The whole angle is \d+°\. Find|The \d+ angles are equal\. Find", q):
        return angle_match(q, w, ans, svg)
    if re.match(r"Tiny says: “a = 360° − \d+°", q):
        return "geo_angle", {"k": "line", "tf": 1, "L": "a", "tier": 0}
    if re.match(r"Tiny says: “x is \d+°\.” Circle True", q) and "360" in w:
        return "geo_angle", {"k": "point", "tf": 1, "L": "x", "tier": 0}
    if re.match(r"(?:Measure the angle(?: to the nearest 5°)?|Read the angle|Use a protractor\. Measure the angle)\.(?: Then circle its type\.)?(?: Which 0 is on the arm\?)?$", q) and nums(ans):
        a = [x for x in nums(ans) if x > 0][0]
        P = {"tier": unit([a])}
        if "type" in q:
            P["typ"] = 1
        return "geo_measure", P
    if re.match(r"\w+ says: “(?:This|The) angle is \d+°\.”", q) and {"170", "10"} <= set(labels(svg)) and "What mistake" not in q:
        return "geo_measure", {"tf": 1, "tier": 0}
    if re.match(r"Circle the size of angle a\.$", q):  # 25° is given on a straight line: the other part is worked out, not estimated
        d = [int(x) for x in re.findall(r">(\d+)°<", svg or "")]
        return ("geo_angle", {"k": "line", "L": "a", "tier": 1}) if len(d) == 1 and 180 - d[0] in nums(ans) else None
    if re.search(r"Circle the best estimate\.$", q):
        return "geo_estimate", {"tier": 1}
    m = re.match(r"(?:Use a protractor\. )?Draw a (\d+)° angle(?: on the line)?\.", q)
    if m and "scale" not in q:
        return "geo_drawangle", {"tier": unit([int(m.group(1))])}
    if re.match(r"(?:Circle the name of the angle|Name the (?:marked )?angle|Circle the type of angle)\.$", q) or (re.match(r"An angle measures \d+°\. Circle its type\.|A \d+° angle is smaller.*Circle one\.|You draw a \d+° angle\. Is it acute or obtuse|Is the angle acute or obtuse\? Circle one", q)):
        s = set(re.findall(r"acute|right|obtuse|reflex", w))
        P = {"set": 4 if len(s) == 4 else "r" if "reflex" in s else 3 if len(s) == 3 else 2, "tier": 1}
        m = re.search(r"(\d+)°", q)
        if m:
            P.update(src="deg", tier=2 if 80 < int(m.group(1)) < 100 else 0 if int(m.group(1)) % 10 == 0 else 1)
        return "geo_anglename", P
    if re.match(r"Is this a right angle\?(?: Circle\.| Use the checker\.| How do you know\?)?$", q):
        return "geo_anglename", {"ask": "right", "tier": 1}
    if q == "Is this angle acute?":
        return "geo_anglename", {"ask": "acute", "tier": 1}
    if q == "Compare with a right angle.":
        return "geo_anglename", {"ask": "cmp", "tier": 1}

    if re.match(r"Circle acute, right or obtuse(?: for each angle)?\.$|Name each angle: acute, right, obtuse or reflex\.$|Label each angle: acute, right, obtuse or reflex\.$", q):
        return "geo_anglename", {"set": 4 if "reflex" in q else 3, "tier": 1, **({"src": "deg", "tier": 0} if "45°" in w else {})}
    if q == "Write + or −. Solve.":
        n, a = nums(w), nums(ans)
        return "geo_angle", {"k": "whole" if "+" in ans else "part", "q": 1, "tier": unit(n)}

    # ---- lines
    if re.match(r"Circle the name\.$", q) and "line segment" in w:
        return "geo_linename", {"tier": 1}
    if re.match(r"Tiny says this is a (?:line segment|line|ray)\. Circle Yes or No\.", q):
        return "geo_linename", {"tf": 1, "tier": 1}
    m = re.match(r"Are these lines (parallel|perpendicular)\?(?: Circle\.)?$", q)
    if m:
        P = {"tier": 1}
        if m.group(1) == "perpendicular":
            P["ask"] = "perp"
        if "not " in w:
            P["w"] = "word"
        return "geo_linepair", P

    # ---- symmetry, regular polygons, 4-sided shapes
    if re.match(r"Is the dashed line a line of symmetry\?|Tiny drew a line in the middle\. Is it a line of symmetry\?", q):
        return "geo_sym", {"tier": 1}
    if re.match(r"Draw all the lines of symmetry(?: on the \w+)?\. Write how many\.|How many lines of symmetry does (?:a|this) \w+ have\?", q):
        n = nums(ans)[0] if nums(ans) else 2
        return "geo_symcount", {"tier": 0 if n == 1 else 1 if n <= 3 else 2}
    if re.match(r"Shade squares to make the (?:shape|pattern) symmetrical\.", q):
        return "geo_symdraw", {"tier": 1}
    if re.match(r"Circle regular or irregular for this \w+\.|Is this \w+ regular\? Circle\.|Each side is \d+ cm\. Regular or irregular\? Circle\.", q):
        return "geo_regular", {"tier": 2 if re.search("rectangle|Each side", q) else 1}
    m = re.match(r"A regular (\w+) has sides of (\d+) cm\. (?:1\. Write the number of sides\. 2\. )?Find the perimeter\.", q)
    if m:
        return "geo_perim", {"tier": 0 if m.group(1) in ("triangle", "square") else 2 if m.group(1) == "octagon" else 1}
    if re.match(r"Circle True or False\. (?:All \w+ are \w+|A square is a rectangle)\.", q):
        return "geo_quadtf", {"tier": 2 if "parallelogram" in q else 1}
    if re.match(r"Name th(?:e|is) triangle\.$", q):
        return "geo_tri", {"tier": 1}

    if q == "Regular or irregular? Circle the word for each.":
        return "geo_regular", {"tier": 1}

    # ---- names
    if q == "Write the name of each shape.":
        return ("geo_solid", {"form": "line", "tier": 1}) if re.search(SOLID, al) else ("geo_name", {"form": "line", "set": "g1", "tier": 1})
    if q == "Name the shape. Count the sides.":
        return "geo_name", lead({"form": "line", "set": "g1", "tier": 1}, "Count the sides. Write the name.")
    names = r"Circle the (?:best )?name(?: (?:of|for) (?:this|the) shape)?\.$|What shape is this\?$|Name the shape\.$|Is it a cube or a rectangular prism\? Circle\.$|Circle the name of this shape\.$"
    if re.match(names, q) and w:
        if re.search(QUAD, w):
            return "geo_name", {"set": "quad", "tier": 1}
        sol = re.findall(SOLID, w)
        if len(sol) >= 2:
            return "geo_solid", {"tier": 1, **({"two": 1} if len(sol) == 2 else {})}
        fl = re.findall(r"circle|triangle|square|rectangle|pentagon|hexagon|octagon", w)
        if len(fl) >= 2:
            g1 = bool(re.search("pentagon|hexagon|octagon", w))
            return "geo_name", {"set": "g1" if g1 else "k", "tier": 1, **({"two": 1} if len(fl) == 2 else {})}
    if re.match(r"(?:Write the name of the shape|Name the shape)\.$", q) and not re.search("[A-D] ", ans + " ") or re.match(r"(?:Mark each side\. )?Count the (?:sides|vertices)\. Write the name\.$", q):
        if "regular" in w or "Faces" in w:
            return None
        if re.search(SOLID, al):
            return "geo_solid", {"form": "line", "tier": 0 if re.search("cube|sphere|cone|cylinder", al) else 2 if "triangular" in al else 1}
        if re.search(r"triangle|square|rectangle|pentagon|hexagon|octagon", al) and "·" not in ans:
            P = {"form": "line", "set": "g1", "tier": 1}
            return "geo_name", (lead(P, re.sub(r"^Mark each side\. ", "", q)) if "Count" in q else P)
    if re.match(r"(?:1\. )?Count the sides\. (?:2\. )?Circle the (?:name|shape)\.$", q) and re.search("triangle|square|rectangle", w):
        return "geo_name", lead({"set": "k", "two": 1, "tier": 1}, "Count the sides. Circle the name.")
    if re.match(r"\w+ says (?:it is an? (?:square|rectangle|triangle|pentagon|hexagon|octagon)|it has \d+ vertices)\. Circle Yes or No\.|Saad says it is a triangle\. Agree\?|\w+ says: “This is an? (?:triangle|square|pentagon|hexagon)\.” Circle True or False\. Count the sides\.", q):
        n = nums(ans.split("It")[-1])
        P = {"tier": 0 if n and n[0] <= 4 else 1}
        if "vertices" in q:
            P["w"] = "vertices"
        return "geo_yn", P

    # ---- solids: faces, edges, vertices
    if re.search(r"straws and (?:the )?clay balls(?:\.| make an? .*\?)$", q):
        n = nums(ans)[0] if nums(ans) else 12
        return "geo_solidcount", {"build": 1, "tier": 0 if n <= 8 else 1 if n <= 12 else 2}
    fev = [k for k in ("faces", "edges", "vertices") if k in q]
    named = re.search(SOLID, q + " " + w + " " + al)
    dashed = "stroke-dasharray" in (svg or "")
    if fev and re.match(r"(?:Count the |How many )", q) and "·" not in ans and "flat" not in q and not re.search(r"Which|Circle|sides|2\. |ones|[A-D]:|[Cc]urved", re.sub(r"Count the hidden ones too\.|Circle the answer\.|: the top, the bottom.*| sides total", "", q) + re.sub(r"top bottom sides total", "", w)):
        two_d = fev == ["vertices"] and not named and not (dashed and "faces" in w)
        if not two_d:
            if re.search(r"sphere|cylinder|cone\b", q + " " + al) or (not nums(ans)):
                return None
            hard = re.search(r"hexagonal|pentagonal", q + al)
            easy = re.search(r"pyramid", q + " " + w + " " + al)
            return "geo_solidcount", {"what": fev, "tier": 2 if hard else 0 if easy else 1}
    if re.match(r"Put a sticker on each edge\. Count the stickers\.", q) or (q == "Name the shape. Count." and "Edges" in w) or re.match(r"Complete\. A rectangular prism has", q):
        return "geo_solidcount", {"tier": 1, **({"what": ["edges"]} if "sticker" in q else {})}
    if re.match(r"\w+ says: “A(?: cube| rectangular prism) has \d+ faces, \d+ edges and \d+ vertices\.”", q):
        return "geo_solidyn", {"w": "edges" if "9 edges" in q else "vertices", "tier": 1}
    m = re.match(r"\w+ says:? “?[Aa]n? ([\w -]+?) has (\d+) (faces|edges|vertices)(?:, like a cube)?\.”? (?:Is \w+ right|Agree)|True or false\? An? ([\w -]+?) has (\d+) (faces)\.", q)
    if m:
        s = m.group(1) or m.group(4)
        return "geo_solidyn", {"w": m.group(3) or m.group(6), "tier": 0 if "pyramid" in s else 2 if "hexagonal" in s else 1}
    if re.match(r"Circle the (?:flat shape on the|face of the|shape of this face)", q) and re.search("circle|square|triangle|rectangle", w):
        return "geo_facename", {"tier": 0 if re.search("can|cube|face", q) else 1}
    if q == "How many cubes make this shape?" or (q == "Count the cubes." and "cubes" in al):
        n = nums(ans)[0]
        return "geo_cubes", {"tier": 0 if n <= 4 else 1 if n <= 7 else 2}
    if re.match(r"Circle the odd one out\.$", q):
        mix = re.search(r"only (?:3D|2D)", ans)
        flat = re.search(r"\b(?:triangle|circle|square|hexagon|pentagon)\b", al)
        return "geo_odd", {"d": "m" if mix else 2 if flat and not re.search(SOLID, al) else 3, "tier": 1}

    # ---- sides, vertices, right angles of a flat shape
    if re.match(r"(?:Count the sides and (?:the )?vertices)\.$", q) and "·" not in ans and nums(ans):
        return "geo_sides", {"what": "both", "tier": sidetier(nums(ans)[0])}
    m = re.match(r"(?:(?:Mark|Trace|Circle) (?:each|every) (?:side|vertex)\. )?(?:Count(?: the (sides|vertices|corners))?|Write the number of (sides|vertices)|How many (sides|vertices|corners)(?: does (?:this|an?|the) (?:\w+)(?: have)?)?)(?: (?:of|on) (?:the|an?) (?:square|rectangle|triangle|pentagon|hexagon|octagon))?[.?](?: This shape has sides\.)?", q)
    if m and m.end() == len(q) and "·" not in ans and nums(ans) and ". A" not in ans and (m.group(1) or m.group(2) or m.group(3) or "vertices" in w) and not named and "·" not in al and "draw" not in both.lower():
        n = [x for x in nums(ans) if x > 1]
        k = m.group(1) or m.group(2) or m.group(3) or "vertices"
        if n and not re.search(r"a circle|rectangle and", al):
            return "geo_sides", {"what": k, "tier": sidetier(n[0])}
    m = re.match(r"A (?:hexagon|pentagon|octagon) has sides\.$", q)
    if m and nums(ans):
        return "geo_sides", {"tier": sidetier(nums(ans)[0])}
    if re.match(r"(?:Count the right angles(?: in the \w+)?|How many right angles(?: does (?:the|a) \w+ have)?)[.?]$", q):
        return "geo_sides", {"what": "right", "tier": 0 if ans.strip()[:1] == "4" else 1}

    # ---- putting together, counting tiles, drawing on a grid
    if re.match(r"(?:2 squares make a rectangle\. )?Circle the shape the 2 [\w ]+ make\.$", q) and w:
        return "geo_compose", {"tier": 2 if re.search("trapezoid|quarter|larger", q + ans) else 1 if re.search("half circles|triangles", q) else 0}
    m = re.match(r"Count the (?:small )?(squares|triangles)(?: in the (?:big )?\w+)?\.$", q)
    if m and nums(ans) and len(ans) < 14 and (text or "").count("[PIC]") < 2:
        n = nums(ans)[0]
        return "geo_tiles", {"s": m.group(1)[:-1], "tier": 0 if n <= 3 else 1 if n <= 6 else 2}
    m = re.match(r"Draw a rectangle(?:\. Make it)? (\d+) squares long and (\d+) squares wide\.", q)
    if m:
        a = int(m.group(1))
        return "geo_grid", {"tier": 0 if a <= 4 else 1 if a <= 6 else 2}

    # ---- position
    T = r"(?:circle|square|triangle|star|heart|cat|dog|cup|book|cube|apple|ball|car|table|pear|yellow cube|blue cube|red cube|green cube)"
    m = re.match(rf"(?:Look at the \w+\. Circle the word\. )?The {T} is (?:to the )?___ (?:of )?the {T}\.(?: Circle the word\.)?$", q)
    if m and re.fullmatch(r"(?:left right|above below)(?: ← left right →)?", w):
        return "geo_side", {"tier": 1, **({"ax": "ab"} if "above" in w else {})}
    if q == "Circle the word." and re.match(r"The \w+ is above below the \w+\.$", w):
        return "geo_side", {"tier": 1, "ax": "ab"}
    if re.match(rf"(?:Tiny says: )?“The {T} is to the (?:left|right) of the {T}\.” Circle True or False\.", q):
        return "geo_side", {"tier": 1, "form": "tf"}
    m = re.match(rf"Circle the (?:shape|thing|animal)(?: just)? (?:to the (?:left|right) of|(above|below)) the \w+\.$", q)
    if m and "word" not in w:
        return "geo_side", {"tier": 0, "form": "pick", **({"ax": "ab"} if m.group(1) else {})}
    if re.match(r"Circle the animal between the \w+ and the \w+\.$", q):
        return "geo_side", {"tier": 0, "form": "between"}
    m = re.match(r"The (car|bus) moves (\d+) squares? (?:forward|backward)\. Draw a dot where it stops\.$", q)
    mv = lambda n: 0 if n <= 2 else 1 if n <= 4 else 2
    if m:
        return "geo_move", {"form": "dot", "tier": mv(int(m.group(2)))}
    m = re.match(r"Move the (?:star|heart|circle|triangle|square) (\d+) squares? to the (?:left|right)\. Draw it\.$", q)
    if m:
        return "geo_move", {"who": "shape", "form": "dot", "tier": mv(int(m.group(1)))}
    if re.match(r"The (?:car|bus) moves to the dot\. Circle the word\.(?: Write the squares\.)?$", q):
        n = nums(ans)
        return "geo_move", {"form": "both" if n else "dir", "tier": mv(n[0]) if n else 1}
    if re.match(r"The (?:car|bus) moves (?:forward|backward) to the dot\. How many squares\?$", q):
        return "geo_move", {"tier": mv(nums(ans)[0])}
    if re.match(r"The heart moves to the dot\. How many squares does it move to the (?:left|right)\?$", q):
        return "geo_move", {"who": "shape", "tier": mv(nums(ans)[0])}
    if re.match(r"The counter moves to the star\. (?:Write the squares\. Circle the direction|How many squares (?:up|down)|Circle the direction)[.?]$", q):
        n = (nums(ans) or [3])[0]
        return "geo_gridmove", {"tier": 0 if n <= 2 else 1 if n == 3 else 2}
    if q == "The counter moves to the star. Complete the moves.":
        n = sum(nums(ans))
        return "geo_gridmove", {"form": "two", "tier": 0 if n <= 3 else 1 if n <= 5 else 2}
    if re.match(r"(?:Move the counter \d|The counter moves \d squares? to the (?:left|right) and).*Draw a dot where it stops\.$", q):
        n = nums(q)
        return "geo_gridmove", {"form": "dot", "tier": 0 if len(n) == 1 else 1 if sum(n) <= 4 else 2}
    m = re.match(r"Start at the front\. Circle the (\d)\w\w (?:cube|shape|apple|ball)\.$|Color the (\d)\w\w cube\.$", q)
    od = lambda n: 0 if n <= 2 else 1 if n <= 4 else 2
    if m:
        return "geo_ord", {"tier": od(int(m.group(1) or m.group(2))), **({"it": "ball"} if "ball" in q else {})}
    if re.match(r"(?:The front is on the right\. )?What position is the [\w ]+\?$", q):
        n = nums(re.sub(r"^\w\) ", "", ans))
        return "geo_ord", {"form": "what", "tier": od(n[0]) if n else 1}

    # ---- coordinates
    grid = [int(x) for x in labels(svg) if re.fullmatch(r"\d+", x)]
    N = max(grid) if grid else 10
    pts = [(int(a), int(b)) for a, b in re.findall(r"\((\d+), (\d+)\)", ans)]
    if re.match(r"(?:Write the coordinates of (?:the \w+(?: and the \w+)?|each (?:point|vertex)|point [A-Z]|[A-Z](?:, [A-Z])*(?: and [A-Z])?)\.(?: Go across first, then up\.)?|These points are on an axis\. Write their coordinates\.|A and B have the same x-coordinate\. Write their coordinates\.)$", q) and pts:
        k = len(pts)
        return "geo_coord", {"tier": 0 if N <= 6 and k == 1 else min(k, 3), **({"axis": 1} if all(not a or not b for a, b in pts) else {})}
    if re.match(r"Find the point at \(\d+, \d+\)\. Write its letter\.$", q):
        return "geo_coord", {"form": "letter", "tier": 0 if N <= 6 else 1 if N <= 8 else 2}
    m = re.match(r"Plot (?:and label )?(?:[A-Z] )?\(\d+, \d+\)|Plot the 3 points\. Label them\.$|Plot the 5 points\.$", q)
    if m and "Join" not in q and "Find" not in q:
        k = max(1, len(re.findall(r"\(\d+, \d+\)", q)) if "(" in q else 3)
        return "geo_coord", {"form": "plot", "tier": min(k, 3)}
    if re.match(r"3 (?:corners|points|vertices) (?:of a (?:rectangle|square) are plotted|are vertices of a rectangle)\. (?:Find the 4th corner|Plot the 4th vertex\. Write it)\.$", q):
        return "geo_coord", {"form": "corner", "tier": 2}

    # ---- patterns
    if re.match(r"(?:Circle what comes next\.|Circle the next shape\.|Circle the shape that comes next\.|What is the next shape\? Circle (?:it|its name)\.|What is the \d+th shape\? Circle its name\.|Count to the 4th shape\. Circle its name\.|Find the missing shape\. Circle its name\.|Circle the part that repeats\.|Circle the repeat\.|Circle the repeating part\.|Find what comes next\.|Tiny's pattern goes [\w, ]+, then repeats\. Circle the mistake\.)$", q):
        if "big circle" in w:
            return None
        return pattern_match(q, w, ans, not w or w[0] == "?", svg)
    if re.match(r"(?:Circle the mistake\.|Find the mistake\.(?: Circle it\.)?)$", q) and re.search(r"\b(?:in a row|place|missing between|5th cube|extra)\b", ans):
        return pattern_match(q, w, ans, True, svg)

    m = re.match(r"A shape has ([456]) vertices\. Circle (?:what|all the shapes) it could be\.$", q)
    if m:
        return "geo_pick", {"t": "shape with %s vertices" % m.group(1), "all": 1, "tier": 1}

    # ---- circle it in the picture
    m = re.match(r"(?:Circle the object that is|Circle|Find|Color|Draw a ring around|Which is|Which one is|Which are) ((?:all |a |an |the )[\w -]+|[\w ]+)[.?](?: Write (?:the|all the) letters?\.| It is turned\.)?$", q) or re.match(r"Which (objects roll|objects stack|shape has parallel sides|shapes have (?:parallel sides)|shape has a curved surface|one rolls|shapes roll|shapes stack)[.?](?: (?:Write (?:the |all the )?letters?|Check them off|Circle all)\.)?$", q)
    if m:
        x = m.group(1)
        x = {"one rolls": "the shape that rolls", "objects roll": "all the shapes that roll", "objects stack": "all the shapes that stack", "shapes roll": "all the shapes that roll", "shapes stack": "all the shapes that stack", "shape has a curved surface": "the shape with a curved surface",
             "shapes have parallel sides": "all the shapes with parallel sides", "shape has parallel sides": "the shape with parallel sides"}.get(x, x)
        x = re.sub(r"^shapes that roll$", "all the shapes that roll", x.replace("the 3 triangles", "all the triangles").replace("the 2 triangles", "all the triangles"))
        if x == "the one that rolls":
            x = "the shape that rolls"
        if "three-quarter turn" in w:
            return None
        z = pick_target(("all the " + x[4:] if x.startswith("the ") and re.search(r"^the (?:shapes|\w+s)\b", x) and not re.search("rhombus$|lines$", x) else x))
        if z and not (z[2] and z[1] in ONLYONE) and not re.search(r"mouse|bag", q):
            return z[0], {"t": z[1], "tier": 0 if z[1] in ("circle", "sphere") else 1, **({"all": 1} if z[2] else {})}
    return None


def with_letters(m, svg):
    """Pre-K pictures have no letters over them, unless the lesson's have"""
    if m and m[0] in ("geo_pick", "geo_solidpick", "geo_pat", "geo_side", "geo_odd") and {"A", "B"} <= set(labels(svg)):
        m[1]["letters"] = 1
    return m


def key(text, pic):
    return match(text, getattr(pic, "answer", ""), getattr(pic, "svg", ""))


def ok(t, text, pic):
    m = key(text, pic)
    return bool(m) and m[0] == t


def wording(t, text, answer="", svg="", grade="K"):
    m = with_letters(match(text, answer, svg), svg) if grade == "PK" else match(text, answer, svg)
    return dict(m[1]) if m and m[0] == t else {}
