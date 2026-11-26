# # polymorphism 


# class Animal:
#     def __init__(self, name):
#         self.name = name
        
#     def eat(self):
#         print(f"{self.name} is eating")
        
#     def move(self):
#         print("move")
        
        
# class Dog(Animal):
#     def bark(self):
#         print("vuk vuk vuk")
        
#     def bark2(self):
#         print("vuk22 vuk 2vuk")
        
#     def move(self):
#             print("dog can run")
        
# class Cat(Animal):
#     def bark(self):
#         print("moyou mayou")
        
        
        
# d = Dog("Boltu")
# d.eat()
# d.bark()
# d.move()

# print("=-----")

# c = Cat("Minu")
# c.eat()
# c.bark()
# c.move()

# Encapsulation


# class BankAccount:
#     def __init__(self, accountHolder, balance):
#         self.accountHolder = accountHolder
#         self.__balance = balance
        
    # def show(self):
    #     print(f"name: {self.accountHolder}, balance {self.balance}")
        
    # def show_balance(self):
    #     return self.__balance
        
    
# acc1 = BankAccount("Feroz", 1000)

# print(acc1.accountHolder)
# # print(acc1.balance)
# print(acc1.show_balance())

# abs

from abc import ABC, abstractmethod

#abstract class
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
    
    @abstractmethod
    def refund(self, amount):
        pass
    

class Bkash(PaymentMethod):
    def pay(self, amount):
        print(f"bkash - {amount} taka paid")
        
    def refund(self, amount):
        print(f"bkash - {amount} taka refund")


class Card(PaymentMethod):
    def pay(self, amount):
        print(f"Card - {amount} taka paid")
        
    def refund(self, amount):
        print(f"Card - {amount} taka refund")
        
    
class Nagod(PaymentMethod):
    def pay(self, amount):
        print(f"Nagod - {amount} taka paid")
        
    def refund(self, amount):
        print(f"Nagod - {amount} taka refund")    
        
        
        
def process_order(method, amount):
    method.pay(amount)
    
    
    
process_order(Nagod(), 1001)
process_order(Card(), 1001)