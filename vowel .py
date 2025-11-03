w = input("Enter a word: ").lower()

vowels = 0
consonants = 0

for i in w:
    if i in "aeiou":
        vowels += 1
        print(i, "is a vowel")
    elif i in "bcdfghjklmnpqrstvwxyz":
        consonants += 1
        print(i, "is a consonant")

print("Total vowels:", vowels)
print("Total consonants:", consonants)
