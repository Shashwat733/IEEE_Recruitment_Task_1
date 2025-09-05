import numpy as np  # Importing the numpy library
a = np.random.randint(1, 101, (5, 5))  # Creating a 5x5 matrix filled with random numbers between 1 and 100
print("The original 5x5 matrix is:")
print(a)  # Show the matrix
print()
middle_3x3 = a[1:4, 1:4]  # Grabbing the 3x3 part of the bigger matrix
row_one = middle_3x3[0, :]  # Taking the first row of that 3x3 piece
col_last = middle_3x3[:, -1]  # Taking the last column of that 3x3 piece
res = np.dot(row_one, col_last)  # Multiply row_one and col_last using dot product
show = ""  # Building a string to show the dot product calculation step by step
for i, j in zip(row_one, col_last):  # Pairing each element of the row with the matching element of the column
    show += f"{i}*{j} + "  # Add it in "a*b + " format so it looks like the math we do by hand
show = show.split("+")  # Splitting it into a list so we can remove the last empty space
del show[-1]  # Get rid of that extra empty element from the string which is created in the end -> -1 accessed the last element
print("The middle 3x3 matrix is:")
print(middle_3x3)  # Showing the 3x3 matrix
print()
print("The first row of the 3x3 matrix is:", row_one)  # Prints the first row
print("The last column of the 3x3 matrix is:", col_last)  # Prints the last column
print(f"The dot product is: {' + '.join(show)} = ", res)  # Prints the whole dot product like "a*b + c*d + e*f = result"
