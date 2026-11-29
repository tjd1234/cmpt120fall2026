# q3_sol.py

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

def factorial(n):
    """Returns the factorial of n using recursion.
    n must be a non-negative integer.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

#
# test cases for factorial
#
print("Testing factorial ...")

assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(2) == 1 * 2
assert factorial(3) == 1 * 2 * 3
assert factorial(4) == 1 * 2 * 3 * 4
assert factorial(5) == 1 * 2 * 3 * 4 * 5
assert factorial(10) == 1 * 2 * 3 * 4 * 5 * 6 * 7 * 8 * 9 * 10

print("All factorial tests passed!")

print()
n = 52
cards = factorial(n)
print(f"There are {cards} ways to arrange a deck of {n} cards.")
