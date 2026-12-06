s = input()
arr = list(s)

count = 0
max_count = 0
max_start = 0

for i in range(len(arr)):
    if arr[i] == '0':
        count += 1

        if count > max_count:
            max_count = count
            max_start = i - count + 2
    else:
        count = 0

if max_count == 0:
    print("ALL LIT")
else:
    print(max_count, max_start)
