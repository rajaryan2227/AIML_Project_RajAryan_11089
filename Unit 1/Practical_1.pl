domains
    name, course = symbol
 
predicates
    enrolled(name, course)
    likes(name, name)
 
clauses
    enrolled(rubi, ai).
    enrolled(aman, dbms).
    enrolled(kavita, ai).
    enrolled(suresh, os).
    enrolled(priya, dbms).
 
    likes(ram, sita).
    likes(sita, gita).
    likes(aman, kavita).
 
goal
    write("Students enrolled in AI:"), nl,
    enrolled(X, ai),
    write(X), nl,
    fail.
goal
    write("--- End of Query ---"), nl.
