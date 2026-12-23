
# 1. Arithmetic operators
a = 10
b = 5

print("Arithmetic operators:")
print("addition:", a + b)
print("subtraction:", a - b)
print("multiplication:", a * b)
print("division:", a / b)
print("floor division:", a // b)
print("modulus:", a % b)
print("exponent:", a ** b)

# 2. Comparison operators
print("\nComparison operators:")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# 3. Assignment operators
print("\nAssignment operators:")
x = 10
x += 5
print("x += 5:", x)

x -= 3
print("x -= 3:", x)

# 4. Logical operators
print("\nLogical operators:")
print(a > 5 and b < 10)
print(a > 15 or b < 10)
print(not(a > 5))

# 5. Membership operators
print("\nMembership operators:")
fruits = ["apple", "banana", "mango"]
print("apple" in fruits)
print("orange" not in fruits)

# 6. Identity operators
print("\nIdentity operators:")
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is y)
print(x is z)
print(x is not z)
