n = int(input())

topper = ""
topper_total = -1

for _ in range(n):
    details = input().split()
    name = details[0]
    marks = list(map(int, details[1:]))

    failed = 0
    failed_index = -1

    for i in range(5):
        if marks[i] < 35:
            failed += 1
            failed_index = i

    result = "FAIL"

    if failed == 0:
        result = "PASS"
    elif failed == 1 and marks[failed_index] >= 30:
        marks[failed_index] = 35
        result = "PASS (Grace)"

    total = sum(marks)
    print(name + ": Total " + str(total) + ", " + result)

    if result != "FAIL" and total > topper_total:
        topper_total = total
        topper = name

if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)
