n = int(input())
roll_numbers = list(map(int, input().split()))

present = set()
proxy = 0

for roll in roll_numbers:
    if roll < 1 or roll > n or roll in present:
        proxy += 1
    else:
        present.add(roll)

absent = []

for roll in range(1, n + 1):
    if roll not in present:
        absent.append(str(roll))

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", " ".join(absent))

print("Proxy:", proxy)
