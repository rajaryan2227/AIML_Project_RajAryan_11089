% Practical 10: Simulated Annealing (1D maximization)
obj(X, Y) :- Y is -((X - 3) * (X - 3)) + 10.

sa(X, T, BestX) :- T < 0.1, !, BestX = X.
sa(X, T, BestX) :-
    random_between(-1, 1, Step),
    NX is X + Step,
    obj(X, Y), obj(NX, NY),
    Delta is NY - Y,
    random(R),
    ( (Delta > 0 ; R < exp(Delta / T)) -> Next = NX ; Next = X ),
    NT is T * 0.9,
    sa(Next, NT, BestX).
% Query: ?- sa(0, 10.0, Best).