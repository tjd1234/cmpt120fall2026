# q2.py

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
