t = int(input())

for _ in range(t):
    reading = int(input())
    distance = 1

    while True:
        next_value = (reading + distance) % 1000000
        number = str(next_value).zfill(6)

        left = 0
        right = 5
        is_palindrome = True

        while left < right:
            if number[left] != number[right]:
                is_palindrome = False
                break
            left += 1
            right -= 1

        if is_palindrome:
            print(number, distance)
            break

        distance += 1
