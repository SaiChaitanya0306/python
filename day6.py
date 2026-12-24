#     A
#    AAA
#   AAAAA
#  AAAAAAA
# AAAAAAAAA
#   A   A  
#   A   A  
#   A   A  
# AAAAAAAAA

# for i in range(1, 6):
#     print(" " * (5 - i), end="")
#     for j in range(1, i + 1):
#         print("A", end="")
#     for k in range(i - 1, 0, -1):
#         print("A", end="")
#     print()

# for l in range(1, 4):
#     print("  A   A  ")

# for m in range(9):
#     print("A", end="")
# print()
#################### FUNCTION CALLS #######################
# def welcome():
#     print("welcome to python class")
# welcome()
# welcome()
# welcome()
# welcome()

# def add(a,b):
#     addition = a+b
#     print(addition)
# add(10,10)

# def diff(a,b):
#     difference = a-b
#     print(difference)
# diff(20,10)

# def multi():
#     a = 10
#     b = 20
#     result = a * b
#     print("Multiplication:",result)
# multi()

# def div(a,b):
#     a = 20
#     b = 10
#     result = a%b
#     print("Division:",result)
# div(20,10)

# def math():
#     a =30
#     b = 10
#     print("Addition:",a + b)
#     print("subtraction:", a - b)
#     print("MUltiplication", a * b)
#     print("Division", a % b)
# math()

# def check_number():
#     num = int(input())
#     if num % 2 == 0:
#         print("num is even")
#     else:
#         print("num is odd")
# check_number()

# def student(name, marks):
#     print("student name:", name)
#     print("student marks:", marks)
# student("rahul", 85)
# student("arun", 97)
# student("priya", 67)

# def add(a,b):
#     return a + b
# result = add(10,20)
# print("result:", result)

# def square(num):
#     return num * num
# result = square(5)
# print(result)
# print(result + 10)
# print(result + 2)

# def greet(name = "student"):
#     print("hello", name)
# greet()
# greet("rahul")
# greet("uma")

# def  student(name,age,marks):
#     print("name:", name)
#     print("age:", age)
#     print("marks:", marks)
# student(name="sai",age=20,marks=90) 

################# ARGUMENTS #######################
# def add(*args):
#     print(args[2])
# add(10,20,30)

# def add(*args):
#     for i in range(0,len(args)):
#       print(args[i])
# add(10,20,30)
######################### ARGS(TUPLES) ######################## 
# def avg(*args):
#     total = 0
#     for  i in args:
#         total = total + i
#     average = total/len(args)
#     return average
# print("avg:", avg(89,87,84,76))

########################### KWARGS(DICTIONARY) #########################
#  name: sai
# age: 20
# city: NRT
# def student(**kwargs):
#     print(kwargs)
# student(name="rahul", age=20, marks=90, city="bengaluru",course="python")
# def student(**stu):
#     print("name:",stu["name"])
#     print("age:",stu["age"])
#     print("city:",stu["city"])
# student(name="sai",age=20,city="NRT")
######################### KWARGS USING LOOP########################
# def student(**kwargs):
#     for i,value in kwargs.items():
#         print(i, ":", value)
# student(name="sai",age=20,city="NRT",marks=90,Grade="B")
###################  BILLING using kwargs ################  
# def billing(**kwargs):
#      total =0
#      for key, values in kwargs.items():
#         print(key, ":", values)
#         total = total + values
#      print("----------  ----------")
#      print("Total Bill:", total)
# billing(laptop=10000,mouse=1000,keyboard=2000,earphones=2000)
#################################### s pattern #################
# S S S S S 
# S         
# S S S S S 
#         S 
# S S S S S 
# for i in range(1,6):
#     for j in range(1,6):
#         if i in (1, 3, 5) or (i == 2 and j == 1) or (i == 4 and j == 5):
#             print("S",end = " ")
        
#         else:
#             print(" ",end = " ")
#     print()


# 

################################### LAMDA VALUES #################
# square = lambda num:num*num
# print(square(6))
################################EVEN NUMBER USING LAMBDA#############
# check = lambda num:"Even" if num %2 ==0 else "odd"
# print(check(7))

####################### greater number ##############
# largest = lambda a,b: "first num greater" if a > b else "second num greater"
# print(largest(5,7))
  
#################### BUILT IN FUNCTION #################
# number = [10,20,30,40]
# result = []
# for i in number:
#     result.append(i + 5)
# print(result)
##############  adding 5 using built in (MAP) function ##############
# number  = [10,20,20,40]
# def add_five(num):
#     return num + 5
# result = map(add_five,number)
# print(list(result))

# number = [10,20,30,40,50]
# result = list(map(lambda X:X +5, number))
# print(result)

######## converting lower to upper(FILTER) #####################
# str = ["vk","dk","kl","uk"]
# def uppercase(name):
#      return name.upper()
# result = map(uppercase, str)
# print(list(result))

# number = [10,20,30,40]
# result = []
# for i in number:
#     if i > 25:
#         result.append(i)
# print(result)
    
# numbers = [10,20,30,40]
# def check(num):
#     return num>25
# result = filter(check,numbers)
# print(list(result))

# numbers = [35,80,70,23,86,24,30,97,40]
# def check(num):
#     return num>40
# result = filter(check,numbers)
# print(list(result))


# numbers = [35,80,70,23,86,24,30,97,40]
# def even(num):
#     return num%2==0
# result = filter(even,numbers)
# print(list(result))

# numbers = [35,80,70,23,86,24,30,97,40]
# def odd(num):
#     return num%2!=0
# result = filter(odd,numbers)
# print(list(result))

########################### ZIP BUILT-IN FUNCTION ########################
# names = ["sai","chaitanya","rio"]
# marks = [85,90,99]
# result = list(zip(names,marks))
# print(result)

# names = ["sai","chaitanya","rio"]
# marks = [85,90,99]
# age = [20,21,2]
# result = list(zip(names,marks,age))
# print(result)

####### using for loop
# names = ["sai","chaitanya","rio"]
# marks = [85,90,99]
# age = [20,21,2]
# for names,marks,                                                                           age in zip(names,marks,age):
#     print(names,age,marks)

########################## VARIABLE SCOPE ############################
# x=100
# def display():
#     y=200
#     print(x)
#     print(y)
# display()
# print(x)

# x = "sai"
# def display():
#     y = "chaitanya"
#     print(x)
#     print(y)
# display()
# print(x )
