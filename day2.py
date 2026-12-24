#age = int(input("Enter your age:"))
#if age >= 18:
   # print("You are elgible to Vote")
#else:
 #  print("you are not eligible to vote")   
#--------------------------------------------------------------#
# #rain = input("is raining(True OR false):")
# if rain == "True":
#      print("Take umberella")
# else:
#     # print("No need")    
#--------------------------------------------------------------#
# hungry = input("Are you hungry(Yes or No):")
# if hungry == "Yes":
#      print("Take food")
# else:
#      print("Dont eat")
#---------------------------------------------------------------------#

# digit = int(input("Enter a number:"))
# if digit%2==0:
#     print("Even")
# else:
#     print("odd")    

#-----------------------------------------#

# num1 = int(input("Enter a number:"))
# num2 = int(input("Enter a number:"))
# if num1 >= num2:
#     print("num1 is greater")
# else:
#     print("num2 is greater")    
     
#-----------------------------------------------------#

# str = input("Enter a password:")
# if len(str) >= 8:
#     print("Password is Strong")
# else:
#     print("Password is weak")


################################  ELIF ##########################
    
# age = int(input("Enter age:"))
# if age <= 14:
#     print("Child")
# elif age <= 19:
#     print("Teenager")
# elif age <= 25:
#     print("Youth")
# elif age <=50:
#     print("adult")
# else:
#     print("Senior citizen")            

#_____________________________________________________________________________________#

# marks = int(input("Enter Student Marks:"))
# if marks >= 90:
#     print("A grade")
# elif marks >= 80:
#     print("B grade")
# elif marks >= 70:
#     print("C grade")
# elif marks >= 60:
#     print("D grade")
# elif marks >= 25:
#     print("E grade")
# else:
#     print("Fail")
            
#-------------------------------------------------------------------#

# a  = int(input("Enter a number:"))
# b = int(input("Enter b number:"))
# operator = input("Enter operator symbol:")
# if operator == "+":
#     print("Addition:", a + b)
# elif operator == "-":
#     print("Subtraction:", a - b)
# elif operator == "*":
#     print("Multiplication:", a * b)
# elif operator == "/":
#     print("Division:", a / b) 
# else:
#     print("Invalid operator")           

#----------------------    MATCH-CASE   -----------------------------------#

# option = int(input("Enter Your Option:"))
# match option:
#     case 1:
#         print("Check balance")
#     case 2:
#         print("Withdraw cash")
#     case 3:
#         print("Deposit Cash")
#     case 4:
#         print("Exit")
#     case _:
#         print("Invalid option")   

#---------------------------------------------------------------------------#
# print("Bilal Biryani","shawrma","kalakani","pulka","pizza")
# item = input("Enter your item:")
# match item:
#     case "1":
#         print("Billal Biryani")
#     case "2":
#         print("Kalakani")
#     case "3":
#         print("Shawarma")
#     case "4":
#         print("Pizza")
#     case "5":
#         print("pulka")
#     case _:
#         print("Invalid option")                    

#------------------------------------------------------------#


# print("1. Bilal Biryani")
# print("2. Kalakani")
# print("3. Shawarma")
# print("4. Pizza")
# print("5. Pulka")

# count = 0

# while count < 3:
#     item = input("Enter your item number: ")

#     match item:
#         case "1":
#             print("Bilal Biryani")
#         case "2":
#             print("Kalakani")
#         case "3":
#             print("Shawarma")
#         case "4":
#             print("Pizza")
#         case "5":
#             print("Pulka")
#         case _:
#             print("Invalid option")

#     count += 1 
#-----------------------------------------#
#########################################   CONDITIONAL LOOPS   #########################################
# for i in range(3):
#         print("Good Afternoon")

# for i in range(1, 11):
#     print(i)    

# for i in range(1,11):
#     print("18 x", i, "=", 18*i)

# for i in range(1,7):
#     print("*" * i)

# for i in range(7,0,-1):
#     print("*" * i)

# for i in range(7):
#     print("* * * * * * *")

# for i in range(1,7):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
    
# for i in range(4 ):
#     print("T I R U M A L A")

# for i in range(7,0,-1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
  
# for i in range(1, 6):
#     print(" " * (5 - i) + "*" * i)

# for i in range(6,0,-1):
#     print(" "*(6 - i)+"*"*i)

# for i in range(1, 6):
#     print(" " * (5 - i) + "*" * (2 * i - 1))       (pyramid pattern)
