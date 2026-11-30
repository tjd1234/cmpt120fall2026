# q2_sol.py

"""
Mergesort is a sorting algorithm that works as follows. Suppose the L is an
unsorted list of string. Then mergesort works as follows:

- split L into two equal halves, left and right
- recursively (using mergesort!) sort left and right
- merge the two sorted halves into a single sorted list

Implement mergesort in Python. Use the merge function you implemented in the
previous question.

Test it on a few different files to get a sense of how fast or slow it is. Is it
faster than selection sort?

```
def selection_sort(lst):
    unsorted = lst[:]  # makes a copy of lst
    result = []
    while len(unsorted) > 0:
        smallest = min(unsorted)
        unsorted.remove(smallest)
        result.append(smallest)
    return result
```

"""
#
# Selection sort is provided for reference. While simple, it is not very
# efficient on large lists.
#
def selection_sort(lst):
    unsorted = lst[:]  # makes a copy of lst
    result = []
    while len(unsorted) > 0:
        smallest = min(unsorted)
        unsorted.remove(smallest)
        result.append(smallest)
    return result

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

def mergesort(lst):
    """Returns a copy of lst with its items re-arranged into ascending order.
    Uses mergesort.
    """
    n = len(lst)
    if n < 2:
        return lst[:]  # already sorted, returns a copy
    else:
        mid = n // 2  # // is integer division
        left = lst[:mid]
        right = lst[mid:]
        left_sorted = mergesort(left)    # recursive call
        right_sorted = mergesort(right)  # recursive call
        return merge(left_sorted, right_sorted)

#
# test cases for mergesort
#
# assert expr does nothing if expr is True, but raises an AssertionError if expr
# is False.
#
print("Testing mergesort ...")

assert mergesort([]) == []
assert mergesort([1]) == [1]
assert mergesort([2, 1]) == [1,2]
assert mergesort([1, 2]) == [1, 2]
assert mergesort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]

print("All mergesort tests passed!")


filename = 'unsorted50000.txt'
print(f"Testing mergesort vs selection_sort  on {filename}...")

#
# read the file into two lists (one for selection_sort and one for mergesort)
#
print('Reading file into lists ...')
infile = open(filename, 'r')
lst1 = []
for line in infile:
    lst1.append(line.strip())
infile.close()
lst2 = lst1[:]  # make a copy of lst1

#
# call selection_sort
#
import time
print('\nSorting with selection sort ...')
start = time.time()
selection_sort(lst1)
end = time.time()
ss_seconds = end - start
print(f"selection_sort took {ss_seconds:.2f} seconds.")

#
# call mergesort
#
print('\nSorting with mergesort ...')
start = time.time()
mergesort(lst2)
#lst2.sort()  # replace mergesort with built-in sort to see how fast it is
end = time.time()
ms_seconds = end - start
print(f"mergesort took {ms_seconds:.2f} seconds.")

#
# print the final result of the comparison
#
time_ratio = round(ss_seconds / ms_seconds) 
print(f"\nmergesort was {time_ratio} times faster than selection_sort.")

