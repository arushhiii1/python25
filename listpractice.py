# a= [10,20,30,40,50]
# sum = 0
# average = 0
# for i in a:
#     sum = sum+ i
# average = sum/len(a)
# print(average)

# a = [10,20,30,60,50]
# max = a[0]
# index = 0
# for i in range(len(a)):
#     if a[i]> max:
#         max = a[i]
#         index = i
# print(max)
# print(index)

# a = [10,30,50,98,48]
# max = a[0]
# index = 0
# for i in range(len(a)):
#     if a[i]> max:
#         max = a[i]
#         index = i
# print(f"{max} and {index}")
# a = [10,0,45,69,98]
# max = a[0]
# max2 = a[0]
# index = 0
# index2= 0
# for i in range(len(a)):
#     if a[i]> max:
#         max2 = max
#         max = a[i]
#         index2 = index
#         index = i
#     elif a[i]>max2:
#         max2 = a[i]
#         index2 = i
# print(f"{max} at {index}")
# print(f"{max2} at {index2}")
# a = [34,78,2,56,97,23]
# for i in range(len(a)-1):
#     if a[i]<a[i+1]:
#         continue
#     else:
#         print("your list is not sorted")
#         break
# else:
#     print("your list is sorted")
# a =[10,20,30,40,50]
# for i in range(len(a)-1,0,-1):
#     a[i],a[i-1] = a[i-1],a[i]
# #     a[i],a[i+1] = a[i+1],a[i]
# print(a)
# a= [10,20,30,40,50]
# k = int(input("how many times you want to rotate"))
# for i in range(k):
#     for i in range(len(a)-1):
#         a[i],a[i+1] = a[i+1],a[i]
# print(a)
# a = [10,20,30,40,50]
# b = len(a)-1
# for i in range(len(a)//2):
#     a[i],a[b]=a[b],a[i]
#     b = b-1
# print(a)
"""
linear search
"""
# a =[2,43,6,5,34,4,43]
# search = 6
# for i in range(len(a)):
#     # if a[i]==search:
#         print(f"element founded at index {i}")
#         break
# else:
#     print("no such element exist")
"""
binary search
"""
# a =[11,12,13,45,67,89,98,100]
# search = 89
# start = 0
# last = len(a)-1
# mid = (start+last)//2
# while start<=last:
#     if a[mid]==search:
#         print(f"element found at index {mid}")
#         break
#     elif a[mid]>search:
#         last = mid-1
#         mid = (last + start)//2
#     elif a[mid]<search:
#         start = mid +1
#         mid = (start+last)//2
# else:
#     print("no such element exist")
"""
bubble sort
"""
# a = [24,1,87,34,888,38,23,17,20,56]
# for j in range(len(a)-1):
#     for i in range(len(a)-1-j):
#         if a[i]>a[i+1]:
#             a[i],a[i+1]=a[i+1],a[i]
# print(a)
"""
selection sort
"""
# a = [24,1,87,34,888,38,23,17,20,56]
# for i in range(len(a)-1):
#     j = i+1
#     min = i
#     for k in range(j,len(a)):
#         if a[min]>a[k]:
#             min = k
#     a[i],a[min]=a[min],a[i]
# print(a)
# n =int(input("enter number:"))
# while n>=10:
#     sum = 0

#     while n>0:
#         digit = n%10
#         sum = sum + digit
#         n =n//10
#     num = sum
# print(num)
num = 38

while num >= 10:
    sum = 0

    while num > 0:
        digit = num % 10
        sum = sum + digit
        num = num // 10

    num = sum

print(num)