#Students Grade Calculator according to marks
marks1 = float(input("Enter the marks of subject 1:"))
marks2 = float(input("Enter the marks of subject 2:"))
marks3 = float(input("Enter the marks of subject 3:"))
marks4 = float(input("Enter the marks of subject 4:"))
marks5 = float(input("Enter the marks of subject 5:"))

average = (marks1 + marks2 + marks3 + marks4 + marks5)/5
print("Average Marks =", average)
if average >= 90:
    grade = "A+"
elif average >= 80 and average <= 90:
    grade = "A"
elif average >= 70 and average <= 80:
    grade = "B"
elif average >= 60 and average <= 70:
    grade = "C"
elif average >= 50 and average <= 60:
    grade = "D"
else:
    grade = "F"

print("Grade =",grade)

