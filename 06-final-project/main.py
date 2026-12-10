choice = ""
while choice != "0":
    print("=== CALCULATOR ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    choice = input("Choose an option: ")

    if choice == "1" or choice == "2" or choice == "3" or choice == "4":
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        else:
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error: division by zero")
    elif choice == "0":
        print("End of program")
    else:
        print("Unknown option")