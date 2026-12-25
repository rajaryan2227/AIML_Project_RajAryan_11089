domains
    faculty, subject, room, day = symbol
    time = string
 
predicates
    teaches(faculty, subject)
    scheduled(subject, day, time, room)
 
clauses
    teaches(mehta, "Data Structures").
    teaches(sharma, "DBMS").
    teaches(verma, "AI and ML").
    teaches(gupta, "Operating Systems").
 
    scheduled("Data Structures", monday,    "09:00-10:00", "LT-1").
    scheduled("DBMS",            monday,    "10:00-11:00", "LT-2").
    scheduled("AI and ML",       tuesday,   "11:00-12:00", "Lab-3").
    scheduled("Operating Systems", wednesday, "09:00-10:00", "LT-1").
 
goal
    write("Faculty teaching DBMS:"), nl,
    teaches(F, "DBMS"), write(F), nl,
 
    write("Classes scheduled on Monday:"), nl,
    scheduled(Sub, monday, T, R),
    write(Sub, " at ", T, " in ", R), nl,
    fail.
goal
    write("--- End of Timetable Query ---"), nl.
