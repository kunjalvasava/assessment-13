cart = {}

while True:
    print("\n1. Add Item")
    print("2. View Cart")
    print("3. Remove Item")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Item name: ")
        price = int(input("Price: "))
        cart[item] = price
        print("Item added")

    elif choice == "2":
        total = 0
        for item, price in cart.items():
            print(item, ":", price)
            total += price
        print("Total =", total)

    elif choice == "3":
        item = input("Enter item name: ")
        cart.pop(item)
        print("Item removed")

    elif choice == "4":
        break
    else:
        print("Invalid choice")