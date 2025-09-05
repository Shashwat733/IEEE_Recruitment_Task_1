n=int(input("Enter a number: ")) # took an input and explicitly converted it into an integer
for i in range(n+1): # for loop till n+1 as for loop omits the number in the range, range creates a list from 0 to n here
    print(" "*(n-i) + "*"*i) # multiplying a string by an ingeter repeats the string those many times, and n-i because those many are the spaces, and * is repeated i times
