
3.#Program to perform Arithmetic, Relational, and Logical Operations

# Input two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic Operations
print("\nArithmetic Operations")
print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
print("Modulus =", a % b)

# Relational Operations
print("\nRelational Operations")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

# Logical Operations
print("\nLogical Operations")
print("(a > 0 and b > 0) :", (a > 0 and b > 0))
print("(a > 0 or b > 0)  :", (a > 0 or b > 0))
print("not(a > b)        :", not(a > b))
