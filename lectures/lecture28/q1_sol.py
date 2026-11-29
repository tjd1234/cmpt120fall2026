# q1_sol.py

"""
Suppose you have two sorted lists, A and B. They are both in ascending sorted
order. Write a function called merge(A, B) that returns a new list with all the
items from A and B in ascending sorted order. You may assume that A and B are
both sorted in ascending order.

For example, if A = [1, 3, 5] and B = [2, 4, 6], then merge(A, B) should return
[1, 2, 3, 4, 5, 6].

Test your function on a few different lists to make sure it works correctly.

Here is the merge algorithm:

- create an empty list called result

- create two variables, a_loc and b_loc, both initialized to 0. These will keep
  track of the current index in A and B, respectively.

- repeat the following until both A and B are exhausted:

  - if A is exhausted, append the next item from B to result and increment b_loc

  - else if B is exhausted, append the next item from A to result and increment
    a_loc

  - else if the next item in A is less than the next item in B, append the next
    item from A to result and increment a_loc

  - else, append the next item from B to result and increment b_loc

- return result
"""

def merge(A, B):
    """Combines A and B into a new sorted list.
    A and B must both be in ascending sorted order.
    """
    result = []
    m = len(A)
    a_loc = 0  # index for A
    n = len(B)
    b_loc = 0  # index for B
    for i in range(m + n):
        if a_loc == m:  # A is exhausted
            result.append(B[b_loc])
            b_loc += 1
        elif b_loc == n:  # B is exhausted
            result.append(A[a_loc])
            a_loc += 1
        elif A[a_loc] < B[b_loc]:
            result.append(A[a_loc])
            a_loc += 1
        else:
            result.append(B[b_loc])
            b_loc += 1
    return result

#
# Python has a merge function in the heapq module that is quite efficient.
#
#import heapq  # for merge
#
# def merge(A, B):
#     """Combines A and B into a new sorted list.
#     A and B must both be in ascending sorted order.
#     """
#     return list(heapq.merge(A, B))   


#
# test cases for merge
#
# assert expr does nothing if expr is True, but raises an AssertionError if expr
# is False.
#
print("Testing merge ...")

assert merge([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge([], []) == []
assert merge([4], [1]) == [1, 4]
assert merge([1, 2, 3], []) == [1, 2, 3]
assert merge([], [4, 5]) == [4, 5]
assert merge([1, 3, 5], [2, 4, 6, 7, 8]) == [1, 2, 3, 4, 5, 6, 7, 8]

print("All merge tests passed!")
