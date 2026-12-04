# a = 145
# tem = a
# sum = 0
# while a != 0:
#     fact = 1
#     for i in range(1,a%10+1):
#         fact = fact*i
#     sum = sum + fact
#     a = a//10
# if tem == sum:
#     print("strong number")
# else:
#     print("not a strong number")


#functions 
# def hello():
#     print('how are you')
# hello()

#parameters and arguments
# whenever we want to accept a value in a function you
#have to use a parameters

# def addition (a,b): #parameters
#     print(a+b)
# and whenever you want to provide values to those parameters 
# you have to use arguments
# addition(12,12) # positional arguments
# addition(10,20)

#return 
# def hello():
#     return "how are you"
# a = hello()
# print(a)

# def strongnumber(a):
#     tem = a
#     sum = 0
#     while a != 0:
#         fact = 1
#         for i in range(1,a%10+1):
#             fact = fact*i
#         sum = sum + fact
#         a = a//10
#     if tem == sum:
#         print(tem)
# for i in range(1,100001):
#     strongnumber(i)

# types of parameters and arguments

#default
#we have to provide a default value to our parameter
#but it cannot be created before a normal parameter

# def addition(a,x,y,z,b=10,c=7):
#     print(a+b)

# addition()

# positional vs default argument
# def xyz(a,b,c):
#     print(a,b)
# xyz(12,b = 34, c= 23) #default argument
# def add(a,b):
#     print(a+b)
# add(10,20)

# def function_check(a):
#     if a%2==0:
#         return "even"
#     else:
#         return"odd number"
# print(function_check(7))

# def function_square(a):
#     return(a**2)
# print(function_square(6))

# def maximum(a,b):
#     if a>b:
#         return "a is greater"
#     else:
#         return b
# print(maximum(15,25))

# def function_check(a):
#     if a>0:
#         return "positive number"
#     elif a<0:
#         return "negative number"
#     elif a==0:
#         return "zero"
# print(function_check(-7))

# def simple_intrest(p,r,t):
#     return ((p*r*t)/100)
# print(simple_intrest(1000,5,2))

# def cube(a):
#     return a**3
# print(cube(4))

# def eligible(age):
#     if age>=18:
#         return "eligible"
#     else:
#         return "not eligible"
# print(eligible(19))


# def factorial(a):
#     fact = 1
#     for i in range(1,a+1):
#         fact = fact*i
#     return fact
# print(factorial(5))


# def count_digit(a):
#     count=0
#     while a:
#         digit = a%10
#         count+=1
#         a= a//10
#     return count
# print(count_digit(12345))
    