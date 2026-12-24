#//to wite a pattern for pyramid
# for i in range(1,6):
#     for j in range(1,6-i+1):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print()


#to print pattern
# for i in range(1,6):
#   for j in range(1,5-1+i):
#       print(" ",end=" ")
#   for j in range(1,i+1):
#       print(j,end=" ")
#   for j in range(i-1,0,-1):
#       print(j,end=" ")
#   print()


#-------------WHILE LOOP-----------#
#//print name for n times
# i=1
# while i<=5:
#     print("hii mohan G")
#     i+=1


#//to print prime number
# i=1
# while i<=20:
#     print(i)
#     i+=2


#------------BREAK------------#
#//to print candys from the 
# av=5
# x=int(input("how many candays you want?:"))
# i=1
# while i<=x:
#     if i>av:
#         break
#     print("candy")
#     i+=1
# print("bye")


#------------CONTINUE--------------#
#//to print except 3 and 5 multiples
# for i in range(1,101):
#     if i%3==0 or i%5==0:
#         continue
#     print(i)


#//to print 1-10 except 5
# for i in range(1,10):
#     if i==5:
#         continue
#     print(i)    


#-------------PASS--------#
# for i in range(1,6):
#    if i==3:
#       pass
#    print(i)  


#--------------STRING-----------#
#// main moto for this code is quotes
# name="'chaithu'"
# college='tec'
# city="nrt"
# print(name)
# print(college)
# print(city)


#//string index
# name="'chaithu'"
# college='tec'
# city="nrt"
# print(name[1])
#         (or)
# college="tirumala engineering college"
# print(college[8])


#//range of string 
# name="chaithu"
# print(name[0:5])
#            (or)
# college="tirumala engineering college"
# print(college[5:9])


#// to print negative values of range
# name="chaithu"
# print(name[-6])
#             (or)
# college="tirumala engineering college"
# print(college[-8])


#//perform string slicing on all  
# name="chaithanya"
# new_name="y" + name[1:]
# print(new_name)
# print(name[-6])
# print(name[0:5])
# print(name[1:])
# print(name[-6:-2])
# print(name[:])
# print(name[-5:])
# print(name[:-7])


#//to print upper case
# name="mohan"
# print(name.upper())

#// to print lower case
# name="MOHAN"
# print(name.lower())


#// to print strip
# name="            mohan is h  andsome  "
# print(name.strip())


#// replace function:
# message="i hate mohan"
# new_message=message.replace("hate","love")
# print(new_message)
#// convert string into list
# message="i love mohan"
# result=message.split()
# print(result)


#// convert words into string
# words=["i","love","mohan"]
# result=" ".join(words)
# print(result)


#// to print character of the word
# word="mohan"
# for ch in word:
#     print(ch)


#// to print index values of the string
# word="mohan"
# for i in range(len(word)):
#     print(i,word[i])


#// to count and print vowels
# word="mohan"
# count=0
# for ch in word:
#     if ch in "aeiou":
#         count=count+1
# print("total vowels:",count)


#// to count and print consonents
# word="mohan"
# count=0
# for ch in word:
#     if ch not in "aeiou":
#         count=count+1
# print("total consonents:",count)


#// reverse of a string
# word="mohan"
# reverse=""
# for ch in word:
#     reverse=ch+reverse
# print(reverse)    


#// to print palindrome using string slicing
# s=input("Enter a string: ")
# if s==s[::-1]:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")


#// to print how many letters are repeated and not repeated in string
# s = input("Enter a string: ")
# for ch in s:
#     if s.count(ch) > 1:
#         print(ch, "is repeated")
#     else:
#         print(ch, "is not repeated")


#// program for a string to count how many repeated and non repeated letters 
# s = input("Enter a string: ")
# r=0
# n = 0
# for ch in set(s):
#     if s.count(ch) > 1:
#         r+=1
#     else:
#         n += 1
# print("Repeated letters count:", r)
# print("Non-repeated letters count:", n)

# // to print a reverse of list
# a = ["H", "E", "L", "L", "O"]
# print("[", end=" ")
# for i in range(len(a)-1, -1,-1):
#     print(a[i], end=" ")
#     if i != 0:
#         print(", ", end=" ")
# print("]")