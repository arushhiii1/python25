# print reverse element in reverse order
# reverse the list using pointer approach
#example
# arr = [10,20,30,40,50]
# n = len(arr)
# for i in range(0,n//2):
#     arr[i],arr[n-i-1] = arr[n-i-1],arr[i]
# print(arr)

#print positive and negative elements separately,ignore zero
# list = [10,-5,20,-3,0,8]
# print("positive:")
# for i in list:
#     if i>0:
#         print(f"{i}")
# print("negative:")
# for i in list:
#     if i<0:
#         print(f"{i}")
# list = [10,20,30,40]
# n = len(list)
# sum = 0
# for i in list:
#     sum = sum + i
# print(sum//n)
arr = [2,96,69,77,145,20]
largest = arr[0]
index = 0
for i in range (len(arr)):
    elem = arr[i]
    if elem>largest:
        largest = elem
        index = i
print(f"{largest} and it's {index}" )
