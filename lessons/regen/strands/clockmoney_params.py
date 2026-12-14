"""The lesson's own wording and size, as params for clock_read and money_count (lessons/regen/strands/clockmoney.js).

coverage_strands.params_for calls wording(type, text, answer, pic) for clock_* and money_*. Each keeps the lesson's
own question (ask), its answer frame (kind) and the size class of its own time or money (s; af = 'box', the lesson's
digit-box form, so Same is the lesson's form and Easier / Harder step to choices / a writing line of the same size).
    clock_read   kind (past | to | half | oclock | hour | digital | ampm | h24), ask, it (False: no "It is"), part, s
    money_count  kind (dh | dhs | riyals | qrdhw | qrdh | dec), ask, words (the money listed in the question), s
    clock_match  look (g1 | plain | dframe | light: the lesson's digital card), h24, draw (its draw words, {t}), s
    time_words, time_ampm  look (the lesson's digital card), s = 0, af = 'box'
    time_digital           part (True: the words say "in the evening"; Same prints the a.m. or p.m.), s = 0, af = 'box'

    wording(type, text, answer="", pic=()) -> dict of params (pic: the picture's numbers, coverage_strands.pic_numbers)
"""
import re


def _parts(text):
    """"prompt | work" -> (the question, the printed answer words); a Check box ("| What time is it? [PIC] o'clock") has
    its question in the work line, before the picture"""
    ask, work = (re.split(r"\s*\|\s*", text.strip(), maxsplit=1) + [""])[:2]
    ask, work = ask.strip(), work.strip()
    if ask == "" and "[PIC]" in work:
        ask, work = [x.strip() for x in work.split("[PIC]", 1)]
    return ask, work


def _minute_class(m, kind):
    if kind == "digital":
        return 0 if m == 0 else 1 if m == 30 else 2 if m in (15, 45) else 3 if m % 5 == 0 else 4
    return 0 if m % 15 == 0 else 1 if m % 5 == 0 else 2


def clock(text, answer):
    ask, work = _parts(text)
    P = dict(af="box")
    part = re.match(r"It is (morning|afternoon|evening|night)\. (.*)$", ask)
    m = re.search(r"(\d{1,2}):(\d\d)", answer or "")
    mins = int(m.group(2)) if m else 0
    if part:
        P["part"], P["ask"] = part.group(1), part.group(2)
        P["kind"] = "h24" if "24-hour" in ask else "ampm"
        P["s"] = _minute_class(mins, P["kind"])
        return P
    P["ask"] = ask
    if re.fullmatch(r"minutes past", work):
        P.update(kind="past", s=0)
    elif re.fullmatch(r"minutes to", work):
        P.update(kind="to", s=0)
    elif "half past" in work:
        P.update(kind="half", s=0, it=work.startswith("It is"))
    elif re.search(r"o[’']clock", work):
        P.update(kind="oclock", s=0, it=work.startswith("It is"))
    elif ask == "Write the hour.":
        P.update(kind="hour", s=0)
    else:
        P.update(kind="digital", s=_minute_class(mins, "digital"))
    return P


_ITEM = re.compile(r"QR (\d+)|(\d+) dh")


def _amount(answer):
    """the lesson's own answer in dirhams: "6 riyals and 66 dirhams", "QR 5 and 85 dh", "91 dirhams", "85 dh", "QR 15.90" """
    a = (answer or "").replace(",", "")
    m = re.search(r"QR (\d+)\.(\d\d)", a)
    if m:
        return int(m.group(1)) * 100 + int(m.group(2))
    q = re.search(r"(\d+) riyals?|QR (\d+)", a)
    d = re.search(r"(\d+) (?:dirhams?|dh)\b", a)
    if not q and not d:
        return None
    return (int(q.group(1) or q.group(2)) * 100 if q else 0) + (int(d.group(1)) if d else 0)


def _split(nums, total):
    """the lesson's picture numbers (notes first, then coins, as the lessons draw them) -> (notes, coins) in dirhams"""
    if any("." in x for x in nums):
        return [int(x) * 100 for x in nums if "." not in x], [round(float(x) * 100) for x in nums if "." in x]
    v = [int(x) for x in nums]
    for k in range(len(v) + 1):
        if total is not None and sum(100 * x for x in v[:k]) + sum(v[k:]) == total:
            return [100 * x for x in v[:k]], v[k:]
    return [], v


