balance = 1000

while True:
    print("1. deposit")
    print("2. withdraw")
    print("3. exit")

    choice = int(input(" Enter choice: "))

    if choice == "1":
        amount = int(input("Amaount: "))
        balance += amount
    elif choice == "2":
        amount = int(input("Amount: "))
        if amount <= balance:
            balance -= amount
        else:
            print("Insufficient balance")
    elif choice == "3":
        break
    else:
        print("Invalid choice")

    print("Blanace: ", balance)
