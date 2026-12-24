#---------IF STATEMENT--------#
#//student pass or fail
#  marks=int(input("enter your marks"))
# if(marks>=35):
#    print("student pass")
# else:
#   print("student fail")

#//weather checking
# weather=input("is it raining?")
# if weather=="rainy":
#     print("take umbrella")
# else:
#     print("no need umbrella")    

#//eligible to vote
# age=int(input("enter your age"))
# if(age>=18):
#     print("you are eligible to vote")
# else:
#     print("you are not eligible to vote")

#-------------IF ELSE-----------#
# marks=int(input("enter your marks"))
# if(marks>=35):
#    print("student pass")
# else:
#    print("student fail")

#//to print even or odd
# number=int(input("enter number"))
# if(number%2==0):
#     print("even number")
# else:
#     print("odd number")

#//to print biggest number
# a=30
# b=40
# if(a>b):
#     print("a is smaller")
# else:
#     print("b is greater")

#//to check assword
# password=input("enter yor password:")
# if len(password)>=8:
#     print("it is strong password")
# else:
#     print("it is weak password")

#-----------ELSE IF STATEMENTS--------#
#//to print age
# age=int(input("Enter your age"))
# if age<20:
#     print("child")
# elif age<40:
#     print("teenagers")    
# elif age<70:
#     print("adult")    
# else:
#     print("senior citizens")    

#//to print grades
# marks=int(input("Enter your marks"))
# if marks>90:
#          print("A")
# elif marks>70:
#    print("B")    
# elif marks>40:
#    print("C")    
# else:
#     print("D")    


#//greater than 100 print invalid
# marks = int(input("Enter your marks: "))
# if marks > 100:
#     print("Invalid")
# elif marks >= 90:
#     print("A")
# elif marks >=70:
#     print("B")
# elif marks >=40:
#     print("C")
# else:
#     print("D")

#//to print simple caluclation
# a=int(input("Enter a value"))
# b=int(input("Enter b value"))
# operator=input("enter operator")
# if operator=="+":
#     print("Addition:",a+b)
# elif operator=="-":
#     print("Sub:",a-b)
# elif operator=="*":
#     print("Multi:",a*b)
# elif operator=="/":
#     print("Div:",a/b)
# elif operator=="%":
#     print("Modiv:",a%b)
# else:
#     print("Invalid")


#-----------MATCH CASE STATEMENT--------#
# choice=int(input("Enter your choice"))
# match choice:
#  case 1:
#      print("Chaithu") 
#  case 2:
#      print("Deepu")
#  case 3:
#      print("Reddy")
#  case 4:
#      print("mohan")
#  case _:
#      print("invalid choice")


#//to print menu first then print  choose choice
# print("1.malpuri")
# print("2.rombo chicken")
# print("3.mutton curry")
# print("4.chicken fry")
# choice=int(input("enter your choice"))
# match choice:
#  case 1:
#      print("malpuri")
#      print("order is place by malpuri") 
#  case 2:
#      print("rombo chicken")
#      print("order is placed by rombo chicken")
#  case 3:
#      print("mutton curry")
#      print("order is placed by mutton curry")
#  case 4:
#      print("chicken fry")
#      print("order is placed by chicken curry")
#  case _:
#      print("invalid choice")
#//------------LOOPING STATEMENTS-------------//#
# print("good afternoon")
# print("good afternoon")

#to print tables
# num=int(input("enter the nymber:"))
# for i in range(1,11):
#     print(num,"x",i,"=",num*i)

#to print left angle traingle
# n = int(input("Enter number of rows: "))

# for i in range(1, n + 1):
#      print(" " * (n - i) + "*" * i)


#//to print numbers in traingle form 
# n = int(input("Enter number of rows: "))

# for i in range(1, n + 1):
#     print(" " * (n - i), end="")
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
    

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

#// to print numbers from 1 to 6 pattern
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

# for i in range(1,4):
#     print("* * * *")


# for i in range(1,5):
#  print(" "*(4-i)+"*"*i)

