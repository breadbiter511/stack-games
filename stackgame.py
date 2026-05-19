stack = []
while True:
    print("\n--- STACK MENU ---")
    print("1. ADD ITEM(PUSH)")
    print("2. REMOVE ITEM(POP)")
    print("3. SHOW STACK")
    print("4. EXIT")

    choice = int(input("enter your choice : "))
    if choice == 1:
        item = input("which item would you like to add : ")
        stack.append(item)
    elif choice == 2:
        if len(stack)==0:
            print("stack is empty")
        else:
            remove = stack.pop()
            print("the item is removed from the stack")
    elif choice == 3:
        print("the current stack is",stack)
    elif choice == 4:
        print("thanks for using this app")
        break
