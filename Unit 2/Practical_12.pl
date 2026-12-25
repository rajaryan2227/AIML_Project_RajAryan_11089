% Practical 12: N-Queens CSP (Backtracking)
n_queens(N, Qs) :-
    numlist(1, N, Range),
    permutation(Range, Qs),
    safe(Qs).

safe([]).
safe([Q|Rest]) :- no_attack(Q, Rest, 1), safe(Rest).

no_attack(_, [], _).
no_attack(Q, [Q1|Rest], D) :-
    abs(Q - Q1) =\= D,
    D1 is D + 1,
    no_attack(Q, Rest, D1).
% Query: ?- n_queens(4, Qs).