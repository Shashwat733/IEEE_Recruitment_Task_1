s=input("Enter a paragraph of words: ") # took a string input
s=s.split(" ") # this converts s into a list where each element was separated by a space
while len(s)>100: # we needed paragraphs with less than 100 words
    s=input("That is more than 100 words. Re-enter a paragraph of words: ") # retakes the input
    s=s.split(" ") # split again
palindromes=[] # created an empty list of palindromes
for i in s: # for each loop 
    if i.lower()==i[::-1].lower(): # i[::-1] reverses the given string/list, since Dad has to be considered as a palindrome with the capital D too, we converted it to lowercase
        palindromes.append(i) # if the condition is true, then append (i.e, add it to the list) 
print(f"The palindromes in the given paragraph are: {", ".join(palindromes)}") # this joined elements of the list with a comma and a space as separator
