message = input().lower()

letters = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
key_table = {}

for i in range(len(letters)):
    key = str(i + 2)
    for j in range(len(letters[i])):
        key_table[letters[i][j]] = key * (j + 1)

presses = []
total_time = 0
previous_key = ""

for ch in message:
    if ch == " ":
        code = "0"
        current_key = "0"
    else:
        code = key_table[ch]
        current_key = code[0]

    presses.append(code)
    total_time += len(code)

    if ch != " " and current_key == previous_key and previous_key != "":
        total_time += 2

    if ch == " ":
        previous_key = ""
    else:
        previous_key = current_key

print(" ".join(presses))
print(total_time)
