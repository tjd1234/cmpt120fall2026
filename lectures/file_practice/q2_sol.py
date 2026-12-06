# q2_sol.py

"""
Write a program that reads in the name of a text file (that exists in the same
folder as the program), and prints the lines of the file to the screen in
reverse order.

For example, suppose the file poem.txt is this:

```
Roses are red,
Violets are blue,
Sugar is sweet,
And so are you.
```

Sample run

```
What is the name of the file? poem.txt

And so are you.
Sugar is sweet,
Violets are blue,
Roses are red,
```
"""

# there are a number of ways to do this; this is one way

filename = input("What is the name of the file? ")
file = open(filename, "r")
all_lines = []
for line in file:
    line = line.strip()  # Remove the newline character at the end of each line
    all_lines.append(line)

all_lines.reverse()

print()
for line in all_lines:
    print(line)
