# n = int(input("enter number:"))
# even_sum = 0
# odd_sum = 0
# for i in range(1,n+1):
#     if i%2==0:
#         even_sum = even_sum + i
#     else:
#         odd_sum= odd_sum + i
# print(odd_sum - even_sum)
# n = int(input("enter number of input"))
# largest = 0
# smallest = 99
# for i in range(n):
#     num = int(input("enter number"))
#     if num> largest:
#         largest = num
#     if num<smallest:
#         smallest = num
# print(largest - smallest)
# n = int(input("enter how many number you want to take:"))
# smallest = 99
# for i in range(n):
#     num = int(input("enter numbers:"))
#     if num<smallest:
#         smallest = num
# print(f"your smallest number is-{smallest}")
# n = int(input("enter number:"))
# count = 0
# for i in range(1,n+1):
#     if i%10==5:
#         count+=1
# print(count)

# n = int(input("enter number"))
# first = n
# for i in range(n):
#     if first>=10:
#         first = first//10
# last = n%10
# if first == last:
#     print("same")
# else:
#     print("not same")
# n = int(input("take an integer as input:"))
# rev = 0
# while n>0:
#     digit = n%10
#     rev = rev*10 + digit
#     n= n//10
# print(rev)
# n = int(input("enter number"))
# rev = 0
# while n>0:
#     digit = n%10
#     rev =  rev*10 + digit
#     n = n//10
# print(rev)
# n = int(input("enter number"))
# rev = 0
# while n>0:
#     digit = n%10
#     rev = rev*10 + digit
#     n = n//10
# print(rev)
# n = int(input("enter number"))
# original = n
# number = 0
# while n>0:
#     digit = n%10
#     number = number*10 + digit
#     n = n//10
# if number == original:
#     print("pallidrome")
# else:
#     print("number is not pallidrome")
# n = int(input("enter number:"))
# original = n
# number = 0
# while n>0:
#     digit = n%10
#     number = number*10 + digit
#     n = n//10
# if original == number:
#     print("number is pallidrome")
# else:
#     print("number is not pallidrome")
# n = int(input("enter number:"))
# original = n
# number = 0
# while n>0:
#     digit = n%10
#     number = number*10 + digit
#     n = n//10
# if original == number:
#     print("pallidrome")
# else:
#     print("number is not pallidrome")
# n = int(input("enter number:"))
# count = 0
# while n>0:
#     digit = n%10
#     if digit>=5:
#         count+=1
#     n = n//10
        
# print(count)

    
# n = int(input("enter number:"))
# count = 0
# while n>0:
#     digit = n%10
#     if digit>=5:
#         count +=1
#     n = n//10
# print(count)
# n = int(input("enter number:"))
# num = 1
# while n>0:
#     digit = n%10
#     num = num*digit
#     n = n//10
# print(num)
# n = int(input("enter number:"))
# num = 1
# while n>0:
#     digit = n%10
#     num= num*digit
#     n =n//10
# print(num)
# n =int(input("enter num:"))
# while n>0:
#     digit = n%10
#     if digit == 7:
#         print("present")
    
#         break
#     n =n//10
# else:
#     print("not present")
# n = int(input("enter num:"))
# while n>0:
#     digit = n%10
#     if digit == 7:
#         print("present")
#         break
#     n = n//10
# else:
#     print("not present")
# n = int(input("enter num:"))
# count = 0
# while n>0:
#     digit = n%10
#     if digit%3==0:
#         count+=1
#     n = n//10
# print(count)
# n = int(input("enter num:"))
# count = 0
# while n>0:
#     digit = n%10
#     if digit%3==0:
#         count +=1
#     n = n//10
# print(count)
# n = int(input("enter num:"))
# p =0
# while n>0:
#     digit = n%10
#     p = p*10 +9
#     n =n//10
# print(p)

# n = int(input("enter number:"))
# num = 0
# while n>0:
#     digit = n%10
#     num = num*10 +9
#     n = n//10
# print(num)
# n = int(input("enter num:"))
# while n>0:
#     digit= n%10
#     if digit%2!=0:
#         print("no")
#         break
#     n =n//10
# else:
#     print("yes")
# n = int(input("enter num: "))
# while n>0:
#     digit = n%10
#     if digit%2==0:
#         n = n//10
        
#     else:
#         print("no")
#         break
# else: 
#     print("yes")
# num = int(input('enter num'))
# num = num//10
# print(num)
#n = int(input("Enter number: "))

# largest = -1
# second = -1

# while n > 0:
#     digit = n % 10

#     if digit > largest:
#         second = largest
#         largest = digit

#     elif digit > second:
#         second = digit

#     n = n // 10

# print(second)
# n = int(input("enter number:"))
# largest = -1
# second = -1
# while n>0:
#     digit = n%10
#     if digit> largest:
#         second = largest
#         largest = digit
#     elif digit>second:
#         second = digit
#     n =n//10
# print(second)
# n =int(input("enter num:"))
# original = n
# sum = 0
# while n>0:
#     digit = n%10
#     factorial = 1
#     for i in range(1,digit+1):
#           factorial = factorial*i
#     sum = sum + factorial
#     n = n//10
# if original == sum:
#    print("the number is strong!")
# else:
#    print("number is not strong")

# n = int(input("enter num:"))
# original = n
# sum = 0
# count = len(str(n))
# while n>0:
#     digit = n%10
#     digit = digit**count
#     sum = sum + digit
#     n = n//10
# if original == sum:
#     print("the given number is amstrong number")
# else:
#     print("not an amstrong number")
# n = int(input("enter num:"))
# d = int(input("digit:"))
# count = 0
# while n>0:
#     num = n%10
#     if d == num:
#         count+=1
#     n= n//10
# print(count)
# n = int(input("enter num:"))
# i = 1
# while i*i <=n:
#     if i*i == n:
#         print("perfect square")
#         break
#     i = i + 1
# else:
#     print("not a perfect square")
# n = int(input("enter num:"))
# i = 1
# while i*i<=n:
#     if i*i==n:
#         print("perfect square")
#         break
#     i = i + 1
# else:
#     print("not a perfect square")

# n= int(input("enter number:"))
# largest = -1
# second = -1
# while n>0:
#     digit = n%10
#     if digit> largest:
#         second = largest
#         largest = digit
#     elif digit>second:
#         second = digit
#     n =n//10
# print(largest)
# print(second)
# n = int(input("enter num:"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end ="")
#     print()
# n = int(input("enter num:"))
# for i in range(n,0,-1):
#     for j in range(1,1+i):
#         print(j,end ="")
#     print()
# n = int(input("enter num:"))
# for i in range(1,n+1):
#     for j in range(n-i):
#         print("",end = "")
#     for j in range(i):
#         print("*", end = "")
#     print()
