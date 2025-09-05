cutoffs = [
    ("Pilani", "CS", 327), ("Pilani", "Chemical", 247), ("Pilani", "Eco", 271), ("Pilani", "Bio", 236),
         ("Goa", "CS", 301), ("Goa", "Chemical", 239), ("Goa", "Eco", 263), ("Goa", "Bio", 234),
         ("Hyderabad", "CS", 298), ("Hyderabad", "Chemical", 238), ("Hyderabad", "Eco", 261), ("Hyderabad", "Bio", 234)
    ] # created the initial dict
formatted={"Pilani": {}, "Goa": {}, "Hyderabad": {}} # created the required dict, and predefined Pilani, Goa and Hyderabad as the keys
for i in cutoffs: # for loop
    formatted[i[0]][i[1]]=i[2] # formatted[i[0]] returns formatted["Pilani"] etc, the value for the keys is another dict.
    # now formatted[i[0]][i[1] does formatted["Pilani"]["Chemical"], which means chemical is the key for the empty dict inside
    # so for formatted["Pilani"]["Chemical"] = 31 will make the value of the Pilani key in formatted have the value {"Chemical": 31}, and so on
print(formatted)
