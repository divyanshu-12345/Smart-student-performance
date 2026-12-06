
print("===== STUDENT PERFORMANCE ANALYSIS =====")

students = int(input("Enter number of students: "))

for i in range(students):

    print("\nStudent", i + 1)

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")

    maths = int(input("Enter Maths Marks: "))
    english = int(input("Enter English Marks: "))
    computer = int(input("Enter Computer Marks: "))

    total = maths + english + computer
    percentage = total / 3

    print("\n----- STUDENT REPORT -----")
    print("Name:", name)
    print("Roll Number:", roll)
    print("Total Marks:", total)
    print("Percentage:", percentage)

    if percentage >= 80:
        print("Grade: A")
    elif percentage >= 60:
        print("Grade: B")
    elif percentage >= 40:
        print("Grade: C")
    else:
        print("Grade: Fail")

print("\nAnalysis Completed!")
