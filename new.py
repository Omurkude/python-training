import csv 
# f = open("employee.csv" ,'a')
# a = csv.writer(f)
# a.writerow(["Emp_id " , "EMP NAME" ,"EMP AGE"])
# empid = int(input("enter your id"))
# empname = input("enter your name")
# empage = input("enter your name")
# a.writerow([empid ,empname,empage])
# print("file has been created")


import csv


studId = input("Enter Student ID: ")
studName = input("Enter Student Name: ")
phy = int(input("Enter Physics Marks: "))
chem = int(input("Enter Chemistry Marks: "))
math = int(input("Enter Maths Marks: "))


total = phy + chem + math
percentage = total / 3


if phy >= 40 and chem >= 40 and math >= 40:
    result = "Pass"
else:
    result = "Fail"


with open("student.csv", "a", newline="") as file:
    writer = csv.writer(file)

    
    writer.writerow(["studId", "studName", "phy", "chem", "math", "Total", "Percentage", "Result"])

    
    writer.writerow([studId, studName, phy, chem, math, total, percentage, result])
with open("student.csv", "r") as file:
    reader = csv.reader(file)
    print("\nStudent Records:\n")
    for row in reader:
        print(row)