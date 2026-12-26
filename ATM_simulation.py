
balance = 500

while True:
    print("\n===== ATM MACHINE =====")
    print("1. check balance")
    print("2. deposit money")
    print("3. withdraw money")
    print("4. exit")

    choice = input("enter your choice: ")

    if choice == "1":
        print("your balance is:", balance)

    elif choice == "2":
        amount = float(input("enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("money deposited successfully!")
            print("updated balance:", balance)
        else:
            print("enter a valid amount!")

    elif choice == "3":
        amount = float(input("enter withdrawal amount: "))

        if amount <= 0:
            print("enter a valid amount!")
        elif amount <= balance:
            balance -= amount
            print("please collect your money.")
            print("remaining balance:", balance)
        else:
            print("insufficient balance!")

    elif choice == "4":
        print("thankyou for using our atm!")
        break

    else:
        print("invalid choice! try again.")
