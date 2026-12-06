# q3_sol.py

"""
Write a program that reads in the name of a text file (that exists in the same
folder as the program), and then reads in a search term from the user. The
program then prints all the lines in the file that contain the search term as a
substring. Each line begins with its line number, e.g. the first line of the
file is line 1, the second line is line 2, etc.

For example, suppose the file poem.txt is this:

```
Roses are red,
Violets are blue,
Sugar is sweet,
And so are you.
```

Sample Run

```
File to search: poem.txt
Search term: are

Lines containing "are":
1: Roses are red,
2: Violets are blue,
4: And so are you.
```
"""

filename = input("File to search: ")
search_term = input("Search term: ")

file = open(filename, "r")
line_number = 1
print(f'\nLines containing "{search_term}":')
for line in file:
    if search_term in line:
        print(f"{line_number}: {line.strip()}")
    line_number += 1
    
file.close()
