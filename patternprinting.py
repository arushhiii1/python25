# for i in range(3):
#     for j in range(5):
#         print("*", end = "")
#     print()
# l =5
# b =7
# for i in range(l):
#     for j in range(b):
#         print("*",end = "")
#     print()
#n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*", end= "")
#     print()
# n =5
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*", end= "")
#     print()

# n = 5
# for i in range(1,n+1):
#     for j in range(1, n-i+1+1):
#         print("*", end ="")
#     print()
# n = 5
# 
# n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(" ",end = "")
#     for k in range(1,n+1):
#         print("*", end = "")
#     print()
# n = 5
# for i in range(1,n+1):
#     for j in range(1,n-i+1+1):
#         print(" ",end = "")
#     for k in range(1,n+1):
#         print("*", end = "")
#     print()
# n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(" ",end = "")
#     for k in range(1,n+1):
#         print("*", end = "")
#     print()
# for i in range(1,n):
#     for j in range(1,n-i+1):
#         print(" ",end = "")
#     for k in range(1,n+1):
#         print("*", end = "")
#     print()
# n = 5
# for i in range(1,n+1):
#     #for space
#     for j in range(1,n-i+1):
#         print(" ", end = "")
#     for k in range(1,i+1):
#         print("*", end = "")
#     print()
n= 5
for i in range(1,n+1):
    #for space
    for j in range(1,i-1+1):
        print(" ", end = "")
    for k in range(1,n-i+1+1):
        print("*", end = "")
    print()