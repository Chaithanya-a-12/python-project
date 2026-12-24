#// to print python pattern
# for i in range(4):
#     print("PYTHON PYTHON PYTHON PYTHON")

#// to print alphabets from A to F 
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print(chr(64+j),end=" ")
#     print()


#// to print name in reverse order.ending letter becomes first
# name="chaithanya"
# rev=name[::-1]
# for i in range(1,len(rev)+1):
#     for j in range(i):
#         print(rev[j],end=" ")
#     print()


#-----------------LIST INDEXING-----------------#
#fruits=["apple","banana","mango","orange","grape"]
# print(fruits[-1])
# print(fruits[0:4])
# print(fruits[4])
# print(fruits[2])
# print(fruits[::2])
# print(fruits[::-1])
# print(fruits[::3])
# print(fruits[2:])

#//updating a list
# fruits=["apple","banana","mango","orange","grape"]
# fruits[0]="watermelon"
# print(fruits)

#// to update multiple values
# fruits=["apple","banana","mango","orange","grape"]
# fruits[0:3]="muskmelon","papaya","pomogranate"
# print(fruits)

#//to update list using for loop
# fruits=["apple","banana","mango","orange","grape"]
# for i in range(len(fruits)):
#     fruits[i]=input("enter a fruits")
#     print(fruits)


#//to update list using for loop
# fruits=["apple","banana","mango","orange","grape"]
# for i in range(1):
#    fruits[0]="papaya"
# print(fruits)

#// to delete an one item in the list
# fruits=["apple","banana","mango","orange","grape"]
# fruits.pop(0)
# print(fruits)


#// to delete an all item in the list
# fruits=["apple","banana","mango","orange","grape"]
# del(fruits[0:5])
# print(fruits)


#// to clear a  list
# fruits=["apple","banana","mango","orange","grape"]
# fruits.clear()
# print(fruits)


#//to insert the item at the 1 st pos of list
# l1=[10,20,30,40,50]
# l1.insert(0,100)
# print(l1)

#----------------LIST METHODS---------------#
#// using append function to the list
# l1=[10,20,30,40,50]
# l1.append(5)
# print(l1)


#//adding multiple elements from another iteratable to the end
# number=[10,20,30]
# number.extend([40,50,60])
# print(number)
#                 (or)
# word=["a","b","c","d","e"]
# word.extend(["h","i","j"])
# print(word)


#// to remove element from the list
# number=[10,20,30,40,50]
# number.remove(30)
# print(number)


#// to pop the element from the list
# number=[10,20,30,40,50]
# x=number.pop()
# print(x)
# print(number)
#               (or)
# number=[10,20,30,40,50]
# number.pop(2)
# print(number)


# word=["chaithu","mohan","gowda"]
# word.pop(2)
# print(word)


#--------------SORT----------------#
#//sort elemrnts in ascending order
# number=[90,50,10,70,40]
# number.sort()
# print(number)


#//sort elemrnts in descending order
# number=[90,50,10,70,40]
# number.sort(reverse=True)
# print(number)


#// sorting 
# word=["m","o","h","a","n"]
# word.sort(reverse=True)
# print(word)
 

# word=["mohan","chaithu","gowda","penga"]
# word.sort()
# print(word)


#---------TRAVERSING A LIST USING LOOP---------------#
#//traversing a list indexing using for loop
# student=["mohan","chaithu","deepu","gowda"]
# for name in student:
#     print(name)
#                (or)
#//traversing a list indexing using for loop
# number=[10,20,30,40,50]
# for i in range(len(number)):
#     print(number[i])


#//traversing a list indexing using while loop
# number=[10,20,30,40,50]
# i=0
# while i<len(number):
#     print(number[i])
#     i+=1


# // sum of all numbers
# number=[10,20,30,40,50]
# for num in number:
#    total=total+num 
# print("total",total)  


#// multiplication of all numbers
# number = [10, 20, 30, 40, 50]
# total = 1
# for num in number:
#     total = total * num
# print("Multiplication", total)


