#---------------------FUNCTIONS---------------------#
# def welcome():
#     print("Welcome to the program!")
#     print("This program demonstrates various functionalities.")
# welcome()    

#----ADDITION OF TWO NUMBERS USING FUNCTION----#
# def math():
#     a=20
#     b=30
#     print("addition:",a+b)
#     print("subtraction:",a-b)
#     print("multiplication:",a*b)
# math()

#----------to print even or odd using functions-------#
# def check_number():
#     numbers=int(input("Enter the value"))
#     if numbers%2==0:
#             print("is even")
#     else:
#             print("is odd")
# check_number()                


# def greet():
#  print("good morning",name)
# greet("mohan")
# greet("chaithu")
# greet("Deepu")
# greet()

#to print square 
# def square(num):
#     return num*num
# result=square(5)
# print(result)
# print(result+10)
# print(result+2)


#-------DEFAULT ARGUMENT--------------#
# def greet(name="student"):
#     print("hello",name)
# greet()
# greet("mohan")
# greet("chaithu")

#-----------TPO SIR------------#
# for i in range(1,6):
#     spaces="   " * (5-i)
#     a_row="A  "*(2*i-1)
#     print(spaces+a_row)
# for i in range(3):
#     print("      A           A")
# print("A  A  A  A  A  A  A  A  A")

#----------KEYWORDS ARGUMENT---------------#
# def student(name,age,marks):
#     print("name:",name)
#     print("age:",age)
#     print("marks:",marks)
# student(marks=90,name="mohan",age=27)
# student(marks=98,name="chaithu",age=20)    

#------------
# def add(a,b):
#     print(a+b)
# add(19,20)

#// using args
# def add(*number):
#     print(number)
# add(19,20,30)

# to print index values
# def add(*number):
#     for index,value in enumerate(number,start=1):
#         print(f"index{index}={value}")
# add(19,20,30)
#            (or)
# def add(*number):
#        print(number[0])
#        print(number[2])
# add(19,20,30)

#-------------using for loop to print index values
# def add(*number):
#     for i in range(len(number)):
#         print(i, number[i])
# add(19, 20, 30)


#to print average marks
# def average(*numbers):
#     total = 0
#     for n in numbers:
#         total = total + n
#     return total/len(numbers)
# print(average(80, 90, 95, 86, 76))

#-------KWARG----------------#
# def student(**kwargs):
#     print(kwargs)
# student(name="mohan", age=27, marks=90, course="python",city="bengaluru")

#------using key values using loop
# def student(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)
# student(name="mohan", age=27, marks=90, course="python", city="bengaluru")
#             (or)
# def student(**kwargs):
#     print("name:",kwargs["name"])
#     print("age:",kwargs["age"])
#     print("city:",kwargs["city"])
# student(name="mohan", age=27, city="bengaluru")

#to print bill using key values
# def bill(**items):
#     total = 0
#     print("Bill")
#     for item, price in items.items():
#         print(item, ":", price)
#         total = total + price
#     print("Total Bill:", total)
# bill(laptop=120, mouse=50, keyboard=180)

# to print a pattern for starting letter of my name.
# for i in range(1):
#     print(" c c c c")
# for i in range(3):
#     print("c")
# print(" c c c c")

#-------------LAMBDA FUNCTION------------------#
# // to print square number
# square=lambda num:num*num
# print(square(5))

#------------add of numbers------------#
# add=lambda a,b:a+b
# print(add(5,10))

#------------even lambda function-----------#
# check=lambda num:"Even" if num % 2==0 else "odd"
# print(check(79))

#-------------largest number---------------#
# check=lambda num:"largest" if num>10 else "Smallest"
# print(check(50))
#                 (or)
# largest=lambda a,b:a if a>b else b
# print(largest(10,20))


#to add by using lambda and map
# number=[10,20,30,40,50]
# result=map(lambda num:num+5,number)
# print(list(result))


#------BUILT IN FUNCTIONS-----------#
#----------------upper case--------------#
# names=["mohan","chaithu","deepu","gowda","chinni"]
# def uppercase(name):
#     return name.upper()
# result=map(uppercase,names)
# print(list(result))

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                

