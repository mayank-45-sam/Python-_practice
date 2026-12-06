rows, seats = map(int, input().split())
n = int(input())

hall = []

for _ in range(rows):
    hall.append(["."] * seats)

for _ in range(n):
    command = input().split()

    if command[0] == "BOOK":
        row_name = command[1]
        start = int(command[2])
        count = int(command[3])
        row_index = ord(row_name) - ord("A")

        if row_index < 0 or row_index >= rows or start < 1 or start + count - 1 > seats:
            print("FAILED")
        else:
            free = True

            for j in range(start - 1, start - 1 + count):
                if hall[row_index][j] == "X":
                    free = False
                    break

            if not free:
                print("FAILED")
            else:
                for j in range(start - 1, start - 1 + count):
                    hall[row_index][j] = "X"

                print("BOOKED", row_name + str(start), "to",
                      row_name + str(start + count - 1))

    else:
        count = int(command[1])
        booked = False

        for i in range(rows):
            for start in range(seats - count + 1):
                free = True

                for j in range(start, start + count):
                    if hall[i][j] == "X":
                        free = False
                        break

                if free:
                    for j in range(start, start + count):
                        hall[i][j] = "X"

                    row_name = chr(ord("A") + i)
                    print("BEST", row_name + str(start + 1), "to",
                          row_name + str(start + count))
                    booked = True
                    break

            if booked:
                break

        if not booked:
            print("HOUSEFULL")

for i in range(rows):
    print(chr(ord("A") + i), "".join(hall[i]))
