name = input("Enter student name: ")
marks1 = int(input("Enter marks for subject 1: "))
marks2 = int(input("Enter marks for subject 2: "))
marks3 = int(input("Enter marks for subject 3: "))
total = marks1 + marks2 + marks3
average = total / 3
if average >= 90:
    grade = "Excellent"
elif average >= 75:
    grade = "Good"
elif average >= 60:
    grade = "Average"
elif average >= 40:
    grade = "Below Average"
else:
    grade = "Poor"
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)

