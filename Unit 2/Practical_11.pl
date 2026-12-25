% Practical 11: Map Coloring CSP (Backtracking)
color(red). color(green). color(blue).

solve(A, B, C, D) :-
    color(A), color(B), color(C), color(D),
    A \= B, A \= C, B \= C, B \= D, C \= D.
% Query: ?- solve(A, B, C, D).