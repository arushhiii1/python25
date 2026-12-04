# n = int(input("enter number:"))
# c=0
# for i in range(1,n+1):
#     if n%i==0:
#         c+=1
# if c==2:
#     print(n)
# n = int(input("enter number:"))
# temp = n
# rev = 0
# while n!=0:
#     digit = n%10
#     rev = rev*10 + digit
#     n = n//10
# if rev == temp:
#     print("pallidrome number")
# else:
#     print("not a pallidrome number")
# n = int(input("enter number:"))
# tem= n
# rev = 0
# while n!=0:
#     digit = n%10
#     rev = rev*10 + digit
#     n = n//10
# if rev == tem:
#     print("pallidrome number")
# else:
#     print("not a pallidrome number")
# n = int(input("enter number:"))
# temp = n 
# rev = 0
# while n!=0:
#     rev = rev*10 + n%10
#     n = n//10
# if temp == rev:
#     print("pallidrome number")
# else:
#     print("not a pallidrome number")
# n = int(input("enter number"))
# count = len(str(n))
# sum =0
# rev = n
# while n>0:
#     digit = n%10
#     count +=1
#     sum= sum + digit**count
#     n =n//10
# if rev == sum:
#     print("amstrong number")
# else:
#     print("not an amstrong number")
    
# n = int(input("enter number"))
# count = len(str(n))
# original = 0
# sum =0
# while n>0:
#     digit = n%10
#     sum = sum + digit**count
#     n =n//10
# if original ==sum:
#     print("amstrong number")
# else:
#     print("not an amstrong number")
# n =int(input("enter number:"))
# sum = 0
# original = 0
# count = len(str(n))
# while n>0:
#     digit = n%10
#     sum = sum + digit*count
#     n = n//10
# if original == sum:
#     print("amstrong number")
# else:
#     print("not an amstrong number")
# n  = int(input("enter number:"))
# fact = 0
# sum = 0
# original = n
# while n!=0:
#     digit =n%10
#     for i in range(digit):
#         factorial = fact*i
#     sum = sum + factorial
#     n = n//10
# if original == sum:
#     print('strong number')
# else:
#     print("not a strong number")
# n = int(input('enter number'))
# sum = 0
# original = n
# while n!=0:
#     digit = n%10
#     fact = 1
#     for i in range(1,digit+1):
#         fact = fact*i
#     sum = sum + fact
#     n = n//10
# if original == sum:
#     print("strong number")
# else:
#     print('not a strong number')
# n = int(input("enter number:"))
# sum = 0
# original = n
# while n!=0:
#     digit  = n%10
#     fact = 1
#     for i in range(1,digit+1):
#         fact =fact*i
#     sum = sum + fact
#     n = n//10
# if original== sum:
#     print("strong number")
# else:
#     print("not a strong number")
# n = int(input("enter number"))
# for j in range(1,n+1):
#     count = 0
#     for i in range(1,j+1):
#         if n%i==0:
#             count +=1
# if count ==2:
#     print(j)
# n = int(input("enter number"))
# for i in range(1,n+1):
#     count = 0
#     for j in range(1,i+1):
#         if i%j==0:
#             count +=1
#     if count == 2:
#         print(i)

