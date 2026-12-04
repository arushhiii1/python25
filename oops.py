# class Factory:
#     name = "Puma" # attribute
#     def details(): #methods
#         print("hello this is a puma factory")
# print(Factory.name)
# Factory.details()
# a = Factory()
# objects can also acess attributes and methods
# defined inside the class
# print(a.name)
# a.details()
# when you call any method using an object your object location is passed by default
# as argument

# a constructor function is a type of dunder method once you create your
# and it will be also capture location of your object in self
# class Registration:
#     def __init__(self,name,age,number,gender):
#         self.name = name
#         self.age = age
#         self.number = number
#         self.gender = gender
#         # print("hello how are you")
#     print("hello")
# a = Registration()
# b = Registration()
# c = Registration()
# std1 = Registration("Harsh",22,462737299,"male")
# std2 = Registration("anchal",20,967337738,"female")
# print(std1.name)
# print(std2.name)
"""
class Animal:
    def __init__(self,name):
        self.name = name

    def __str__(self):
        return f"your name is{self.name}"

obj = Animal("lion")
print(obj)
"""
#types of attributes and methods
# there are 2 types of attributes one is a class attribute and another one 
# is a object/instance attribute

# there are a 3 types of methods
#1) instace/object method - when your method is targetting object location 
# that method is known as instance method

#2) class method - when your method is targetting class location that method is 
# known as class method

#3) static method - when you are not targetting any location you will you use a 
# static method
class Factory:
    location = "Bhopal" #class attribute

    def __init__(self,ingredients):
        self.ingredients = ingredients #instance/object attribute

    def details(self): # instance/object method
        print(self.ingredients)
    @classmethod
    def factory_info(cls): #class method
        print(f"Factory is located in {cls.location}")
    @staticmethod
    def hello():
        print("hello i am a static method")

obj = Factory("icecream")
obj.details()
obj.factory_info()
obj.hello()
