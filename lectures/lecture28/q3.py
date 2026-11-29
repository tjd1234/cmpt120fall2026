# q3.py

"""
A recursive function is a function that calls itself. Interestingly, recursion
is of great important on theoretical computer science since it can form the
basis of all programming (there are even programming languages with no loops!).
However, in practice, recursion is tends to be inefficient compared to using a
loop, and so is rarely the best way to implement a function (mergesort is a
notable exception). 

Write a function called factorial(n) that returns the factorial of n using
recursion.

The factorial of n is defined as n! = n * (n-1) * (n-2) * ... 2 * 1, and 0! = 1.
You may assume that n is a non-negative integer.

For example, 5! = 5 * 4 * 3 * 2 * 1 = 120, and so factorial(5) returns 120.
Notice also that 5! = 5 * 4!. This is the key to implementing factorial
recursively.

A recursive implementation of factorial(n) goes like this:

- If n is 0, return 1 (base case)
- Otherwise, return n * factorial(n-1) (recursive case)

"""
