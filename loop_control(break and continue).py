# Day 10 : Loop Control Statements
# Break and Continue in Python

print("================================")
print("       STUDENT MARKS SYSTEM")
print("================================")

students = ["Rahul", "Aman", "Priya",
            "Sneha", "Rohit"]

marks = [85, 90, 35, 95, 78]

print("\nStudent Details:")

for i in range(len(students)):

    if marks[i] < 40:
        print(students[i], "- Failed (Skipped)")
        continue

    print(students[i], "- Passed")
    print("Marks:", marks[i])


print("\n================================")
print("Searching for Student")
print("================================")

search_name = input("Enter student name: ")

for name in students:

    if name == search_name:
        print("Student Found:", name)
        break

else:
    print("Student Not Found!")


print("\n================================")
print("Marks Checking System")
print("================================")

for mark in marks:

    if mark == 95:
        print("Highest marks found!")
        break

    print("Checking marks:", mark)


print("\n================================")
print("Final Result")
print("================================")

total = sum(marks)
average = total / len(marks)

print("Total Students:", len(students))
print("Total Marks:", total)
print("Average Marks:", average)

print("\nProgram Completed Successfully!")