#//find the largest number among the list
# number = [10, 20, 30, 40, 50]
# largest = number[0]
# for num in number:
#     if num > largest:
#         largest = num
# print("Largest number:", largest)


#---------------NESTED LIST-----------------#
#// to  print student detail
# student=[
#     ["mohan",95,97],
#     ["chaithu",89,92],
#     ["deepu",72,67]
# ]
# print(student[1][2])
# print(student[2][0])
# print(student[0][0])
# print(student[0])

#// to print all list items without using index
# student=[
#     ["mohan",95,97],
#     ["chaithu",89,92],
#     ["deepu",72,67]
# ]
# for s in student:
#     print(s)
#               (or)
# student=[
#     ["mohan",95,97],
#     ["chaithu",89,92],
#     ["deepu",72,67]
# ]
# for std in student:
#     for value in std:
#         print(value,end=" ")
#     print()


# // list comparision using append() 
# number=[]
# for i in range(1,6):
#     number.append(i)
# print(number)


#// list comparision using append() to print squares of numbers 
# number=[]
# for i in range(1,6):
#     number.append(i*i)
# print(number)

#// to print even number from the list
# n=[1,2,3,34,5,6,7,8,9,10]
# for i in n:
#   if i%2==0:
#      print("i")  
#                 (or) 
# number=[1,2,3,4,5,6,7,8,9,10]
# even=[i for i in number if i%2==0]
# print(even) 


#// serach element from the list
# number = [10,20,30,40,50,60]
# search=30
# if search in number:
#     print("num found")
# else:
#     print("num not found")


#// to find the index value of the element in the list
# number=[1,2,3,4,5,6,7,8]
# search=2
# if search in number:
#     print("num found")
#     print("index value:", number.index(search))
# else:
#     print("num not found")


#// to find the count of list
# number=[1,2,3,4,5,6,7,8]
# print(number.count(1))

#// to find the reverse of list
# number=[1,2,3,4,5,6,7,8]
# number.reverse()
# print(number)


#// to remove duplicate values from the list
# number=[1,2,1,4,5,6,1,8]
# number = list(set(number))
# print(number)
#               (or)
# number=[1,2,1,4,5,6,1,8]
# unique=[]
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)


#//to find smallest number from the list
# number = [1, 2, 1, 4, 5, 6, 1, 8]
# smallest = min(number)
# largest=max(number)
# print("Smallest number:", smallest)
# print("largest number:",largest)
#              (or)
# number = [10, 20, 30, 40, 50]
# smallest = number[0]
# largest = number[0]
# for num in number:
#     if num < smallest:
#         smallest = num
#     if num>largest:
#         largest = num    
# print("Smallest number:", smallest)
# print("Largest number:", largest)


#to find the second largest number from the list
# number = [50,78,98,30,27]
# number.sort()
# print("Second largest number:", number[-2])
#                   (or)
# number = [50,78,98,30,27]
# largest=number[0]
# second_largest=number[0]
# for num in number:
#     if num>largest:
#         second_largest=largest
#         largest=num
# print("Second largest number:",second_largest)

#------------------TPO SIR
#// to print the 1 st letter is capital and remaining letters are small
# s = input("Enter a string: ")
# words = s.split()
# for word in words:
#     print(word[0].upper() + word[1:].lower(), end=" ")


#// -------------TPO SIR----------------------//#
# s = input("Enter letters: ")
# for ch in s:
#     if ch == "Z":
#         print("A", end=" ")
#     else:
#         print(chr(ord(ch) + 1), end=" ")

#// to move all zeros to the end of the list
# nums = [10, 0, 80, 90, 20, 0]
# result = []
# zeros = 0
# for x in nums:
#     if x == 0:
#         zeros += 1
#     else:
#         result.append(x)
# result = result + [0] * zeros
# print(result)   


#//add two list and we get sum of the lists
a = [1]
b = [10]
c = []                    
for i in range(len(a)):
    c.append(a[i] + b[i]) 
print(c)                  
