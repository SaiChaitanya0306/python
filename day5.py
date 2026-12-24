# str = "XYZ"
# for i in str:
#     print(chr(ord(i)+1),end = " ")
# print()

#################### prime numbers ######################
# num = 2
# for i in range(1,4):
#     if i == 1:
#         count = 1
#     elif:
#         primes.append(number)
# print(primes)
# total = 0
# for j in primes:
#     total = total + j
# print("sum of primes:", total)
# if total % 2 == 0:
#     print("sum is even")
# else:
#     print("sum is odd")
# idx = 0
# for row in range(1, len(primes) + 1):
#     if idx >= len(primes):
#         break
#     # 1. Print leading spaces
#     print(" " * len(primes) - row, end="")
#     # 2. Print the primes for this row one by one
#     for k in range(row):
#         if idx < len(primes):
#             print(primes[idx], end=" ")
#             idx += 1
#     # 3. Move to the next line
#     print()

################## python pattern ###########
# str = input()
# for i in range(len(str)):
#     for j in range(i + 1):
#         print(str[j],end = "")
#     print()

##################### 

# student = {
#     "name" : "rahul",
#     "age" : 21, 
#     "marks" : 90
# }
# for i in student.values():
#     print(i)
# student["course"] = "Python"
# print(student)
# student.pop("course")
# print(student) 
      
     
stud = {
    "stud1":{
        "name":"sai",
        "age":20,
        "marks":90
    },
    "stud2" : {
        "name": "chaitu",
        "age":25,
        "marks":95
    },
    "stud3" : {
        "name" : "ryan",
        "age":30,
        "marks":70
    }
 }

# print(stud)
# print(stud["stud1"]["marks"])
# stud["stud1"]["marks"] = 100
# print(stud["stud1"])
# print(stud["stud1"]["marks"])
# stud["stud2"]["name"] = "sheru"
# print(stud["stud2"]) 
# stud["stud4"]={
#     "name":"sherni",
#     "age":23,
#     "marks":93
# }
# print(stud)


# for i in stud:
#     if i == "stud1"b:
#      stud[i]["marks"]=200
# print(stud)
 



# n = 9
# for i in range(n):
#     for j in range(n):
#         if (i<=4 and abs(j - 4)<=i) or \
#         (5<=i <=7 and j in (2,6)) or \
#         (i == 8):
#             print("A",end=" ")
#         else:
#             print(" ",end=" ")
#     print()