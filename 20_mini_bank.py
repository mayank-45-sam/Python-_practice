n = int(input())
accounts = {}

for _ in range(n):
    command = input().split()
    action = command[0]

    if action == "OPEN":
        name = command[1]
        amount = int(command[2])

        if name in accounts or amount < 500:
            print(name, "CANNOT OPEN")
        else:
            accounts[name] = amount
            print(name, "OPENED", amount)

    elif action == "DEPOSIT":
        name = command[1]
        amount = int(command[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        else:
            accounts[name] += amount
            print(name, "BALANCE", accounts[name])

    elif action == "WITHDRAW":
        name = command[1]
        amount = int(command[2])

        if name not in accounts:
            print(name, "NO ACCOUNT")
        elif accounts[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            accounts[name] -= amount
            print(name, "BALANCE", accounts[name])

    elif action == "TRANSFER":
        sender = command[1]
        receiver = command[2]
        amount = int(command[3])

        if sender not in accounts:
            print(sender, "NO ACCOUNT")
        elif receiver not in accounts:
            print(receiver, "NO ACCOUNT")
        elif accounts[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            accounts[sender] -= amount
            accounts[receiver] += amount
            print(sender, "SENT", amount, "TO", receiver)

for name in sorted(accounts):
    print(name, accounts[name])
