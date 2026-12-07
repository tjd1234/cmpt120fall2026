# q1_sol.py

"""
a) What does this program print?

```python 
result = 0 
for i in range(10):
    for j in range(5):
        result += 1

print(result)
```

b) What does this program print?

```python
result = 0 
for i in range(2, 6):
    for j in range(4, 8):
        result += 1
        
print(result)
```

c) What does this program print?

```python 
def loops_c(a, b, c, d):
    result = 0 
    for i in range(a, b):
        for j in range(c, d):
            result += 1
    return result 

result1 = loops_c(2, 6, 4, 8) print(result1)

result2 = loops_c(5, 10, 0, 3) print(result2)
```

d) In general, what does loops_c(a, b, c, d) return? Write your answer in terms
   of a, b, c, and d.

"""

def loops_a():
    result = 0
    for i in range(10):
        for j in range(5):
            result += 1
    print(f'loops_a result = {result}')

# loops_a()

def loops_b():
    result = 0
    for i in range(2, 6):
        for j in range(4, 8):
            result += 1
    print(f'loops_b result = {result}')

# loops_b()

def loops_c(a, b, c, d):
    result = 0
    for i in range(a, b):
        for j in range(c, d):
            result += 1
    return result 

def loops_c_test():
    result1 = loops_c(2, 6, 4, 8)
    print(f'loops_c result1 = {result1}')

    result2 = loops_c(5, 10, 0, 3)
    print(f'loops_c result2 = {result2}')

loops_c_test()

#
# In general, loops_c(a, b, c, d) returns (b - a) * (d - c). 
#
