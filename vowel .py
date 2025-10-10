w = input("Enter a word: ")
v = ("aeiou")
y = 0
for i in w:
    if i in v:
        y += 1
print("Number of vowels :", y )
print("these are the vowels :", )