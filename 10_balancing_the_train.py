n = int(input())
coaches = list(map(int, input().split()))

total_people = sum(coaches)

if total_people % n != 0:
    print(-1)
else:
    target = total_people // n
    balance = 0
    moves = 0

    for people in coaches[:-1]:
        balance += people - target
        moves += abs(balance)

    print(moves)
