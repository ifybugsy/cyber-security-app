# Getting students information 

name = input("Enter student name: ")
age = int(input("Enter Age "))
gender = input("Enter gender: ")
student_class = input("Enter Class:" )

# Getting subject scores 

math = int(input("Enter Mathmatics Score: "))
english = int(input("Enter English Score: "))
science = int(input("Enter Computer Studies score: "))
computer = int(input("Enter Computer Studies score: "))

# Calculating total score 

total = math + english + science + computer

# calculating avergae score 

average = total / 4

# checking if the student passed 
passed = average >= 50 

#Determining grade
if average >= 70:
    grade = "Execellent"
elif average >= 50:
    grade = "Good"
else:
    grade = "Fail" 

# Display the result sheet

print("\n======================")
print("         STUDENT RESULT SHEET")
print("=========================")


print("Student Name:", name)
print("Age:", age)
print("Gender:", gender)
print("Class:", student_class)

print("\n---------SCORES--------")
print("Mathmatics:", math)
print("English:", english)
print("Science:", science)
print("Computer:", computer)

print("\n---------RESULT---------")
print("Total Score:", total)
print("Average score:", average)
print("Passed:", passed)
print("Grade:", grade)

print("=========================")
print("Thank You for Using our result App")
print("===========================")

