% Practical 8: A* Search (f = g + h)
edge(a, b, 2). edge(a, c, 4). edge(b, d, 3). edge(c, d, 1). edge(d, f, 2).
h(a, 6). h(b, 4). h(c, 2). h(d, 2). h(f, 0).

astar([[_, _, [Goal|Path]]|_], Goal, Result) :- reverse([Goal|Path], Result).
astar([[_, G, [Node|Path]]|Rest], Goal, Result) :-
    findall([F, G1, [Next,Node|Path]],
        (edge(Node, Next, C), \+ member(Next, [Node|Path]),
         G1 is G + C, h(Next, H), F is G1 + H), Kids),
    append(Rest, Kids, All),
    sort(All, Sorted),
    astar(Sorted, Goal, Result).

solve(S, G, P) :- h(S, H), astar([[H, 0, [S]]], G, P).
% Query: ?- solve(a, f, P).