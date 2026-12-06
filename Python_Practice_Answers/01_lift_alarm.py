cap = int(input())
no = int(input())
lt = list(map(int,input().split()))

lift = 0
inside = 0

for i in lt:
    if lift + i <= cap:
        lift += i
        inside += 1
    else:
        break

waiting = no - inside

if waiting == 0:
    print("ALL IN", lift)
else:
    print(inside, lift, "WAITING", waiting)
