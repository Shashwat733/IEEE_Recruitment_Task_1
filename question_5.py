import numpy as np  # Importing the numpy library
import matplotlib.pyplot as mptplt  # matplotlib is used to plot graphs

data = np.random.normal(loc=0, size=1000, scale=1)  # making 1000 random numbers from normal distribution
# loc = 0 implies that the mean of all numbers is 0, scale shows how closely packed the numbers are, size is the number of elements

mptplt.scatter(range(0, 1000), data, alpha=0.8, s=10)  # scatter plot: index (x axis) vs random value (y axis), alpha=transparency of points, s=size of point

mptplt.xlabel("Indexes")  # label for x-axis
mptplt.ylabel("Values")  # label for y-axis
mptplt.title("Normal Distribution Scatter Plot of 1000 Random Numbers")  # title of the graph

mptplt.show()  # showing the plot window
