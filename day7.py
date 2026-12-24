#//--to find largest number
# number=[10,20,35,40]
# largest=max(number)
# print("largest:",largest)

# to search an element
# number=[2,7,11,20,5]
# search=17
# if search in number:
#     for i in number:
#         if i == search:
#             print("search found")
#         else:
#             print("search not found")


# TPO SIR  to print A6 B12 like that
# s = input("Enter input : ") 
# result = []
# for part in s.split():
#     letter = part[0]
#     num = int(part[1:])
#     word = (letter + letter.lower()) * (num // 2)
#     result.append(word)
# print(" ".join(result))


# #Two pointer ante - okati start nunchi, okati end nunchi vachi madhyalo kalusthayi. Anthe!
# arr = [10,20,40,50]
# left = 0
# right = len(arr) - 1
# while left < right:
#     arr[left], arr[right] = arr[right], arr[left]
#     left = left + 1
#     right = right - 1
#     print(arr)
 
#*Palindrome code - two pointer tho:*
# arr = [10, 20, 40, 50]
# left = 0
# right = len(arr) - 1
# is_palindrome = True

# while left < right:
#     if arr[left] != arr[right]:
#         is_palindrome = False
#         break
#     left = left + 1
#     right = right - 1

# if is_palindrome:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m]+num2
# num1.sort()
# print(num1)


# num1 = [1, 2, 3, 0, 0, 0]
# m = 3
# num2 = [2, 5, 6]
# n = 3
# left= m-1
# right =n-1
# p = m + n - 1
# while right >= 0:
#     if left >= 0 and num1[left] > num2[right]:
#         num1[p] = num1[left]
#         left = left - 1
#     else:
#         num1[p] = num2[right]
#         right = right - 1
#     p = p - 1
# print(num1)


#remove duplicates
# number=[1,1,2,2,3,4,4]
# unique=[]
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)
# print(len(unique))


# #using 2 pointer approach remmove duplicates
# list=[1,1,2,2,3,4,4]
# i=0
# for j in range(1,len(list)):
#     if list[i]!=list[j]:
#         i+=1
#         list[i]=list[j]
# print(list[:i+1])