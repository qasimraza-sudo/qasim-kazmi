n = 6/2
print(n)

print(type(n))

type(False)
print(int(True))

print(type ("hello" == "world"))

d = "1001"
print(int(d))
print(type(int(d)))


playlist = [10, 9.5, 10, 8, 7.5, 5, 10, 10]
j = len(playlist)
p = 0

while p < j:
    rating = playlist[p]
    if rating < 6:
        break
    print(rating)
    p += 1
print("End of the ratings")
sum = 0
for r in playlist:
    sum = sum + r
print("Total ratings:", sum)
average = sum / len(playlist)
print("Average rating:", average)
count = 0
for r in playlist:
    if r >= average:
        count += 1
print("Number of ratings above or equal to average:", count)
pr