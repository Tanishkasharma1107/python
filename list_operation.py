
# Python List Operations

numbers = []

print("===== LIST OPERATIONS =====")

for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("\nYour List:", numbers)

print("Sum:", sum(numbers))
print("Maximum Number:", max(numbers))
print("Minimum Number:", min(numbers))
print("Average:", sum(numbers) / len(numbers))

print("\nThank you!")
