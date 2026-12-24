# file=open("student.txt","w")
# file.write("Hello, chaithu!")
# file.write("How are you?")
# file.write("I am fine.")
# file.close()
# print("File created successfuly)

# import random
# number=random.randint(1,10)
# number2=random.randint(1,10)
# print("random number:",number2)
# print("random number:",number)


# import random
# number=random.randint(1,10)
# a=int(input("Enter a number:"))
# print("random number:",number)
# if a==number:
#     print("chaithuuu")
# else:
#     print("mohanuuuuu")


#// rock paper scissior
# import random
# options=["Rock","Paper","Scissor"]
# computer=random.choice(options)
# user=input("choose rock,paper or scissor:").lower()
# print("computer chose:",computer)
# print("you chose:",user)
# if user==computer:
#     print("its a tie!")
# elif user=="rock" and computer=="scissor":
#     print("you win!")
# elif user=="paper" and computer=="rock":
#     print("you won!")
# else:
#     print("computer win!--") 



# import datetime
# today=datetime.date.today()
# now=datetime.datetime.now()
# print("current date and time:",now)
# print("Today's date:",today)


# import datetime
# today = datetime.date.today()
# now = datetime.datetime.now()
# print("current date and time:", now)
# print("Today's date:", today.strftime("%d-%m-%Y"))



# def calculator():
#     try:
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Addition:", a + b)
#         print("Subtraction:", a - b)
#         print("Multiplication:", a * b)
#         print("Division:", a / b)
#         print("Modulus:", a % b)
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     except ValueError:
#         print("Please enter numbers only")
# calculator()

