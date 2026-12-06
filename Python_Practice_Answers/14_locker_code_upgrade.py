t = int(input())

for _ in range(t):
    code = input().strip()
    digits = list(code)
    i = len(digits) - 2

    while i >= 0 and digits[i] >= digits[i + 1]:
        i -= 1

    if i < 0:
        print("NO UPGRADE")
    else:
        j = len(digits) - 1

        while digits[j] <= digits[i]:
            j -= 1

        digits[i], digits[j] = digits[j], digits[i]

        left = i + 1
        right = len(digits) - 1

        while left < right:
            digits[left], digits[right] = digits[right], digits[left]
            left += 1
            right -= 1

        new_code = "".join(digits)
        difference = int(new_code) - int(code)
        print(new_code, difference)
