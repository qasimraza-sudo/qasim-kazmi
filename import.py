import re
s1 = "the bodyguard is the best album "
#define the pattern to search for
pattern = r"body"

#use the search( function search for the pattern in the string
result =re.search(pattern,s1)

#check if a match was found
if result:
    print("match found!")
else:
    print("match not found.")