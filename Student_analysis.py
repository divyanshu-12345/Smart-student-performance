
# Student Performance Analysis Project

print("===== STUDENT PERFORMANCE ANALYSIS =====")

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

maths = int(input("Enter Maths Marks: "))
english = int(input("Enter English Marks: "))
computer = int(input("Enter Computer Marks: "))

total = maths + english + computer
percentage = total / 3

print("\n----- STUDENT REPORT -----")
print("Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
