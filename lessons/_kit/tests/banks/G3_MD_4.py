"""G3.MD.4 Time: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G3.MD.4"

BANK = {
    # G3_Years_months_weeks_and_days (W24) codes: 3.MD.A.1
    #   youdo: Complete. 5 weeks = days 35
    #   youdo: Write the days. 31; 30
    #   exit: Complete. 6 weeks = days 60 months = years 42; 5
    #   exit: 2016 was a leap year. Is 2040 a leap year? Circle Yes or No. Yes No Gap: years Yes. 2040 − 2016 = 24 and 24 ÷ 
    "Years, months, weeks and days": [
        Q("3.MD.A.1", "Fill in.", work=big("3 weeks = ", B(21), " days"), wrong=[("30", "used 10 days in a week")]),
        Q("3.MD.A.1", "Fill in.", work=big("7 weeks = ", B(49), " days"), wrong=[("70", "used 10 days in a week")]),
        Q("3.MD.A.1", "Fill in.", work=big("2 years = ", B(24), " months"), wrong=[("20", "used 10 months in a year")]),
        Q("3.MD.A.1", "Fill in.", work=big("3 years = ", B(36), " months"), wrong=[("30", "used 10 months in a year")]),
    ],
    # G3_Hours_minutes_and_seconds (W25) codes: 3.MD.A.1
    #   youdo: Convert 2 minutes to seconds. 2 minutes = seconds 120
    #   youdo: Convert 3 days to hours. 3 days = hours 72
    #   exit: Convert 4 minutes to seconds. 4 minutes = seconds 240
    #   exit: Circle the longer time. 360 seconds 5 minutes 360 seconds (6 minutes)
    "Hours, minutes and seconds": [
        Q("3.MD.A.1", "Fill in.", work=big("8 minutes = ", B(480), " seconds"), wrong=[("800", "used 100 seconds in a minute")]),
        Q("3.MD.A.1", "Fill in.", work=big("5 minutes = ", B(300), " seconds"), wrong=[("500", "used 100 seconds in a minute")]),
        Q("3.MD.A.1", "Fill in.", work=big("2 days = ", B(48), " hours"), wrong=[("24", "used 1 day")]),
        Q("3.MD.A.1", "Fill in.", work=big("4 days = ", B(96), " hours"), wrong=[("48", "used 12 hours in a day")]),
    ],
    # G3_Convert_between_analogue_and_digital_times (W25) codes: 3.MD.A.1
    #   youdo: Write the digital time. 3:20
    #   youdo: It is morning. Write the digital time. a.m. 8:45 a.m.
    #   exit: It is evening. Write the digital time. p.m. 5:15 p.m.
    #   exit: Circle the digital time for 5 minutes to 8. 8:05 7:55 7:55
    "Convert between analogue and digital times": [
        Q("3.MD.A.1", "Write the digital time.", svg=clock(4, 25), work=frame(B("4:25")), kind="time", wrong=[("5:25", "read the hour hand past 4 as 5")]),
        Q("3.MD.A.1", "Write the digital time.", svg=clock(9, 40), work=frame(B("9:40")), kind="time", wrong=[("10:40", "read the hour hand as 10")]),
        Q("3.MD.A.1", "Circle the digital time for quarter past 6.", work=ch("6:15", "6:45", "3:30", right=0), wrong=[("6:45", "mixed up past and to")]),
        Q("3.MD.A.1", "Circle the digital time for 10 minutes to 3.", work=ch("3:10", "2:50", "10:03", right=1), wrong=[("3:10", "mixed up past and to")]),
    ],
    # G3_Convert_to_the_24_hour_clock (W25) codes: 3.MD.A.1
    #   youdo: Write 4:00 p.m. on the 24-hour clock. 16:00
    #   youdo: Write 9:30 a.m. on the 24-hour clock. 09:30
    #   exit: Write 5:50 p.m. on the 24-hour clock. 17:50
    #   exit: Write 6:10 a.m. on the 24-hour clock. 06:10
    "Convert to the 24 hour clock": [
        Q("3.MD.A.1", "Write 5:00 p.m. on the 24-hour clock.", work=frame(B("17:00")), kind="time", wrong=[("5:00", "did not add 12")]),
        Q("3.MD.A.1", "Write 7:30 p.m. on the 24-hour clock.", work=frame(B("19:30")), kind="time", wrong=[("7:30", "did not add 12")]),
        Q("3.MD.A.1", "Write 8:15 a.m. on the 24-hour clock.", work=frame(B("08:15")), kind="time", wrong=[("20:15", "added 12 to a morning time")]),
        Q("3.MD.A.1", "Write 11:40 p.m. on the 24-hour clock.", work=frame(B("23:40")), kind="time", wrong=[("11:40", "did not add 12")]),
    ],
    # G3_Convert_from_the_24_hour_clock (W25) codes: 3.MD.A.1
    #   youdo: Write 15:00 as a 12-hour time. p.m. 3:00 p.m.
    #   youdo: Write 07:20 as a 12-hour time. a.m. 7:20 a.m.
    #   exit: Write 22:35 as a 12-hour time. p.m. 10:35 p.m.
    #   exit: Write 00:20 as a 12-hour time. a.m. 12:20 a.m.
    "Convert from the 24 hour clock": [
        Q("3.MD.A.1", "Write 16:45 as a 12-hour time.", work=frame(B("4:45"), " p.m."), kind="time", accept=["4:45 pm", "4:45 p.m."], wrong=[("6:45", "took away 10")]),
        Q("3.MD.A.1", "Write 21:10 as a 12-hour time.", work=frame(B("9:10"), " p.m."), kind="time", accept=["9:10 pm", "9:10 p.m."], wrong=[("11:10", "took away 10")]),
        Q("3.MD.A.1", "Write 06:35 as a 12-hour time.", work=frame(B("6:35"), " a.m."), kind="time", accept=["6:35 am", "6:35 a.m."], wrong=[("6:35 p.m.", "chose the wrong half of the day")]),
        Q("3.MD.A.1", "Write 13:05 as a 12-hour time.", work=frame(B("1:05"), " p.m."), kind="time", accept=["1:05 pm", "1:05 p.m."], wrong=[("3:05", "took away 10")]),
    ],
}
