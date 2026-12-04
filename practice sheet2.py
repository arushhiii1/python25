# a = "python"
# print(a[1])
# b = "computer"
# print(b[5:8:1])
# word = "python"
# print(word[-1:-7:-1])
# a = "abcdef"
# print(a[0:6:2])
# a = "25" 
# a = int(a)
# b = "15"
# b = int(b)
# print(a+b)
# a = "27"
# a = int(a)
# b =  "5"
# b = int(b)
# print(a%b)
# a = 4
# print(a**2)
# a = 12
# b = 34
# c = 94
# print(a+b+c)
# print(a+b+c/3)
# a = int(input("enter price"))
# b = int(input("enter discount"))
# discount = a*b/100
# final_price = a-discount
# print(final_price)
# a = float(input("enter temperature in celsius"))
# f = (a*9/5)+32
# print(f)
# a = 15
# b = 10 
# c = 20
# print(a>b and c>a)
# x = 25
# y = 30
# print(x<20 or y>=30)
# a = 10
# b = 20
# c = 10
# print(a==c and b!=c)
# x = 15
# print(x>=10 and x<=20 and x!=15)
# a = 5
# b = 10
# c = 15
# print((a<b or b>c) and c!=15)
# x = 15

# print(not (x > 10 and x < 20))

# a = 5
# b = 1
# c = 15

# print((a < b or b > c) and c != a)

# a = int(input("enter number"))
# if a>0:
#     print("positive number")
# else:
#     print("negative number")
# a = int(input("enter number"))
# if a%2==0:
#     print("even number")
# else:
#     print("odd number")
# a = int(input("enter age"))
# if a>=18:
#     print("eligible")
# else:
#     print("not eligible")
# a = int(input("first number"))
# b = int(input("second number"))
# if a>b:
#     print("a is greater")
# else:
#     print("b is greater")
# a = int(input("enter marks"))
# if a>=40:
#     print("pass")
# else:
#     print("fail")
# a = int(input("enter number"))
# if a == 0:
#     print("number is zero")
# else:
#     print("not zero")
# a = int(input("enter number"))
# if a%5==0:
#     print("divisible by 5")
# else:
#     print("not divisible by 5")
# a = int(input("enter age"))
# if a<5:
#     print("baby")
# elif a<13:
#     print("child")
# elif a<18:
#     print("teenager")
# else:
#     print("adult")
# category = (input("product category(electronics/food/clothing)"))
# days = int(input("days since purchase"))
# opened = input("product opened (yes/no)")
# if category == "electronics":
#     if days<=7:
#         if opened == "no":
#             print("return accepted")
#         else:
#             print("return demands on condition")
#     else:
#         print("return period expired")
# elif category == "clothing":
#     if days<=15:
#         if opened == "no":
#             print("return accepted")
#         else:
#             print("accepted with conditions")
#     else:
#         print("return period expired")
# elif category == "food":
#     print("food items cannot be returned")
# else:
#     print("invalid category")
# age = int(input("enter age"))

# if age>=18:
#     licensce = input("yes/no")
#     driving_test_passed = input("yes/no")

#     if licensce == "yes":
#         if driving_test_passed == "yes":
#             print("lisencse approved")
#         else:
#             print("retake test")
#     else:
#         print("get licensce first")
# else:
#     print("not eligible")
# plan = input("basic/premium")
# data = int(input("enter data usage"))
# auto_renewal = input("yes/no")
# if plan == "basic":
#     if data<=100:
#         print("499")
#     elif data>100:
#         if auto_renewal == "yes":
#             print("599")
#         else:
#             print("upgrade to premium")
# elif plan == "premium":
#     if data<=300:
#         if auto_renewal == "yes":
#             print("799")
#         else:
#             print("849")
#     else:
#         print("premium limit exceeded")

# guests = int(input("enter number of guest"))  
# table_type = input("noraml/private") 

# if table_type == "normal":
#     if guests<=6:
#         print("booking available")
#     else:
#         print("choose private table")
# else:
#     if guests<=10:
#         occasion = input("yes/no")
#         if occasion == "yes":
#             print("private table + decoration")
#         else:
#             print("private table booked")
#     else:
#         print("maximum 10 guest")
# percentage = int(input("enter percentage"))

