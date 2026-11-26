class Student:
    pass


class Student:    
    def show(self):
        print(f"My name is {self.name}, Age: {self.age}")


s1 = Student()
s1.name = "Karim"
s1.age = 22
# s1.show() # 

s2 = Student()
s2.name = "salma"
s2.age = 24
# s2.show() #




class Dog:

    def bark(self):
        print(f"{self.name} says Woof!")
        
    def info(self):
        print(f"{self.name} is {self.age} years old")

d1= Dog()
d1.name = "Tommy"
d1.age = 1

d2= Dog()
d2.name = "Tommyna"
d2.age = 2

# d1.bark()
# d2.bark()

# d1.info()
# d2.info()


class Learner:
    school = "Innovative School"
    
    def set_data(self, name, age):
        self.name = name
        self.age = age
        
    def info(self):
        print(f"name: {self.name}, age: {self.age}")
        
l1 = Learner()
l1.set_data("Rahim", 12)
l1.age = 13
# l1.info()


l2 = Learner()
l2.set_data("Korim", 11)
# l2.info()

# print(l1.school)




class Learner:
    school = "Innovative School"
    
    # Constructor
    def __init__(self, name, age, address="Dhaka"):
        self.name = name
        self.age = age
        self.address= address
        
    def info(self):
        print(f"name: {self.name}, age: {self.age}, My location: {self.address}")

l1 = Learner("Asif", 24)
l1.info()

l2 = Learner("Rahim", 24, "Thakurgaon")
l2.info()


