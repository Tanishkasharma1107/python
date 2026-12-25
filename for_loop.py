# day 8 - python for loop

# program 1: print even number 
print("number from 1 to 10:")
for i in range(1, 11):
    print(i)

# program 2: print even number
print("\neven number from 1 to 20:")
for i in range(2, 21, 2):
    print(i)

# program 3: multiplication table
num = int(input("\nenter a number: "))

print("multiplication table of", num)

for i in range(1,11):
    print(num, "x", i, "=", num * i)

# program 4: sum of number from 1 to 10 
total = 0 

for i in range(1, 11):
    total += i

print("\nsum of number:", total)

# program 5: loop through a string 
name = "python"

print("\nletter in python:")
for letter in name:
    print(letter)
