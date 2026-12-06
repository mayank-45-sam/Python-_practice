n = int(input())
inside = {}
collected = 0

for _ in range(n):
    action, car, time = input().split()
    hour, minute = map(int, time.split(":"))
    current_time = hour * 60 + minute

    if action == "IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = current_time
    else:
        if car not in inside:
            print(car, "NOT FOUND")
        else:
            start_time = inside.pop(car)
            stay = current_time - start_time
            hours = (stay + 59) // 60
            fee = 20 + max(0, hours - 1) * 10
            collected += fee
            print(car, "paid", fee, "for", stay, "min")

print("Still inside:", len(inside))
print("Collected:", collected)
