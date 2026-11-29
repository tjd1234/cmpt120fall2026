# q1.py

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
