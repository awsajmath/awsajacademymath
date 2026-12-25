"""The lesson's own schedule or time line, as params for the schedule types (lessons/regen/strands/timetable.js).

coverage_strands calls
    ok(type, text, svg)                      the match stands only when the lesson's picture is the one the type draws:
                                             tt_read / tt_long a schedule of one of the lessons' own networks (_yb63.ttable
                                             or the Read lesson's tables); tt_line / tt_later a time line (_yb63.tline orange,
                                             _yb56.tline blue). The day plan (Time / Lesson) and a picture-less word problem: left out.
    wording(type, text, answer, pic, grade)  net, q (the lesson's own question), ring, span, fw, st, strat, labs, mid, fr and
                                             the tier: the lesson's own answer form (0 circle, 1 boxes, 2 the next-train line).
text is the row text ("prompt | work"); svg the lesson problem's picture.
"""
import html
import re

NETS = {
    ("Al Wakra", "Airport", "Museum", "Stadium"): "metro",
    ("School", "Souq", "Park", "Library"): "bus",
    ("Bus station", "School", "Pool", "Health center", "Library"): "rbus",
    ("Al Bahar", "Souq Road", "Park", "Museum", "City Center"): "rtrain",
    ("Palm Street", "Sports Club", "Market", "School"): "rsbus",
}
_TIME = re.compile(r"\b\d{1,2}:\d\d\b")


def _texts(svg):
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip() for t in re.findall(r"<text\b[^>]*>(.*?)</text>", svg or "", flags=re.S)]


def net(svg):
    """the lesson's network, from the stop names down the side of its table (None: not one of the lessons' schedules)"""
    ts = _texts(svg)
    for stops, name in NETS.items():
        if all(s in ts for s in stops) and (("#dcebfa" in svg) == (name in ("metro", "bus"))):
            return name
    return None


def line_look(svg):
    """'or' (_yb63.tline), 'bl' (_yb56.tline) or None; a time line has no table cells"""
    if not svg or "data-cell" in svg and "#dcebfa" in svg:
        return None
    if not any(_TIME.fullmatch(t) for t in _texts(svg)):
        return None
    if 'stroke="#f08a24"' in svg:
        return "or"
    if 'stroke="#2f6fd1"' in svg and "<path" in svg:
        return "bl"
    return None


def ok(t, text, svg):
    if t in ("tt_read", "tt_long"):
        return net(svg) is not None
    if t in ("tt_line", "tt_later"):
        return line_look(svg) is not None and net(svg) is None
    return False


def _mins(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def _frame(work):
    """the lesson's frame with [] before each unit word that has no number in front ("The duration is minutes." ->
    "The duration is [] minutes."; "6 min + 1 h + 12 min = h min" -> "6 min + 1 h + 12 min = [] h [] min")"""
    work = work.strip()
    return re.sub(r"(?<![\d\[\]] )(?<!\d)\b(h|min|minutes|hour|hours)\b", r"[] \1", work)


def wording(t, text, answer="", pic=(), grade="G4"):
    svg = getattr(pic, "svg", "") or ""
    prompt, _, work = text.partition(" | ")
    P = {}
    if t in ("tt_read", "tt_long"):
        P["net"] = net(svg)
        yb63 = P["net"] in ("metro", "bus")
    if t == "tt_read":
        if re.search(r"1\. Find the next (?:bus|train)\. 2\.", prompt):
            P.update(q="next", tier=2)  # the lesson's own 2 steps: the Harder rung is its Same
        elif re.search(r"Find the time of the next", prompt):
            P.update(q="nextonly", tier=1)
        elif re.search(r"Find the latest", prompt):
            P.update(q="latest", tier=1)
        elif re.search(r"leaves .+ at \d\d:\d\d\. Find when", prompt):
            P.update(q="leaves", tier=1)
        elif re.search(r"Find when (?:Train|Bus) \w gets to", prompt):
            P.update(q="col", tier=1)
        elif re.search(r"gets on the \d\d:\d\d", prompt):
            P.update(q="on", tier=1)
        else:
            P.update(q="first", tier=0 if re.search(r"Circle the time", prompt) else 1)
        if re.search(r'stroke="#d62828" stroke-width="3\.6"', svg):
            P["ring"] = 1
        return P
    if t == "tt_long":
        if re.search(r"Find how long (?:Train|Bus) \w takes", prompt):
            P["q"] = "col"
        elif re.search(r"is at .+ at \d\d:\d\d\. Find how long the trip from", prompt):
            P["q"] = "at"
        elif re.search(r"takes the \d\d:\d\d (?:bus|train) from", prompt):
            P["q"] = "takes"
        else:
            P["q"] = "first"
        P["span"] = "hm" if re.search(r"\b(?:h|hours?)\b", work + " " + answer) else "min"
        P["fw"] = "hour" if re.search(r"\bhours?\b", work + " " + answer) else "hmin" if yb63 else "hour"
        P["tier"] = 1
        return P
    look = line_look(svg)
    if t == "tt_later":
        P["tier"] = 1
        if re.search(r"p\.m\.", text):
            P["pm"] = 1
        return P
    # tt_line: the time line's own look, jumps and frame
    times = [x for x in _texts(svg) if _TIME.fullmatch(x)]
    s, e = _mins(times[0]), _mins(times[-1])
    d = e - s
    mids = [_mins(x) for x in times[1:-1]]
    P["st"] = look
    if not mids and look == "bl" and d >= 60:
        P.update(strat="hr", mid="blank")  # the Read lesson: the whole hours first, a box under the middle check mark
    elif not mids and s // 60 == e // 60:
        P["strat"] = "one"
    elif mids and all(m % 60 for m in mids):
        P["strat"] = "hr"
    else:
        P["strat"] = "oc"
    labels = _texts(svg)
    if any(re.fullmatch(r"\+?\d+ (?:min|h)", x) for x in labels):
        P["labs"] = "show"
    elif "?" in labels:
        P["labs"] = "q"
    else:
        P["labs"] = "box"
    P["span"] = "hm" if d >= 60 else "min"
    P["fw"] = "hour" if re.search(r"\bhours?\b", work) else "hmin" if look == "or" else "hour"
    q = prompt.strip()
    ts = _TIME.findall(q)
    if ts:
        q = q.replace(ts[0], "{s}", 1)
        if len(ts) > 1:
            q = q.replace(ts[1], "{e}", 1)
    P["q"] = q
    if work.strip():
        P["fr"] = _frame(work)
    P["tier"] = 1
    return P
