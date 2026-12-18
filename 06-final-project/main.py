# Print the menu
print("=== CALCULATOR ===")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("0. Exit")
choice = int(input("Choose an option: "))

# For choices 1–4: read the numbers and calculate the result
x = float(input())
y = float(input())

if choice == 1:
    print(x + y)
elif choice == 2:
    print(x - y)
elif choice == 3:    
    print(x * y)
elif choice == 4: 
    if (y != 0) : 
        print(x / y)
    else :
        print("Division not possible by zero.")
