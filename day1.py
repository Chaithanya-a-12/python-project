#student details and marks calculation
name = input("Enter your name: ")
age = int(input("Enter age: "))
m1 = int(input("Enter subject 1 marks: "))
m2 = int(input("Enter subject 2 marks: "))
m3 = int(input("Enter subject 3 marks: "))
total = m1 + m2 + m3
average = total / 3
print("----------------")
print("Student name:", name)
print("Age:", age)
print("Total marks:", total)
print("Average:", average)
if average >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
