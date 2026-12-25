% Practical 9: Hill Climbing for f(x) = -(x - 3)^2 + 10
obj(X, Y) :- Y is -((X - 3) * (X - 3)) + 10.

hill_climb(X, BestX, BestY) :-
    obj(X, Y),
    X1 is X + 1, obj(X1, Y1),
    X2 is X - 1, obj(X2, Y2),
    ( Y1 > Y, Y1 >= Y2 -> hill_climb(X1, BestX, BestY)
    ; Y2 > Y -> hill_climb(X2, BestX, BestY)
    ; BestX = X, BestY = Y ).
% Query: ?- hill_climb(0, X, Y).