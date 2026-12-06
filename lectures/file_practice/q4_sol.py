# q4_sol.py

"""
Suppose the file prices.txt is a text file where each line contains a price in
dollars and cents, e.g. "$1.99". You can assume the file has at least one line,
and that each line is a valid price in the format "$dollars.cents".

Write a program that prints the average of all the prices in the file. 

Recall that the average of n numbers is the sum of the numbers divided by n.

For example, suppose the file prices.txt is this:

```
$1.99
$2.50
$3.75
$2.00
```

The program does not ask for any input, it just reads prices.txt and prints the
average of the prices in the file:

```
The average price is: $2.56
```
"""

price_file = open("prices.txt", "r")
total = 0.0
count = 0
for line in price_file:
    line = line.strip() # remove the newline character at the end of the line
    num = line[1:]      # remove the dollar sign
    price = float(num)  # convert to float
    total += price
    count += 1

infile.close()

average = total / count
print(f"The average price is: ${average:.2f}")