# sports = input("yes/no")
# if percentage>=80:
#     income = int(input("enter family income in lpa"))
#     if income<=3:
#         print("full scholarship")
#     else:
#         if sports == "yes":
#             print("partial scholarship")
#         else:
#             print("no scholarship")
# elif percentage>=60 and percentage<=79:
#     if sports == "yes":
#         print("sports scholarship")
#     else:
#         print("no scholarship")
# else:
#     print("not eligible")
# balance = int(input("enter account balance"))
# transaction = int(input("enter transaction amount"))
# if balance>=transaction:
#     print("transaction approved")
# else:
#     print("insufficient amount")
# a = int(input("enter marks "))
# if a>=50:
#     print("pass")
# else: 
#     print("fail")
# a = int(input("enter password"))
# if a == "12345":
#     print("correct password")
# else:
#     print("incorrect password")
# a = int(input("enter n"))
# for i in range(1,1+a,1):
#     print(i)
# a = int(input("enter number"))
# for i in range(1,a+1,2):
#     print(i)
# a = "SHERIYANS IS COOL"
# for i in a:
#     print(i)
# a = "nature"
# for i in range(len(a)):
#     print(a[i])
# for i in range(1,21):
#     if i == 70:
#         print("break statement is executed")
#         break
#     print(i)
# else:
#     print("break statement is not executed")
# for i in range(1,21):
#     if i == 15:
#         continue
#     else:
#         print(i)
        
# a = int(input("enter table which you want"))
# for i in range(1,11):
#     print(f"{a}*{i}={a*i}")
# a = int(input("enter table"))
# for i in range(1,11):
#     print(f"{a}*{i}={a*i}")
# break pure loop ko hi break krdeta h lkn continue sirf us particular cheez kon skip krta hai then aange chle lgta hai
# if break chlega toh else ni chkega and if else chlega toh break ni chlega
# a = int(input("enter integer"))
# for i in range(1,a+1):
#     print("hellow")
# a = int(input("enter integer"))
# for i in range(1,1+a):
#     print(i)
# n = int(input("enter integer"))
# for i in range(n,0,-1):
#     print(i)
# n = int(input("enter table"))
# for i in range(1,11):
#     print(n*i)
# a = int(input("enter number-"))
# sum = 0
# for i in range(1,1+a):
#     sum = sum + i
# print(f"youe sum is {sum}")
# n = int(input("enter number"))
# sum = 0
# for i in range(1,1+n):
#     sum = sum + i
# print(f"your sum is{sum}")
# n = int(input("enter number-"))
# fact = 1
# for i in range(1,1+n):
#     fact = fact*i
# print(fact)
# n =int(input("enter number"))
# if n%2==0:
#     sum = 0
#     for i in range(2,1+n,2):
#         sum = sum + i
#     print(sum)
# else:
#     sum = 0
#     for i in range(1,1+n,2):
#         sum = sum + i
#     print(sum)
# n = int(input("enter number"))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i%2==0:
#         even = even +i
#     else:
#         odd = odd + i

# print(f"your sum of even and odd is{even},{odd}")
# n = int(input("enter factor you want-"))
# for i in range(1,1+n):
#     if n%i==0:
#         print(i)
# n = int(input("enter number"))
# sum = 0
# for i in range(1,n):
#     if n%i==0:
#         sum = sum +i
# if sum==n:
#     print("perfect number")
# else:
#     print("not a perfect number")
    
# n = int(input("enter number-"))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count = count +1
# if count == 2:
#     print("number is prime")
# else:
#     print("number is not prime")
# a = "sheriyans"
# b = ""
# for i in range(len(a)-1,-1,-1):
#     print(a[i])
#     b =  b + a[i]
# if b == a:
#     print("word is pallidrome")
# else:
#     print("word is not pallidrome")
a = 0
# while a<30:
#     a = a+1
#     print(a)
# n = int(input("enter number"))
# while n!=0:
#     print(n%10)
  # n= n//10