def money(text, answer, pic):
    ask, work = _parts(text)
    P = dict(af="box")
    words = re.match(r"(How much money\?) ((?:QR \d+|\d+ dh)(?:, (?:QR \d+|\d+ dh))+)$", ask)
    if words:
        P["words"], ask = True, words.group(1)
        vals = [int(a) * 100 if a else int(b) for a, b in _ITEM.findall(words.group(2))]
        notes, coins = [x for x in vals if x >= 100], [x for x in vals if x < 100]
    else:
        notes, coins = _split(list(pic or ()), _amount(answer))
    P["ask"] = ask
    cs = sum(coins)
    if re.fullmatch(r"(?:\| )?dirhams", work):
        kind = "dh"
    elif work == "dh":
        kind = "dhs"
    elif work == "riyals":
        kind = "riyals"
    elif work == "riyals and dirhams":
        kind = "qrdhw"
    elif work == "QR" and any("." in x for x in (pic or ())):
        kind = "dec"
    else:
        kind = "qrdh"
    P["kind"] = kind
    if kind in ("dh", "dhs"):
        s = 0 if len(coins) <= 3 and cs <= 60 and len(set(coins)) == len(coins) else 1 if len(coins) <= (5 if kind == "dh" else 4) else 2
    elif kind == "riyals":
        s = 0 if len(notes) <= 3 and max(notes or [0]) <= 500 else 1 if len(notes) <= 4 else 2
    else:
        s = 2 if cs >= 100 else 0 if len(notes) <= 2 and len(coins) <= 3 and max(notes or [0]) <= 500 else 1
    P["s"] = s
    return P


# the lessons' digital cards, by their own colors: _yb43.digi (G1), _yb44.digital, _yb46.dclock, _yb47.dclock (G3)
_LOOKS = [("#26313d", "g1"), ("#f4f4f4", "plain"), ("#3b4a5a", "dframe"), ("#e7ebef", "light")]
_DRAW = [(re.compile(r"^Draw the hands\. Show \d{1,2}:\d\d\.$"), "Draw the hands. Show {t}."),
         (re.compile(r"^Draw the hands to show \d{1,2}:\d\d\.$"), "Draw the hands to show {t}."),
         (re.compile(r"^Draw the hands\. Show the time\.$"), "Draw the hands. Show the time.")]


def match(text, pic):
    """clock_match: the lesson's card look (look), a 24-hour card (h24), its own draw words (draw, {t} for the time) and
    the size class of its time (s: 0 half past, 1 quarter past / to, 2 five minutes); af = 'box' (Same writes the time)"""
    ask, work = _parts(text)
    svg = getattr(pic, "svg", "") or ""
    P = dict(af="box")
    for col, look in _LOOKS:
        if col in svg:
            P["look"] = look
            break
    t = re.search(r"\b(\d{1,2}):(\d\d)\b", ask) or re.search(r">\s*(\d{1,2}):(\d\d)\s*<", svg)   # the words, else the card
    hh, mm = (t.group(1), int(t.group(2))) if t else ("1", 30)
    if int(hh) >= 13 or hh.startswith("0"):
        P["h24"] = True
    for rx, words in _DRAW:
        if rx.match(ask):
            P["draw"] = words
    P["s"] = 0 if mm in (0, 30) else 1 if mm in (15, 45) else 2
    return P


def circle_time(t, text, pic):
    """time_words, time_digital, time_ampm (circle the time, the digital card): the lesson's card look; time_digital: does
    the lesson say the time of day ("quarter past 9 in the evening")? One size (s 0); af 'box' (Same writes the boxes)."""
    ask, work = _parts(text)
    svg = getattr(pic, "svg", "") or ""
    P = dict(af="box", s=0)
    for col, look in _LOOKS:
        if col in svg:
            P["look"] = look
            break
    if t == "time_digital":
        P.setdefault("look", "light")
        if re.search(r" in the (?:morning|afternoon|evening)\.$", ask):
            P["part"] = True
    return P


def wording(t, text, answer="", pic=()):
    if t == "clock_match":
        return match(text, pic)
    if t in ("time_words", "time_digital", "time_ampm"):
        return circle_time(t, text, pic)
    if t == "clock_read":
        return clock(text, answer)
    if t == "money_count":
        return money(text, answer, pic)
    return {}
