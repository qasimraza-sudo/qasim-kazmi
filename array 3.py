playlist = [10, 9.5, 10, 8, 7.5, 5, 10, 10]
n = len(playlist)
r = playlist[0] 
i = 0

while i < n and playlist[i] >= 6:
    rating = playlist[i]
    print(rating)
    i += 1
