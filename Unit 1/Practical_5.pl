domains
    name = symbol
    marks = integer
 
predicates
    student_marks(name, marks)
    grade(name, string)
 
clauses
    student_marks(rubi, 92).
    student_marks(aman, 55).
    student_marks(kavita, 38).
    student_marks(suresh, 75).
    student_marks(priya, 29).
 
    grade(Name, "Topper")  :- student_marks(Name, M), M >= 90.
    grade(Name, "Average") :- student_marks(Name, M), M >= 40, M < 90.
    grade(Name, "Fail")    :- student_marks(Name, M), M < 40.
 
goal
    student_marks(Name, _),
    grade(Name, G),
    write(Name, " -> ", G), nl,
    fail.
goal
    write("--- Analysis Complete ---"), nl.
