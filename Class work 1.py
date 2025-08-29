stu_name = input("Enter Students Name:")

course1 = int(input("enter the grade points of the student:"))
course2 = int(input("enter the grade points of the student:"))
course3 = int(input("enter the grade points of the student:"))
course4 = int(input("enter the grade points of the student:"))
course5 = int(input("enter the grade points of the student:"))

total= course1+course2+course3+course4+course5

total = (total/500)*100

print("total", total)
if total <100 and total> 90:
    print ("Grade A")
if total <80 and total> 89:
    print("Grade B")
if total <70 or total <= 79:
    print("Grade C")
if total < 60 or total <= 69:
    print("Grade D")
if total < 0 or total <= 59:
    print("Grade F")