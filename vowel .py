word = input("Enter the word: ").lower()

vowel = 0
consonants = 0
vowel_count = {"a":0, "e":0, "i":0, "o":0, "u":0}

for ch in word:
    if ch in "aeiou":
        vowel += 1
        vowel_count[ch] += 1
        print(ch, "→ it is a vowel")
    elif ch in "bcdfghjklmnpqrstvwxyz":
        consonants += 1
        print(ch, "→ it is a consonant")

print("Total vowels:", vowel)
print("Total consonants:", consonants)

for v, count in vowel_count.items():
    if count > 0:
        print(v, "=", count)

