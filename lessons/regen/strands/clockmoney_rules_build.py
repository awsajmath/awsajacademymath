"""Writes clockmoney_rules.part.json: the coverage rules of lessons/regen/strands/clockmoney.js (clock_read, money_count,
clock_match, and circle the time: time_words, time_digital, time_ampm).

A ".part.json" rules file adds its rules to its strand's own rules file (here measure_rules.json, strand measurement):
coverage_strands.load_rules reads it with the strand's file, so one strand keeps one row in every report. Every rule here
is a picture rule: "pattern" on the words (whole row text, "prompt | work", the boxes gone) and "pic" on the lesson
picture's own labels, so only a problem with ONE clock face, or with plain coins and notes only, can match.

    python3 lessons/regen/strands/clockmoney_rules_build.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLOCK = r"^1 2 3 4 5 6 7 8 9 10 11 12(?: 0 5 10 15 20 25 30 35 40 45 50 55)?$"     # one clock face (the 5-minute ring or not)
COINS = r"^(?:(?:1|5|10|25|50) dh ?){2,}$"                                          # dh coins only
NOTES = r"^(?:QR (?:1|5|10|20|50|100) ?){2,}$"                                      # QR notes only
MIXED = r"^(?:QR (?:1|5|10|20|50|100) )+(?:(?:1|5|10|25|50) dh ?)+$"                # notes then coins, as the lessons draw them
DEC = r"^(?:QR (?:1|5|10|20|50|100) )+(?:0\.(?:01|05|10|25|50) ?)+$"                # notes and coins labelled 0.25 (a decimal lesson)
PART = r"(?:morning|afternoon|evening|night)"
FACE = r"1 2 3 4 5 6 7 8 9 10 11 12"
CARD_FACE = rf"^\d{{1,2}}:\d\d {FACE}$"                                              # a digital card, then one blank face
ONE_CARD = r"^\d{1,2}:\d\d$"                                                         # one digital card (and maybe its sky tile)
MATCH = rf"^(?:(?:{FACE}|\d{{1,2}}:\d\d) [A-D] ?){{3,4}}$"                           # clocks and cards, each with its letter

RULES = [
    # clock: What time is it? | minutes past / minutes to (G2), It is half past . / It is o'clock. (G1)
    ("clock_read", "G1 G2 G3", r"^What time is it\? \| minutes (?:past|to)$", CLOCK, "What time is it? | [] minutes past []"),
    ("clock_read", "G1 G2 G3", r"^What time is it\? \| It is (?:half past \.|o’clock\.)$", CLOCK, "What time is it? | It is half past []."),
    ("clock_read", "G1 G2 G3", r"^\| What time is it\? \[PIC\] (?:o'clock|o’clock|half past)$", CLOCK, "the Check: What time is it? [] o'clock"),
    ("clock_read", "G1 G2 G3", r"^\| Write the hour\. \[PIC\]$", CLOCK, "the Check: Write the hour."),
    # clock to a digital time: Write the time on the digital clock. | : ; Write the time. | : ; Write the digital time. ; the Check's Write the time.
    ("clock_read", "G1 G2 G3", r"^(?:Write the time on the digital clock\.|The hands show a time\. Write it on the digital clock\.|Write the time\.) \| :$", CLOCK, "Write the time on the digital clock. | []:[]"),
    ("clock_read", "G1 G2 G3", r"^Write the digital time\. \|$", CLOCK, "Write the digital time."),
    ("clock_read", "G1 G2 G3", r"^\| Write the time\. \[PIC\]$", CLOCK, "the Check: Write the time."),
    ("clock_read", "G2 G3", rf"^It is {PART}\. Write the (?:digital )?time\. \| [ap]\.m\.$", CLOCK, "It is morning. Write the digital time. | []:[] a.m."),
    ("clock_read", "G3", rf"^It is {PART}\. Write the time on the 24-hour clock\. \|$", CLOCK, "It is evening. Write the time on the 24-hour clock."),
    # match the clocks: a digital card beside (or above) a blank clock, "Draw the hands. Show 4:30." (G1 to G3: all 13
    # draw problems with a card); the clocks and cards to match, "Circle all the clocks that show 6:35. | A B C D"
    ("clock_match", "G1 G2 G3", r"^Draw the hands(?:\. Show (?:the time|\d{1,2}:\d\d)| to show \d{1,2}:\d\d)\. \|$", CARD_FACE,
     "Draw the hands. Show 4:30. (a digital card and a blank clock)"),
    ("clock_match", "G1 G2 G3", r"^Circle all the clocks that show \d{1,2}:\d\d\. \| A B C D$", MATCH, "Circle all the clocks that show 6:35."),
    # money: count the drawn coins and notes
    # circle the time (a digital card, survey group 2): card -> words; a.m. or p.m. for the card (the card and a sun or moon
    # tile only: the picture's one label is the card's time)
    ("time_words", "G2 G3", r"^Circle the time the digital clock shows\. \| a\) \d+ minutes? (?:past|to) \d+ b\) ", ONE_CARD,
     "Circle the time the digital clock shows. | a) 15 minutes past 9 b) ..."),
    ("time_ampm", "G2 G3", r"^Circle a\.m\. or p\.m\. \| a\.m\. p\.m\.$", ONE_CARD, "Circle a.m. or p.m. (a card and a sun tile)"),
    ("time_ampm", "G2 G3", r"^[A-Z][a-z]+(?: [a-z]+)* in the (?:morning|afternoon|evening)\. Write a\.m\. or p\.m\. \| \d{1,2}:\d\d$", ONE_CARD,
     "School starts in the morning. Write a.m. or p.m. | 7:30 []"),
    ("money_count", "G2 G3", r"^(?:\| )?Count the money\.(?: Start with the greatest coin\.)? (?:\[PIC\] )?(?:\| )?dirhams$", COINS, "Count the money. | [] dirhams"),
    ("money_count", "G2 G3", r"^\| How much money\? \[PIC\] dh$", COINS, "the Check: How much money? [] dh"),
    ("money_count", "G2 G3", r"^Count the money\. \| riyals$", NOTES, "Count the money. | [] riyals"),
    ("money_count", "G2 G3", r"^Count the money\. \| riyals and dirhams$", MIXED, "Count the money. | [] riyals and [] dirhams"),
    ("money_count", "G2 G3", r"^(?:How much money\?|Write the amount\.) \| QR and dh$", MIXED, "How much money? | QR [] and [] dh"),
    ("money_count", "G3", r"^Count the money\. Write the amount\. \| QR$", DEC, "Count the money. Write the amount. | QR [] (coins labelled 0.25)"),
]
TW = r"(?:\d+ minutes (?:past|to)|quarter (?:past|to)|half past) \d{1,2}"                # a time in words
# money listed in the words (no picture): How much money? QR 10, QR 5, 25 dh, 10 dh, 1 dh | riyals and dirhams
WORDS = [
    # circle the time, words -> digital (no picture): "Circle the digital time for 20 minutes to 3.", "Write the digital time
    # for quarter past 9 in the evening. | [] p.m."
    ("time_digital", "G3", rf"^Circle the digital time for {TW}\. \| (?:a\) )?\d{{1,2}}:\d\d ", "Circle the digital time for 20 minutes to 3. | a) 3:20 b) 2:40 ..."),
    ("time_digital", "G3", rf"^Write the digital time for {TW} in the (?:morning|afternoon|evening)\. \| [ap]\.m\.$", "Write the digital time for quarter past 9 in the evening. | [] p.m."),
    ("money_count", "G2 G3", r"^How much money\? (?:QR (?:1|5|10|20|50|100)|(?:1|5|10|25|50) dh)(?:, (?:QR (?:1|5|10|20|50|100)|(?:1|5|10|25|50) dh))+ \| (?:riyals and dirhams|QR and dh)$",
     "How much money? QR 10, QR 5, 25 dh, 10 dh, 1 dh | [] riyals and [] dirhams"),
]


def main():
    out = {"strand": "measurement", "part_of": "measure_rules.json",
           "about": "Picture rules for clock_read, clock_match, money_count and circle the time (time_words, time_ampm; time_digital has words rules) (lessons/regen/strands/clockmoney.js). Built by clockmoney_rules_build.py. "
                    "Read with measure_rules.json (coverage_strands.load_rules); picture rules are tried first.",
           "rules": [dict(type=t, grades=g, pattern=p, pic=pc, note=n) for t, g, p, pc, n in RULES] +
                    [dict(type=t, grades=g, pattern=p, note=n) for t, g, p, n in WORDS]}
    (HERE / "clockmoney_rules.part.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"clockmoney_rules.part.json: {len(out['rules'])} rules")


if __name__ == "__main__":
    main()
