"""G4.MD.2 Statistics: lesson test bank (UNIT3_SCALE.md). Per lesson: [pre, post, (pre, post)],
each pair the same skill with new numbers; ccss = one of the lesson's codes, on or below the grade."""
from tests.items import *

UNIT = "G4.MD.2"

BANK = {
    # G4_Read_and_interpret_tables (W27) codes: 4.OA.A.3
    #   youdo: Find the books on Tuesday. books 17
    #   youdo: Circle the day with the most books. a) Sunday b) Monday c) Wednesday d) Thursday d) Thursday
    #   exit: Find how many more children chose blue than red. more children 14 (17 − 3)
    #   exit: Circle the winner of the 50 m run. Amir Dana Rami Omar Rami (8 seconds: the smallest time)
    "Read and interpret tables": [
        Q("4.OA.A.3", "How many books on Tuesday?", svg=table_svg([["Day", "Books"], ["Sunday", "23"], ["Monday", "18"], ["Tuesday", "31"]], cw=140), work=frame(B(31), " books"), wrong=[("18", "read the wrong row")]),
        Q("4.OA.A.3", "How many cups on Monday?", svg=table_svg([["Day", "Cups"], ["Sunday", "42"], ["Monday", "35"], ["Tuesday", "26"]], cw=140), work=frame(B(35), " cups"), wrong=[("27", "read the wrong row")]),
        Q("4.OA.A.3", "How many books in all?", svg=table_svg([["Day", "Books"], ["Sunday", "23"], ["Monday", "18"], ["Tuesday", "31"]], cw=140), work=frame(B(72), " books"), wrong=[("62", "did not carry")]),
        Q("4.OA.A.3", "How many cups in all?", svg=table_svg([["Day", "Cups"], ["Sunday", "42"], ["Monday", "35"], ["Tuesday", "26"]], cw=140), work=frame(B(103), " cups"), wrong=[("93", "did not carry")]),
    ],
    # G4_Read_and_interpret_timetables (W28) codes: 4.MD.A.2
    #   youdo: The 07:00 bus leaves Palm Street. Write the time it arrives at School. 07:35
    #   youdo: The 06:40 bus leaves Palm Street. Circle the time it is at the Market. a) 06:52 b) 07:05 c) 07:15 d) 07:25 b) 
    #   exit: The 13:30 bus leaves the bus station. Write the time it arrives at the Health center. 14:20
    #   exit: A train leaves at 12:15. It arrives at 14:31. Find how long the trip takes. hours minutes 2 hours 16 minutes
    "Read and interpret timetables": [
        Q("4.MD.A.2", "Write the time Bus A reaches School.", svg=table_svg([["Stop", "Bus A", "Bus B"], ["Park", "08:10", "09:25"], ["Mall", "08:35", "09:50"], ["School", "08:50", "10:05"]], cw=120), work=frame(B("08:50")), kind="time", wide=True, wrong=[("10:05", "read Bus B")]),
        Q("4.MD.A.2", "Write the time Bus B reaches the Mall.", svg=table_svg([["Stop", "Bus A", "Bus B"], ["Park", "07:45", "10:15"], ["Mall", "08:05", "10:40"], ["School", "08:20", "10:55"]], cw=120), work=frame(B("10:40")), kind="time", wide=True, wrong=[("08:05", "read Bus A")]),
        Q("4.MD.A.2", "How many minutes from Park to School on Bus A?", svg=table_svg([["Stop", "Bus A", "Bus B"], ["Park", "08:10", "09:25"], ["Mall", "08:35", "09:50"], ["School", "08:50", "10:05"]], cw=120), work=frame(B(40), " minutes"), wide=True, accept=["40 minutes", "40 min"], wrong=[("60", "counted a whole hour")]),
        Q("4.MD.A.2", "How many minutes from Park to School on Bus A?", svg=table_svg([["Stop", "Bus A", "Bus B"], ["Park", "07:45", "10:15"], ["Mall", "08:05", "10:40"], ["School", "08:20", "10:55"]], cw=120), work=frame(B(35), " minutes"), wide=True, accept=["35 minutes", "35 min"], wrong=[("75", "subtracted 745 from 820")]),
    ],
    # G4_Two_way_tables (W28) codes: 4.OA.A.3
    #   youdo: How many children in Grade 4 like bananas? 29
    #   youdo: How many children like apples altogether? 38
    #   exit: How many boys go by bus? boys 18
    #   exit: Find a and b. a = b = 13; 20
    "Two-way tables": [
        Q("4.OA.A.3", "How many Grade 5 children like apples?", svg=table_svg([["", "Apples", "Bananas"], ["Grade 4", "14", "22"], ["Grade 5", "19", "16"]], cw=130), work=frame(B(19), " children"), wrong=[("14", "read Grade 4")]),
        Q("4.OA.A.3", "How many Grade 4 children like milk?", svg=table_svg([["", "Juice", "Milk"], ["Grade 4", "27", "13"], ["Grade 5", "18", "24"]], cw=130), work=frame(B(13), " children"), wrong=[("24", "read Grade 5")]),
        Q("4.OA.A.3", "How many children like bananas in all?", svg=table_svg([["", "Apples", "Bananas"], ["Grade 4", "14", "22"], ["Grade 5", "19", "16"]], cw=130), work=frame(B(38), " children"), wrong=[("22", "read one grade")]),
        Q("4.OA.A.3", "How many children like juice in all?", svg=table_svg([["", "Juice", "Milk"], ["Grade 4", "27", "13"], ["Grade 5", "18", "24"]], cw=130), work=frame(B(45), " children"), wrong=[("27", "read one grade")]),
    ],
    # G4_Angles_are_additive (W28) codes: 4.MD.C.7
    #   youdo: Find the whole angle. 20 + 60 = 80°
    #   youdo: Find the missing angle. 90 − 40 = 50°
    #   exit: Find the whole angle. 45 + 25 = 70°
    #   exit: Find the missing angle. 90 − 30 = 60°
    "Angles are additive: find an unknown angle in a decomposed angle": [
        Q("4.MD.C.7", "Find the whole angle.", svg=angle_pic(85, parts=[35, 85], labels=["35°", "50°"]), work=big("35° + 50° = ", B(85), "°"), accept=["85°", "85 degrees"], wrong=[("15", "subtracted")]),
        Q("4.MD.C.7", "Find the whole angle.", svg=angle_pic(70, parts=[25, 70], labels=["25°", "45°"]), work=big("25° + 45° = ", B(70), "°"), accept=["70°", "70 degrees"], wrong=[("20", "subtracted")]),
        Q("4.MD.C.7", "Find the missing angle. The whole angle is 90°.", svg=angle_pic(90, parts=[35, 90], labels=["35°", "?"]), work=big("90° − 35° = ", B(55), "°"), accept=["55°", "55 degrees"], wrong=[("125", "added")]),
        Q("4.MD.C.7", "Find the missing angle. The whole angle is 180°.", svg=angle_pic(180, parts=[110, 180], labels=["110°", "?"]), work=big("180° − 110° = ", B(70), "°"), accept=["70°", "70 degrees"], wrong=[("290", "added")]),
    ],
}