# n = int(input("enter number"))
# sum = 0
# while n!=0:
#     sum = sum + n%10
#     n = n//10
# print(sum)
#print the reverse of a number eg - 123
# n = int(input("enter number"))
# rev = 0
# while n!=0:
#     rev = rev*10 + n%10
#     n = n//10
# print(rev)
# n = int(input("enter number"))
# rev = 0
# tem = n
# while n!=0:
#     rev = rev*10 +n%10
#     n = n//10
# if rev == tem:
#     print('pallidrome')
# else:
#     print("not pallidrome")
# n= int(input("enter number"))
# sum = 0
# temp = n
# while n!=0:
#     z =n%10
    
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact*i
#     sum = sum + fact
#     n = n//10
# if sum == temp:
#     print("strong number")
# else: 
#     print("not a strong number")

# number guessing number game(1-100)

# import random
# num = random.randint(1,100)
# tries = 0
# while True:
#     tries +=1
    
#     guess = int(input("guess number between 1-100"))
#     if guess == num:
#         print(f"congratulations you won in {tries} tries")
#         break
#     elif guess>num:
#         print("go a bit lower")
#     else:
#         print("go a bit higher")
# n= int(input("enter number"))
# for i in range(1,n+1,1):
#    print(i)
# n = int(input("enter number"))
# for i in range(2,1+n,2):
#     print(i)
# n = int(input("enter number"))
# for i in range(1,n+1,2):
#     print(i)
# n = int(input("enter number"))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")
# n = int(input("enter number"))
# for i in range(n,n*10+1,n):
#     print(i)
# n = int(input("enter number"))
# for i in range(1,11):
#     print(-n*i)
# n = int(input("enter number"))
# for i in range(1,n+1):
#     print(i**2)
# n = int(input("enter N"))
# for i in range(5,n+1,5):
#     print(i)
# n = int(input("enter N"))
# count = 0
# for i in range(1,n+1):
#     if i%2==0:
#         count +=1
# print(count)
# n = int(input("enter number"))
# sum = 0
# for i in range(1,1+n):
#     if i%2==0:
#         sum = sum+i
# print(sum)
# n = int(input("enter number"))
# for i in range(n,0,-1):
#     if i%2==0:
#         print(i)
# s = "education"
# count =0
# for i in s:
#     if i in "aeiou":
#         count+=1
# print(count)
# number = 4,-2,9,-7,5
# count =0
# for i in number:
#     if i>0:
#         count+=1
# print(count)
# string = "banana"
# ch = "a"
# count =0
# for i in string:
#     if i == ch:
#         count +=1
# print(count)
# present = 0
# absent = 0
# for i in range(7):
#     status = input("enter p for present and A for absent")
#     if status == "p":
#         present+=1
#     elif status == "A":
#         absent+=1
# print("present days",present)
# print("absent days",absent)
# passed = 0
# failed = 0
# for i in range(10):
#     inspection = input("enter 1 if passed or enter 0 if failed")
#     if inspection =="1":
#         passed+=1
#     elif inspection=="0":
#         failed+=1
# print(passed)
# print(failed)
# total = 0
# count= 0
# for i in range(7):
#     savings = int(input("enter saving amounts"))
#     total+=savings
#     if savings >=500:
#         count+=1
# print(total)
# print(count)
# total = 0
# count = 0
# for i in range(7):
#     consumption = int(input("enter units"))
#     total+=consumption
#     if consumption>10:
#         count+=1
# print(total)
# print(count)
# present = 0
# for i in range(10):
#     enter = input("enter p for present and a for absent")
#     if enter == "p":
#         present+=1
# attendance = (present/10)*100
# if attendance>=75:
#     print("student has 75 or more attendance")
# else:
#     print("student has less attendance")
# n = int(input("enter number"))
# count = 0
# for i in range(1,1+n):
#     if i%3==0:
#         count+=1
# print(count)
        
# n = int(input("enter how many numbers"))
# largest = 0
# for i in range(n):
#     num = int(input("enter number"))
#     if num>largest:
#         largest = num
# print(largest)
# n = int(input("enter how many number you want to take"))
# total = 0
# for i in range(n):
#     num = int(input("enter number"))
#     total+=num
# average = total/n
# print(average)
    
# n = int(input("enter number"))
# total = 0
# for i in range(1,n):
#     if n%i ==0:
#         total+=i
# if total == n and n>1:
#     print("perfect number")
# else:
#     print("not a perfect number")
# n = int(input("enter number"))
# for i in range(1,n+1):
#     if i%10==0:
#         print(i)