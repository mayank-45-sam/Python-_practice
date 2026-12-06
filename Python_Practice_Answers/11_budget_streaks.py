n, budget = map(int, input().split())
spending = list(map(int, input().split()))

prefix_count = {0: 1}
prefix_first = {0: 0}
prefix_sum = 0
streak_count = 0
longest = 0

for i in range(n):
    prefix_sum += spending[i]
    needed = prefix_sum - budget

    if needed in prefix_count:
        streak_count += prefix_count[needed]
        length = i + 1 - prefix_first[needed]
        if length > longest:
            longest = length

    if prefix_sum not in prefix_count:
        prefix_count[prefix_sum] = 0
        prefix_first[prefix_sum] = i + 1

    prefix_count[prefix_sum] += 1

if streak_count == 0:
    print("NO STREAK")
else:
    print(streak_count, longest)
