# q1_sol.py

"""
Write a program that asks a user for the names of two different text files. You
can assume the file names are always valid names of text files that exist in the
same directory as your program.

Have you program print the name of the file with more lines. If they have the same
number of lines, print "Same number of lines".

For example, suppose the file poem.txt is this:

```
Roses are red,
Violets are blue,
Sugar is sweet,
And so are you.
```

The file story.txt is this:

```
For sale: Hamster ball.
Never used.
```

And the file nash.txt is this:

```
candy is dandy
but liquor is quicker
```

Then a sample run of your program could look like this:

```
What is the name of the first file? poem.txt
What is the name of the second file? story.txt

story.txt has more lines than poem.txt.
```

Another example:

```
What is the name of the first file? nash.txt
What is the name of the second file? story.txt

nash.txt and story.txt have the same number of lines.
```
"""

filename1 = input("What is the name of the first file? ")
filename2 = input("What is the name of the second file? ")

file1 = open(filename1, "r")
line_count1 = 0
for line in file1:
    line_count1 += 1

file2 = open(filename2, "r")
line_count2 = 0
for line in file2:
    line_count2 += 1

print()
if line_count1 < line_count2:
    print(f"{filename2} has more lines than {filename1}.")
elif line_count1 > line_count2:
    print(f"{filename1} has more lines than {filename2}.")
else:
    print(f"{filename1} and {filename2} have the same number of lines.")
