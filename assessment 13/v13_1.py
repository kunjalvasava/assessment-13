tasks = []
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice =input("Enter your choice :")
    if choice == "1":
        task = input("Enter task :")
        tasks.append(task)
    
    elif choice == "2":
        if not tasks:
            print("No tasks found")
        else :
            for i , t in enumerate(tasks , 1):
                print(i, t)
    
    elif choice == "3":
        num = int(input("Enter task number : "))
        tasks.pop(num - 1)
        print("Task removed") 

    elif choice == "4":
        break
    else:
        print("Invalid choice")           