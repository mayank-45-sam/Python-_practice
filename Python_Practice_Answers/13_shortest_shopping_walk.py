street = input().strip()
needed = len(set(street))

counts = {}
left = 0
have = 0
best_length = len(street) + 1
best_start = 0

for right in range(len(street)):
    ch = street[right]
    counts[ch] = counts.get(ch, 0) + 1

    if counts[ch] == 1:
        have += 1

    while have == needed:
        current_length = right - left + 1

        if current_length < best_length:
            best_length = current_length
            best_start = left

        first = street[left]
        counts[first] -= 1
        if counts[first] == 0:
            have -= 1
        left += 1

print(best_length, best_start + 1)
print(street[best_start:best_start + best_length])
