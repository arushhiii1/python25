#when you want to convert from one data type to another
#you have to use type conversion

#int float and str are basic but if we talk about bool
#thereare some falsy values - (0,0.0,false,[],{},none)

a = 12 
b = 556.8
c = ""
d = 0

print(bool(a))

print(bool(b))
print(bool(c))
print(bool(d))

#input and output
#for providing the output you have only one thing and that is
#print()
#how you can you use variable while printing

name = "yash" 
age = 20

print("hello how are you",name,"and your age is",age)

#2nd way is more simple
print("hello how are you{name}and your age is{age}")


#input are simple but make sure to have the 
#right data type while taking the inputs


name = input("what is your name:")
age = int(input("what is your age:"))
temp = float(input("what is your age"))

#operators