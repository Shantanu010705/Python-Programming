# Lists, Tuples, Sets and Dictionaries

# 1. List
numbers = [10, 20, 30, 40, 50]

print("Original list:", numbers)
print("First element:", numbers[0])

numbers.append(60)
print("After append:", numbers)

numbers.remove(30)
print("After removing 30:", numbers)

numbers.sort()
print("Sorted list:", numbers)

# Find maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# 2. Tuple
student = ("Shantanu", 21, "Computer Engineering")

print("Student details:", student)
print("Name:", student[0])
print("Age:", student[1])

# 3. Set
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
print("Difference:", set1.difference(set2))

# 4. Dictionary
student_marks = {
    "Rahul": 85,
    "Amit": 78,
    "Sneha": 92
}

print("Student marks:", student_marks)
print("Rahul marks:", student_marks["Rahul"])

student_marks["Shantanu"] = 88
print("After adding student:", student_marks)

student_marks["Amit"] = 82
print("After updating marks:", student_marks)

# Print all students and marks
for name, marks in student_marks.items():
    print(name, ":", marks)

# Find student with highest marks
topper = max(student_marks, key=lambda name: student_marks[name])

print("Topper:", topper)
print("Highest marks:", student_marks[topper])
