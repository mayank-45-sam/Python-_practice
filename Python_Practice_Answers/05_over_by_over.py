balls = input().split()

total = 0
wickets = 0
over_runs = 0
legal_balls = 0
over_number = 1
deliveries = 0

for ball in balls:
    deliveries += 1

    if ball == "Wd" or ball == "Nb":
        total += 1
        over_runs += 1
    elif ball == "W":
        wickets += 1
        legal_balls += 1
    else:
        runs = int(ball)
        total += runs
        over_runs += runs
        legal_balls += 1

    if legal_balls == 6:
        print("Over", str(over_number) + ":", str(over_runs),
              "runs, Score", str(total) + "/" + str(wickets))
        over_number += 1
        over_runs = 0
        legal_balls = 0
        deliveries = 0

if deliveries > 0:
    print("Over", str(over_number), "(" + str(legal_balls), "balls):",
          str(over_runs), "runs, Score", str(total) + "/" + str(wickets))
