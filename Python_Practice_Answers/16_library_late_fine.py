n = int(input())
collected = 0

for _ in range(n):
    name, taken, returned = input().split()
    taken = int(taken)
    returned = int(returned)

    if returned < taken:
        print(name + ": INVALID")
    else:
        days = returned - taken
        fine = 0

        if days > 14:
            first_part = min(days - 14, 7)
            fine += first_part * 2

        if days > 21:
            fine += (days - 21) * 5

        fine = min(fine, 100)
        collected += fine
        print(name + ":", days, "days, fine", fine)

print("Collected:", collected)
