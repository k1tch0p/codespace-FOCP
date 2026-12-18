# Read two numbers
x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))
# Print the sum, difference, product and quotient

if (y != 0) : 
    print("Quotient:", x / y)
else :
    print("Division not possible by 0.")
print("Sum: ", x + y)
print("Difference:", x - y)
print("Product:", x * y)
