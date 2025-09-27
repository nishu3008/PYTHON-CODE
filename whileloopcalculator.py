while True:
    print("1. Add")
    print("2. Multiply")
    print("3. Subtract")
    print("4. Divide")
    print("5. Exit")

    x = int(input("Enter your choice: "))

    if 1 <= x <= 4:
        a = int(input("Enter first value: "))
        b = int(input("Enter second value: "))

        if x == 1:
            c = a + b
            print("Result:", c)
        elif x == 2:
            c = a * b
            print("Result:", c)
        elif x == 3:
            c = a - b
            print("Result:", c)
        elif x == 4:
            if b != 0:
                c = a / b
                print("Result:", c)
            else:
                print("Error: Division by zero!")
    elif x == 5:
        print("Exiting program...")
        break
    else:
        print("Try again")
