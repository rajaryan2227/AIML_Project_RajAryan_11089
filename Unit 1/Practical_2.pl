domains
    n, f = integer
 
predicates
    sum_two(integer, integer, integer)
    product_two(integer, integer, integer)
    factorial(n, f)
    fibonacci(n, f)
    print_fib_series(integer, integer)
 
clauses
    sum_two(A, B, S) :- S = A + B.
    product_two(A, B, P) :- P = A * B.
 
    factorial(0, 1) :- !.
    factorial(N, F) :-
        N > 0,
        N1 = N - 1,
        factorial(N1, F1),
        F = N * F1.
 
    fibonacci(0, 0) :- !.
    fibonacci(1, 1) :- !.
    fibonacci(N, F) :-
        N > 1,
        N1 = N - 1, N2 = N - 2,
        fibonacci(N1, F1),
        fibonacci(N2, F2),
        F = F1 + F2.
 
    print_fib_series(I, Max) :-
        I <= Max, !,
        fibonacci(I, F),
        write(F, " "),
        I1 = I + 1,
        print_fib_series(I1, Max).
    print_fib_series(_, _).
 
goal
    sum_two(15, 25, S), write("Sum = ", S), nl,
    product_two(6, 7, P), write("Product = ", P), nl,
    factorial(5, F), write("Factorial of 5 = ", F), nl,
    fibonacci(7, Fib), write("7th Fibonacci number = ", Fib), nl,
    write("Fibonacci series (0 to 10): "),
    print_fib_series(0, 10), nl.
