
# dictionary = key-value pair

student = {
    "name" : "asif",
    "age": 23,
    "result" : 3.79,
    "skills" : ["python", "database", "react"]
}

# for key in student:
#     print(key)

# for value in student.values():
#     print(value)

# for value in student.values():
#     if value == "asif":
#         continue
#     print(value)

for key, value in student.items():
    print(key, "-", value)

# print(student)
# print(student["result"])
# print(student.get("result2", "not found"))

student["age"] = 24
# print(student)

student["city"] = "dhaka"
# print(student)


removed = student.pop("age")
# print(student)

# print(student.keys())
# print(student.values())
# print(student.items())




#--- ---- ------- ----- loop 
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")

# for i in range(500):
#     # print("hello world")
#     print(i)
    
# write 1 to 5  
# for num in range(6):

# for num in range(2, 11, 2):
    # print(num)
    
# range - start, stop, step

# for char in "Python":
#     print(char)

# fruits = ["apple", "mango", "banana"]
# print(fruits)

# for fruit in fruits:
    
#     print("I like", fruit)
    
# numbers = (2, 4, 5, 6)

# for num in numbers:
#     print(num + 5) 


# --- while loop 
# write a code print 0 to 4
# num = 0;
# while num < 5:
#     print(num)
#     num += 1
    



# for num in range(6):
#     if num == 3:
#         break
#     print(num)

# for num in range(6):
#     if num == 3:
#         continue
#     print(num)