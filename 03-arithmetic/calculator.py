# Read two numbers
x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))
# Print the sum, difference, product and quotient

print("Sum: ", x + y)
print("Difference:", x - y)
print("Product:", x * y)
if (y != 0) : 
    print("Quotient:", x / y)
else :
    print("Division not possible by zero.")
