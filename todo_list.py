tasks=[]
while True:
    print("\n 1.Add Task")
    print("2.View Tasks")
    print("3.Exit")
    choice=input("Enter Chioce:")
    if choice=="1":
        task=input("Enter Task:")
        tasks.append(task)
        print("Task Added!")
    elif choice=="2":
        print("\nTasks:")
        for task in tasks:
            print("-",task)
    elif choice=="3":
        print("Good Bye!")
        break
    else:
        print("Invalid Choice!")
