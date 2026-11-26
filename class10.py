# class Learner:
#     school = "Innovative School" # class variable
#     count = 0
    
    # Constructor
    # def __init__(self, name, marks, address="Dhaka"):
    #     self.name = name
    #     self.marks = marks
    #     self.address= address
    #     Learner.count += 1
        
    # def info(self):
    #     print(f"name: {self.name}, marks: {self.marks}, My location: {self.address}")
    
    # @classmethod    
    # def total(cls):
    #     return cls.count
    
    # @staticmethod
    # def marks_double(marks):
    #     return marks + 5

# l1 = Learner("Asif", 80)
# l1.info()

# l2 = Learner("Rahim", 90, "Thakurgaon")
# l2.info()


# l3 = Learner("Karim", 60, "Cumilla")
# l3.info()

# print(Learner.total())

# print(Learner.marks_double(50))



#static method 



# public - protected - private

# class BankAccount:
#     def __init__(self, accountHolder, balance):
#         self.accountHolder = accountHolder
#         self.__balance = balance
        
#     def show(self):
#         print(f"name: {self.accountHolder}, balance {self.balance}")
        
#     def show_balance(self):
#         return self.__balance
        
    
# acc1 = BankAccount("Feroz", 1000)

# print(acc1.accountHolder)
# print(acc1.show_balance())

# acc1.show()





class Animal:
    def __init__(self, name):
        self.name = name
        
    def eat(self):
        print(f"{self.name} is eating")
        
        
class Dog(Animal):
    def bark(self):
        print("vuk vuk vuk")
        
    def bark2(self):
            print("vuk22 vuk 2vuk")
        
        
class Cat(Dog):
    def bark(self):
        print("moyou mayou")
        
        
d = Dog("Boltu")
d.eat()
d.bark()

c = Cat("Minu")
c.eat()
c.bark()


