domains
    list_int = integer*
 
predicates
    my_append(list_int, list_int, list_int)
    my_reverse(list_int, list_int)
    my_member(integer, list_int)
    my_length(list_int, integer)
 
clauses
    my_append([], L, L).
    my_append([H | T], L2, [H | R]) :- my_append(T, L2, R).
 
    my_reverse([], []).
    my_reverse([H | T], R) :-
        my_reverse(T, RT),
        my_append(RT, [H], R).
 
    my_member(X, [X | _]) :- !.
    my_member(X, [_ | T]) :- my_member(X, T).
 
    my_length([], 0).
    my_length([_ | T], N) :-
        my_length(T, N1),
        N = N1 + 1.
 
goal
    my_append([1, 2, 3], [4, 5, 6], L1),
    write("Appended list = ", L1), nl,
 
    my_reverse([1, 2, 3, 4, 5], L2),
    write("Reversed list = ", L2), nl,
 
    ( my_member(3, [1, 2, 3, 4, 5])
      -> write("3 is a member of the list")
      ;  write("3 is not a member of the list")
    ), nl,
 
    my_length([10, 20, 30, 40], N),
    write("Length of list = ", N), nl.
