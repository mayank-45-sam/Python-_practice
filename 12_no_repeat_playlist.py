n = int(input())
songs = input().split()

last_seen = {}
left = 0
best_start = 0
best_length = 0

for right in range(n):
    song_key = songs[right].lower()

    if song_key in last_seen and last_seen[song_key] >= left:
        left = last_seen[song_key] + 1

    last_seen[song_key] = right
    current_length = right - left + 1

    if current_length > best_length:
        best_length = current_length
        best_start = left

print(best_length)
print(" ".join(songs[best_start:best_start + best_length]))
