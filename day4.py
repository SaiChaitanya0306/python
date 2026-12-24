# A B C D E F 
# A B C D E 
# A B C D 
# A B C 
# A B 
# A 

# for i in range(6, 0, -1):
#     for j in range(1,i+1):
#         print(chr(64+j),end = " ")
#     print()
######################### python pattern ########################
# Python Python Python Python 
# Python Python Python Python 
# Python Python Python Python 
# Python Python Python Python 

# for i in range(1, 5):
#     for j in range(4):
#         print("Python",end = " ")
#     print()    

###################### Write a function that reverses a string. The input string is given as an array of characters s.You must do this by Modifying the input array in-place with O(1) extra memory.########
# s =input("Enter a string: ")
# def reverse_string(s):
#     left, right = 0, len(s) - 1
#     while left < right:
#         s[left], s[right] = s[right], s[left]
#         left += 1
#         right -= 1
#     # return s

###############################################  List Comprehension  ########################################################
# name = ["Sai", "Chaitanya", "Bilal", "Biryani"]
# # print(name)
# # name.remove("Bilal")
# # print(name)
# # name.append("Kalakani") 
# # print(name)
# # name.insert(1, "Shawarma")
# # print(name)
# # name.pop(2)
# # print(name)
# # name.sort()
# # print(name)
# # name.reverse()
# # name = ["Sai", "Chaitanya", "Bilal", "Biryani"]
# # print(name[3])
# # name.clear()
# # print(name)
# # print(len(name))
# # print(name.count("Sai"))
# # print(name.index("Chaitanya"))
# print(name[-1])


# number = [1, 2, 3, 4, 5]
# print(number[::-1])  # reverses the list
# print(number[::2])  # prints every second element of the list
# print(number[1::2])  # prints every second element of the list starting from index 1
# print(number[1:4])  # prints elements from index 1 to 3
# print(number[1:])  # prints elements from index 1 to the end
# print(number[:4])  # prints elements from the start to index 3
################################## updating list elements ##########################
# name = ["Sai", "Chaitanya", "Bilal", "Biryani"]
# name[1:3] = ["Kalakani", "Shawarma"]  # updates the elements at index 1 and 2
# print(name)
  

# n = []
# number = int(input("Enter a number of students: "))
# for i in range(number):
#   student = input("Enter student name:")
#   n.append(student)
# print(n)

 ############################# insert value at first in the list by using a append ##############################
# n = ["sai","lion","sherubhai"]
# n.reverse()
# n.append("meow")
# n.reverse()
# print(n)
# n.extend(["rio","Meow"])
# print(n)


# number = [10,20,30,40]
# x = number.pop()
# print(x)
# print(number)

# name = ["sai","sheru","bhai","rio","Rocky"]
# x = name.pop()
# print(x)
# print(name)


# number = [50,20,30,50,10]
# number.sort(reverse=True)
# print(number)


# name = ['m','o','h','a','n']
# name.sort(reverse=True)
# print(name )
###################################### List traversal ########################
# num = [10,20,30,40]
# for i in range (len(num)):
#     print(num[i])

# name = ['sai','sheru','bhai']
# for i in range(len(name)):
#     print(name[i])

############################# sum of numbers #######################################
# number = [10,20,30,40]
# total = 0
# for num in number:
#     total = total+num
# print("total",total)  


# number = [10,30,50,28]
# total = 0
# for num in number:
#     total = total * num
# print("total", total)
 
############################## names ########################
# s 
# s s 
# s s s 
# s s s s 
# s s s s s 
# s s s s s s 
# name=input()
# i=name[0]
# for i in range(1,7):
#     for j in range(i):
#         print(name[0],end =" ")
#     print()


#--------------------------------#
# num = [10,20,30,40]
# largest = num[0]
# for number in num:
#     if number >largest:
#         largest = number  
# print("Largest:", largest)

########################## NESTED LOOPS ######################
# ['raju', 56, 65]
# raju
# 56
# 65
# ['saha', 82, 98]
# saha
# 82
# 98
# student = [
#     ['raju',56,65],
#     ['saha',82,98],
#     ['raina',93,99]
# ]
# # print(student[0])
# # print(student[0][0])
# # print(student[0][1])
# # print(student[0][2])
# print(student[1])
# print(student[1][0])
# print(student[1][1])
# print(student[1][2])

############################ LIST TRAVERSAL ####################################
# raju 56 65 
# saha 82 98 
# raina 93 99 
# student = [
#     ['raju',56,65],
#     ['saha',82,98],
#     ['raina',93,99]
# ]
# for std in student:
#     for value in std:
#         print(value, end= ' ')
#     print()

#_________________________________________#
# num = []                                     num = [i for i in range(1, 7)]
# for i in range (1,7):                        print(num)
#     num.append(i)
# print(num)
#-----------------------#
# [1, 4, 9, 16, 25, 36]
# num = [ ]
# for i in range(1,7): 
#     num.append(i*i)
# print(num)
################################### even number in single line ###########
# number = [1,2,3,4,5,6,7,8,9,10]
# even = [i for i in number if i%2 == 0]
# print(even)


######################## SEARCH ###########################
# num = [10,20,30,40]
# search = 80
# if search  in num:
#    print("Element found")
# else:
#    print("Element not found")

# num = int(input('Enter number numbers:'))
# search = 30
# if search in num:
#     print("Element  found")
# else:
#     print("ELement not found")

# numbers = [10,11,101,31,101,11]
# unique = []
# for num  in numbers:
#     if num not in unique:
#         unique.append(num)
# print(unique)

########################## LARGEST SMALLEST ##############################

# num = [10, 20, 30, 40]
# largest = num[0]
# smallest = num[0]
# for number in num:
#     if number > largest:
#         largest = number

#     if number < smallest:
#         smallest = number

# print("Largest:", largest)
# print("Smallest:", smallest)

############################# SECOND LARGEST ##################

# num = [10, 20, 30, 40]

# largest = num[0]
# second = num[0]

# for number in num:
#     if number > largest:
#         second = largest
#         largest = number

#     elif number > second and number != largest:
#         second = number

# print("Largest:", largest)
# print("Second Largest:", second)

################################## ABC (BCD) ###########################

# s = input()

# for i in s:
#     if i != " ":
#         print(chr(ord(i) + 1), end=" ")

#----------------------------->                       <-------------------------------------#

#  

################################ text.title() ##########################
# str = "i love python"
# print(str.title())           used to convert captial letter in every word
  

# str = "i love python"
# print(str.title())


# str = input()
# for i in str:
#     print(chr(ord(i)+1), end = " ")
# print()