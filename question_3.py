import numpy as np # importing the numpy library
matrix = np.random.randint(1, 101, (5, 5)) # Creating a 5x5 matrix filled with random integers between 1 and 100, 1 inclusive, 101 exclusive
mean_val = matrix.mean() # Calculates the average value of all elements 
normalized = (matrix - matrix.min()) / (matrix.max() - matrix.min())
flattened = matrix.flatten() # Flattens the 5x5 matrix into a 1D array of 25 elements
_sorted = np.sort(flattened) # Sorting the flattened array in ascending order
print(f"The original matrix:\n{matrix}") # Prints the original 5x5 matrix
print(f"The maximum value: {matrix.max()}") # Prints the maximum value in the matrix
print(f"Minimum Value: {matrix.min()}") # Prints the minimum value in the matrix
print(f"Mean Value: {round(mean_val, 2)}\n") # Prints the mean value rounded to 2 decimal places
print(normalized)
print("Normalized Matrix (range: 0-1):") # Prints the normalized matrix
print(np.round(normalized, 4)) # rounds all the numbers up to 4 digits
print("\nFlattened and sorted 1D array:") # Prints the flattened 1D which we sorted
print(_sorted)

