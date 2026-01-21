balance = 0
while True :
    print("1. Deposit ")
    print("2. Withdraw ")
    print("3. Check Balance ")
    print("4. Exit ")

    choice = input("Enter choice :")
    if choice == "1":
        amount = float(input("Enter amount :"))
        balance += amount 
        print("Amount Deposited")

    elif choice == "2":
        amount = float(input("Enter amount :"))
        if amount <= balance:
            balance -= amount
        else :
            print("Insufficint Balance")

    elif choice == "3":
        print("Current balance :",balance)

    elif choice == "4":
        break
    else:
        print("Invalid choice")                    
