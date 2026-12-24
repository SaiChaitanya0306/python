#         1         
#       1 2 1       
#     1 2 3 2 1     
#   1 2 3 4 3 2 1   
# 1 2 3 4 5 4 3 2 1 

# for i in range(1, 6):
#     for j in range(1, 10):
#         if abs(5 - j) < i:
#             print(i - abs(5 - j), end=" ")
#         else:
#             print(" ", end=" ")
#     print()

#--------------------------------------#
# i = 1
# while i <= 5:
#     print(" Hello Sai Chaitanya")
#     i += 1
#----------------------------------------#
# i = 1
# while i <= 20:
#     if i % 2 == 0:
#         print(i)
#     i += 1
#----------------------------------------#
# i = 1
# while i <= 20:
#     if i % 2 != 0:
#         print(i)
#     i += 2
#----------------------------------------#

# for i in range(1,6):
#     print(" " * (5 - i), end = "")
#     for j in range (1, i+1):
#         print(j,end ="")
#     for k in range (i-1, 0, -1):
#         print(k, end = "")
#     print()
#----------------------------------------#    
# av = 5
# x = int(input("How many candys you want: "))
# i=1
# while i <= x:
#     if av > 0:
#         print("Candy")
#         av -= 1
#     else:
#         print("No candy available")
#     i += 1
#----------------------------------------#
# for i in range(3, 101):
#     if i % 3 == 0 or  i % 5 == 0:
#        continue
#     print(i)
#----------------------------------------#
# for i in range(1, 6):
#     if i == 3:
#         pass
#     print(i)
#----------------------------------------#
# name = '"Sai Chaitanya"'
# college = '"TEC"'
# city = '"Jonnalagadda"'
# print(name)
# print(college)
# print(city)
#----------------------------------------# 

# name = 'SaiChaitanya'
#  print(name[1:5 ])  # prints 'aiCh'
# print(name[1:4])
#  print(name[-4:])
# new_name = "h" + name[1:]   #replaces first letter with 'h'
# print(new_name)

#----------------------------------------#

# name = "saichaitanya"
# print(name.upper())

# name = "SAICHAITANYA"
# print(name.lower())

# name1 = "Sai"
# name2 = "chaitanya"
# print(name1 + name2) 

# name = "                   PYTHON           IS                         EASY          "
# print(name.strip())  # removes leading and trailing spaces

# message = "i love bike"
# new_message = message.replace("bike", "car")
# print(new_message)
################################ string splitting  ##########################
# name = "I love python programming"
# print(name.split())  # splits the string into a list of words


# name = ['I', 'love', 'python', 'programming']
# print(" ".join(name))     # joins the list of words into a single string with spaces

# for i in range(1, 6):
#      for j in range(1, 10):
#          if abs(5 - j) < i:
#              print("*", end=" ")
#          else:
#              print(" ", end=" ")
#      print()

#___________________________#

# for i in range(1, 10):
#     for j in range(1, 13):
#         if abs(6 - j) < i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
        


#####################################    TRAVERSAL STRINGS   #########################################

# name = "Sai Chaitanya" 
# for i in  (name):
#     # print(i)


# name = "Sai chaitanya"
# for i in range(len(name)):
#     print(i,name[i])


# name = "Sai Chaitanya" 
# count = 0 
# for i in name:
#        if  i in "aeiou":
#               count = count + 1
# print("Number of vowels in the string:", count)


########################## palindrome slicing ##########################
# name =input("Enter a name: ")
# if str(name) == str(name)[::-1]:             # :: reverse the string
#     print("The name is a palindrome.")
# else:
#     print("The name is not a palindrome.")
################################# String duplicate removal ##########################
# name = input("Enter a name: ")
# unique_name = " "
# for i in name:
#     if i not in unique_name:
#         unique_name += i
# print("Name with duplicates removed:", unique_name)
####################### count the characters repeated in a string more than one time ##########################
# name = input("Enter a name: ")
# for ch in name:
#     count = 0
#     for i in name:
#         if ch == i:
#             count += 1
#     if count > 1:
#         print(ch, ":", count)
################################# print the characters  not repeated in a string more than one time ##########################
# name = input("Enter a name: ")
# for ch in name:
#     count = 0
#     for i in name:
#         if ch == i:
#             count += 1
#     if count == 1:
#         print(ch, ":", count)
##################################### Reverse a string ##########################
# name = input("Enter a name: ")                               
# reversed = ""                                             
# for i in name:                                                    
#     reversed = i + reversed
# print("Reversed name:", reversed)   

# name = ["H","e","l","l","o"]
# print(name[::-1])  # reverses the list
 

# name = "Hello"
# print(name.split())  # reverses the string

# ############   A B C D E F ############################
#  ###########   A B C D E   ##########################
#  ###########   A B C D     ######################
#                A B C
#                A B
#                A

