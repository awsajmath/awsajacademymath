"""Writes measure_rules.json and statistics_rules.json (the coverage rules of lessons/regen/strands/measure.js) from the
readable patterns below. Every pattern is anchored on the whole row text ("prompt | work", the boxes gone), so a problem
with a picture, a story or a reason never matches by accident.

    python3 lessons/regen/strands/measure_rules_build.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = r"\d[\d,]*"                      # a whole number (4,000)
D = r"\d[\d,]*(?:\.\d+)?"           # a whole number or a decimal (3.5)
TU = r"(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?)"
MU = r"(?:mm|cm|m|km|g|kg|mL|L)"
U = rf"(?:{TU}|{MU})"
W = r"(?:seconds|minutes|hours|days|weeks|months|years|millimeters|centimeters|meters|kilometers|grams|kilograms|milliliters|liters)"
EQ = rf"{D} {U} = {U}"               # "3 minutes = seconds" (the box is gone)
QD = r"QR \d+ and \d+ dh"
T12 = r"\d{1,2}:\d\d [ap]\.m\."
POLY = r"(?:triangle|square|pentagon|hexagon|octagon)"

MEASURE = [
    # one unit to another: Convert 3 minutes to seconds. | 3 minutes = seconds ; Convert. | 6 kg = g ; Complete. | 3 weeks = days ;
    # Find the hours in 2 days. | 2 days = hours ; Change 2 minutes to seconds. | seconds ; How many hours in 1 day? | hours ;
    # the Check boxes: | 1 hour = minutes ; multi-line: Convert. | 9 km = m 12,000 m = km
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^Convert {D} {U} to {W}\. \| {EQ}$", "Convert 3 minutes to seconds. | 3 minutes = seconds"),
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^(?:Convert|Complete)\. \| {EQ}(?: {EQ}){{0,2}}$", "Convert. | 6 kg = g (1 to 3 lines)"),
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^(?:Complete\. )?\| (?:Complete\. )?{EQ}$", "the Check: | 1 hour = minutes"),
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^Find the {TU} in {N} {TU}\. \| {N} {TU} = {TU}$", "Find the hours in 2 days. | 2 days = hours"),
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^(?:Change|Convert) {N} {TU} to {TU}\. \| {TU}$", "Change 2 minutes to seconds. | seconds"),
    ("measure_convert", "G1 G2 G3 G4 G5", rf"^How many {TU} in {N} {TU}\? \| {TU}$", "How many hours in 1 day? | hours"),
    # two units to one: Convert QR 3 and 7 dh to dirhams. | QR 3 and 7 dh = dh ; Convert to dirhams. | QR 3 and 52 dh = dh ;
    # Convert 2 kg 300 g to grams. | 2 kg 300 g = g ; Change 2 minutes and 17 seconds to seconds. | seconds ;
    # 1 hour and 20 minutes. How many minutes? | minutes
    ("measure_join", "G1 G2 G3 G4 G5", rf"^Convert {QD} to dirhams\. \| {QD} = dh$", "Convert QR 3 and 7 dh to dirhams."),
    ("measure_join", "G1 G2 G3 G4 G5", rf"^Convert to dirhams\. \| {QD} = dh$", "Convert to dirhams. | QR 3 and 52 dh = dh"),
    ("measure_join", "G1 G2 G3 G4 G5", rf"^Convert (\d+) ({MU}) (\d+) ({MU}) to {W}\. \| \1 \2 \3 \4 = \4$", "Convert 2 kg 300 g to grams."),
    ("measure_join", "G1 G2 G3 G4 G5", rf"^Change \d+ {TU} and \d+ {TU} to {TU}\. \| {TU}$", "Change 2 minutes and 17 seconds to seconds."),
    ("measure_join", "G1 G2 G3 G4 G5", rf"^\d+ {TU} and \d+ {TU}\. How many {TU}\? \| {TU}$", "1 hour and 20 minutes. How many minutes?"),
    # one unit to two (the answer-style ladder): Convert to riyals and dirhams. | 718 dh = QR and dh ; Convert 645 dh to riyals and dirhams. ;
    # How many weeks and days are in 52 days? | 52 days = weeks and days ; Change 75 seconds to minutes and seconds. ; Write 4,750 g in kg and g.
    ("measure_split", "G2 G3 G4 G5", rf"^Convert (?:{N} dh )?to riyals and dirhams\. \| {N} dh = QR and dh$", "718 dh = QR [] and [] dh"),
    ("measure_split", "G2 G3 G4 G5", rf"^How many weeks and days are in {N} days\? \| {N} days = weeks and days$", "52 days = [] weeks and [] days"),
    ("measure_split", "G2 G3 G4 G5", rf"^Convert {N} days to weeks and days\. \| {N} days = weeks and days$", "45 days = [] weeks and [] days"),
    ("measure_split", "G2 G3 G4 G5", rf"^Change {N} seconds to minutes and seconds\. \| {N} seconds = minutes? and seconds$", "75 seconds = [] minute and [] seconds"),
    ("measure_split", "G2 G3 G4 G5", rf"^Write {N} ({MU}) in ({MU}) and \1\. \| {N} \1 = \2 \1$", "Write 4,750 g in kg and g."),
    # money (the answer-style ladder): Add the money. | QR 3 and 12 dh + QR 5 and 20 dh = QR and dh ; Add. QR 3 and 19 dh + QR 1 and 54 dh | ... QR and dh ;
    # the same for Subtract ; A teddy costs QR 8 and 50 dh. You pay with QR 10. How much change? | QR and dh
    ("measure_money", "G2 G3", rf"^(?:Add|Subtract) the money\. \| {QD} [+−] {QD} = QR and dh$", "Add the money. | ... = QR [] and [] dh"),
    ("measure_money", "G2 G3", rf"^(?:Add|Subtract)\. {QD} [+−] {QD} \| (?:riyals: QR dirhams: dh (?:total: )?)?QR and dh$", "Add. QR 3 and 19 dh + QR 1 and 54 dh"),
    ("measure_money", "G2 G3", rf"^An? [a-z ]+ costs? {QD}\. You pay (?:with )?QR \d+\. How much change\? \| QR and dh$", "A teddy costs QR 8 and 50 dh. You pay with QR 10."),
    # the 24-hour clock (the answer-style ladder): Write 8:45 a.m. on the 24-hour clock. ; Write 18:10 as a 12-hour time. | p.m.
    ("measure_time24", "G3 G4", rf"^(?:\| )?Write {T12} on the 24-hour clock\.(?: \|)?$", "Write 8:45 a.m. on the 24-hour clock."),
    ("measure_time24", "G3 G4", r"^Write \d\d:\d\d as a 12-hour time\. \| [ap]\.m\.$", "Write 18:10 as a 12-hour time. | p.m."),
    # perimeter from the sides in the words
    ("measure_perimeter", "G3 G4", r"^A rectangle is \d+ (cm|m) long and \d+ \1 wide\. Find the perimeter\. \| Perimeter = \1$", "A rectangle is 7 cm long and 5 cm wide."),
    ("measure_perimeter", "G3 G4", r"^A rectangle has a perimeter of \d+ (cm|m)\. The length is \d+ \1\. Find the width\. \| Width = \1$", "the width from the perimeter"),
    ("measure_perimeter", "G3 G4", rf"^A (?:regular )?{POLY} has a perimeter of \d+ (cm|m)\. Find the length of 1 side\. \| (?:\d+ ÷ \d+ = |1 side is )\1\.?$", "1 side from the perimeter"),
]
STATS = [
    ("stats_mean", "G5", r"^Find the mean of \d+(?:, \d+)* and \d+\. \| (?:Mean = )?$", "Find the mean of 2, 6 and 4."),
    ("stats_mean", "G5", r"^The mean of (\d+) numbers is \d+\. What is the total of the \1 numbers\? \| Total =$", "the total from the mean"),
]


def write(name, strand, about, rules):
    out = {"strand": strand, "about": about,
           "rules": [{"type": t, "grades": g, "pattern": p, "note": n} for t, g, p, n in rules]}
    (HERE / name).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")


write("measure_rules.json", "measurement",
      "Coverage rules for the Measurement strand (lessons/regen/strands/measure.js), round 1: the kinds with no picture. "
      "Built by measure_rules_build.py. First match wins; case-insensitive; each pattern is the whole row text.", MEASURE)
write("statistics_rules.json", "statistics-data",
      "Coverage rules for Statistics and Data: the mean (stats_mean in lessons/regen/strands/measure.js). Built by measure_rules_build.py.", STATS)
