choice = ""
while choice != "0":
    # menu, reading the choice and calculations (indented by 4 spaces)
    # Print the menu
    print("=== CALCULATOR ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    
    choice = input("Choose an option: ")    

    # For choices 1–4: read the numbers and calculate the result
    if int(choice) == 1:
        x = float(input("Enter the first number : "))
        y = float(input("Enter the second number : "))
        print(x + y)
    elif int(choice) == 2:
        x = float(input("Enter the first number : "))
        y = float(input("Enter the second number : "))
        print(x - y)
    elif int(choice) == 3:    
        x = float(input("Enter the first number : "))
        y = float(input("Enter the second number : "))
        print(x * y)
    elif int(choice) == 4: 
        x = float(input("Enter the first number : "))
        y = float(input("Enter the second number : "))
        if (y != 0) : 
            print(x / y)
        else :
            print("Division not possible by zero.")    
    elif int(choice) == 0:
        print("Goodbye!")
    else : 
        print("Unknown option")