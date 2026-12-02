


n=4



for i in range(n, 0, -1):

  print(" " * (n - i) + "*" * (2 * i - 1))

for i in range(2, n + 1):

  print(" " * (n - i) + "*" * (2 * i - 1))

#Fist loop(descending): rows 7 to 1 , second loop(growing): rows: 3 to 7
#print:put the spaces before the stars, then print the stars, then print a new line
#print-> the "+" put the stars and the spaces in the same line


