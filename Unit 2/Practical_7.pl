% Practical 7: Greedy Best-First Search (uses heuristic h)
edge(a, b). edge(a, c). edge(b, d). edge(c, e). edge(d, f). edge(e, f).
h(a, 5). h(b, 3). h(c, 4). h(d, 2). h(e, 1). h(f, 0).

gbfs([[_, [Goal|Path]]|_], Goal, Result) :- reverse([Goal|Path], Result).
gbfs([[_, [Node|Path]]|Rest], Goal, Result) :-
    findall([H, [Next,Node|Path]], (edge(Node, Next), \+ member(Next, [Node|Path]), h(Next, H)), Kids),
    append(Rest, Kids, All),
    sort(All, Sorted),
    gbfs(Sorted, Goal, Result).

search(S, G, P) :- h(S, H), gbfs([[H, [S]]], G, P).
% Query: ?- search(a, f, P).