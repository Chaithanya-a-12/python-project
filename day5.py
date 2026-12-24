#---------------TUPLES-------------#
# a=input("enter a value:")
# b=int(input("enter your marks:"))
# c=int(input("enter roll no:"))
# print((a,b,c))

#// to store single value in tuple
# a=(10)
# b=(10,)
# print(type(a))
# print(type(b))

#-------------TUPLE INDEXING----------------#
# a=(10,20,30,40,50)
# print(a[0])
# print(a[1])

#-------------TUPLE SLICING----------------#
# a=(10,20,30,40,50)
# print(a[1:4])
# print(a[::2])
# print(a[::-1])
# print(a[-1:-4:-1])

#---------concatenation of tuples----------------#
# a=(10,20,30)
# b=(40,50,60)
# c=a+b
# print(c)


#---------repetition of tuples----------------#
# a=(10,20,30)
# b=a*3
# print(b)


#// to print one by one value in tuple
# cars=("bmw","audi","kia","maruthi")
# for car in cars:
#     print(car)

# -------------search a value in tuple-----------------#
# cars=("bmw","audi","kia","maruthi")
# search="kia"
# if search in cars:
#     print(f"{search} is found")
# else:
#     print(f"{search} is not found ")
#                 (or)
# cars=("bmw","audi","kia","maruthi")
# print("audi" in cars)
# print("innova" in cars)


#------------sets---------------------------#
#// to remove duplicates in sets
# names={"mohan","chaithu","gowda","mohan"}
# print(names)

#to add new numbers to the set
# numbers={10,20,30}
# numbers.add(40)
# print(numbers)

# // to find the type of set------------
# a={}
# b=set()
# print(type(a))
# print(type(b))

#// union in sets
# a={1,2,4,5,6,2}
# b={2,3,4,5,6,8}
# print(a.union(b))
#             (or)
# a={1,2,4,5,6,2}
# b={2,3,4,5,6,8}
# print(a | b)

#//intersection
# a={1,2,4,5,6,2}
# b={2,3,4,5,6,8}
# print(a.intersection(b))
#           (or)
# a={1,2,4,5,6,2}
# b={2,3,4,5,6,8}
# print(a & b)

#--------difference----------------#
# a={1,2,4,5,6,2}
# b={2,3,4,5,6,8}
# print(a-b)
# result=a.difference(b)

#--------------TPO SIR---------------#
# s="PYTHON"
# for i in range(1,len(s)+1):
#     print(s[:i])


#to print prime numbers in pyramid patterns
# n = 50
# p = []
# for i in range(2, n + 1):
#     if all(i % j != 0 for j in range(2, int(i ** 0.5) + 1)):
#         p.append(i)
# r = int(len(p) ** 0.5)     
# w = len(str(p[-1])) + 1    
# k = 0
# for i in range(1, r + 1):
#     print(" " * ((r - i) * w), end="")
#     for j in range(2 * i - 1):
#         print(f"{p[k]:^{w}}", end="")
#         k += 1
#     print()

#-------------DICTIONARY----------------#
# student={
#     "name":"mohan",
#     "age":22,
#     "course":"python",
#     "marks":85
# }
# print(student.get("name"))

#// to print key values,items in dictionary
# student={
#     "name":"mohan",
#     "age":22,
#     "course":"python",
#     "marks":85
# }
# print(student.keys())
# print(student.values())
# print(student.items())
# student = {
#     "name": "mohan",
#     "age": 27,
#     "marks": 90
# }
# for key, value in student.items():
#     print("Key:", key, "| Value:", value, "| Item:", (key, value))
 #            (or)
# student = {
#     "name": "mohan",
#     "age": 27,
#     "marks": 90
# }
# for key, value in student.items():
#     print(key, ":", value)


#dictionary adddingggg
# student = {
#     "name": "mohan",
#     "age": 27,
#     "marks": 90,
#     "course": "python"
# }
# for key, value in student.items():
#     print(key, ":", value)
#//to remove age 
# student = {
#     "name": "mohan",
#     "age": 27,
#     "marks": 90,
#     "course": "python"
# }
# student.pop("age")
# for key, value in student.items():
#     print(key, ":", value)

# to delete all key values
# student = {
#     "name": "mohan",
#     "age": 27,
#     "marks": 90,
#     "course": "python"
# }
# student.clear()
# print(student)

#----------squares using loops using dictionary method------------#
# numbers=[1,2,3,4,5,6]
# squares={num:num*num for num in numbers}
# print(squares)

#to print student one names using dictionary method
# student = {
#     "student1": {
#         "name": "mohan",
#         "age": 20,
#         "marks": 98
#     },
#     "student2": {
#         "name": "chaithu",
#         "age": 19,
#         "marks": 90
#     },
#     "student3": {
#         "name": "gowda",
#         "age": 20,
#         "marks": 92
#     }
# }
#print(student["student1"])

#to print student marks
# student = {
#     "student1": {
#         "name": "mohan",
#         "age": 20,
#         "marks": 98
#     },
#     "student2": {
#         "name": "chaithu",
#         "age": 19,
#         "marks": 90
#     },
#     "student3": {
#         "name": "gowda",
#         "age": 20,
#         "marks": 92
#     }
# }
# for key, value in student.items():
#     print(key, ":", value["marks"])


#to print only one student marks
# student = {
#     "student1": {
#         "name": "mohan",
#         "age": 20,
#         "marks": 98
#     },
#     "student2": {
#         "name": "chaithu",
#         "age": 19,
#         "marks": 90
#     },
#     "student3": {
#         "name": "gowda",
#         "age": 20,
#         "marks": 92
#     }
# }
# for key, value in student.items():
#     print(key, ":", value["marks"])
# print(student[student1"]["marks"])

#to print one student individually
# student = {
#     "student1": {
#         "name": "mohan", 
#         "age": 27, 
#         "marks": 98},
#     "student2": {
#         "name": "chaithu",
#           "age": 19, 
#           "marks": 90},
#     "student3": {
#         "name": "gowda",
#           "age": 20, 
#           "marks": 92}
# }
# sid = input("Enter student id: ").replace(" ", "").lower()
# s = student[sid]
# print(f"{'student id':<20} {sid}")
# print(f"{'    Name':<20} {s['name']}")
# print(f"{'    marks':<20} {s['marks']}")
# print(f"{'    age':<20} {s['age']}")

#to print all student details in column wise
# student = {
#     "student1": {
#         "name": "mohan", 
#         "age": 27, 
#         "marks": 98},
#     "student2": {
#         "name": "chaithu",
#           "age": 19, 
#           "marks": 90},
#     "student3": {
#         "name": "gowda",
#           "age": 20, 
#           "marks": 92}
# }
# for student_id,details in student.items():
#     print("Student ID:",student_id)
#     for key,value in details.items():
#         print(key,":", value)
#     print()


# #to print topper from the students
# student = {
#     "student1": {"name": "mohan", "age": 27, "marks": 98},
#     "student2": {"name": "chaithu", "age": 19, "marks": 90},
#     "student3": {"name": "gowda", "age": 20, "marks": 92}
# }
# topper_id = ""
# highest = -1
# for key, value in student.items():
#     if value["marks"] > highest:
#         highest = value["marks"]
#         topper_id = key
# s = student[topper_id]
# print(f"Topper is: {s['name']}")
# print(f"{'student id':<20} {topper_id}")
# print(f"{'    Name':<20} {s['name']}")
# print(f"{'    marks':<20} {s['marks']}")
# print(f"{'    age':<20} {s['age']}")

