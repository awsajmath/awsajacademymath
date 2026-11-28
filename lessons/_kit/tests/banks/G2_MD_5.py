"""G2.MD.5 Statistics: unit test bank. 3-6 lessons a track: 2 items each."""
from tests.items import Q, B, ch, frame, labeled
from tests.k2pics import pictogram, bar_chart, tally, table

UNIT = "G2.MD.5"
BOOKS = pictogram([("Mon", 3), ("Tue", 5), ("Wed", 4)])
POINTS = bar_chart([("Ali", 35), ("Sam", 20), ("Mo", 45)], top=50, step=10)
SPORT = table([("football", "8", "6"), ("tennis", "4", "5")], head=("", "boys", "girls"), cw=(150, 100, 100))

BANK = {
    "Interpret pictograms": [
        Q("2.MD.D.10", "Find how many books on Tuesday. 1 circle = 2 books.", svg=BOOKS, work=frame(B(10), " books"), wrong=[("5", "counted circles, not books")]),
        Q("2.MD.D.10", "Find how many more books on Tuesday than Monday.", svg=BOOKS, work=frame("1 circle = 2 books.") + frame(B(4), " more"),
          wrong=[("2", "counted circles, not books")]),
    ],
    "Draw pictograms": [
        Q("2.MD.D.10", "Fill in. 1 circle = 2 pets.", work=frame("8 dogs: draw ", B(4), " circles"), wrong=[("8", "drew 1 circle for each pet")]),
        Q("2.MD.D.10", "Fill in. 1 circle = 2 pets.", work=frame("12 cats: draw ", B(6), " circles"), wrong=[("12", "drew 1 circle for each pet")]),
    ],
    "Interpret bar charts": [
        Q("2.MD.D.10", "Find how many points Ali got.", svg=POINTS, work=frame(B(35), " points"), wrong=[("30", "read the line below")]),
        Q("2.MD.D.10", "Find how many more points Mo got than Sam.", svg=POINTS, work=frame(B(25), " more"), wrong=[("65", "added")]),
    ],
    "Draw bar charts": [
        Q("2.MD.D.10", "Circle the bar that shows 5.", svg=bar_chart([("A", 4), ("B", 6), ("C", 5)], top=8, step=2), work=ch("A", "B", "C", right=2),
          wrong=[("B", "read the wrong line")]),
        Q("2.MD.D.10", "Circle the bar that shows 7.", svg=bar_chart([("A", 7), ("B", 8), ("C", 6)], top=8, step=2), work=ch("A", "B", "C", right=0),
          wrong=[("B", "read the wrong line")]),
    ],
    "Collect and represent data": [
        Q("2.MD.D.10", "Count the tally marks.", svg=tally(16, h=56), work=frame(B(16)), wrong=[("14", "counted each gate as 4")]),
        Q("2.MD.D.10", "Circle the tally for 13.", svg=labeled(("A", tally(13, h=50)), ("B", tally(12, h=50))), work=ch("A", "B", right=0),
          wrong=[("B", "counted each gate as 4")]),
    ],
    "Two-way tables": [
        Q("2.MD.D.10", "Find how many girls chose tennis.", svg=SPORT, work=frame(B(5)), wrong=[("4", "read the boys column")]),
        Q("2.MD.D.10", "Find how many children chose football.", svg=SPORT, work=frame(B(14)), wrong=[("8", "counted only the boys")]),
    ],
}
