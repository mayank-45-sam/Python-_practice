players = int(input())
n = int(input())
words = input().split()

used = set()
previous = ""
longest = ""
lost = False

for turn in range(n):
    word = words[turn]
    current = word.lower()
    reason = ""

    if len(current) < 3:
        reason = "TOO SHORT"
    elif turn > 0 and current[0] != previous[-1]:
        reason = "WRONG START"
    elif current in used:
        reason = "REPEATED"

    if reason != "":
        player = (turn % players) + 1
        print("Player", player, "loses at turn", str(turn + 1) + ":", reason)
        lost = True
        break

    used.add(current)
    previous = current

    if len(word) > len(longest):
        longest = word

if not lost:
    print("No one lost. Longest word:", longest)
