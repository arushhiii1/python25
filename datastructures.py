# a = [34,12,89,45,67,12,78,23]

#list

#1) () -> tuples
#2) [] -> list
#3) {} -> set,dictionary

# a = []
# print(type(a))

#hetrogeneous nature - you can store  multiple data types eg:-
# a = ["arushi",28,True,12.2,print()]

#indexing - same as string

#mutable nature - you can change any value of your list
# l = [10,20,30,40,50]
# print(l[1:4])

# l[0] = 100
# print(l)

#loops on list:
# l = [10,27,30,45,50]
# loop on values
# for i in l:
#     if i%2==0:
#         print(i)
#loops on index:

# for i in range(len(l)):
#     print(f"{i}-> {l[i]}")

#list methods
# l =[]
# l.append()
# print(dir(list))

# l = [10,20,30]
# l.append(40)
# print(l)
# a = [1,1,1,2,2,1,2,1,2]
# print(a.count(1))
# # a.extend([10,20,30,40])
# # print(a)
# a.extend(range(10))
# print(a)
# a.insert(0,"hello")
# print(a)
# a = [10,20,30]
# popped = a.pop(1)
# print(a)
# print(popped)
# a.reverse()
# print(a)
# a = [19,34,65,7,2,56,89]
# a.sort(reverse = False)
# print(a)

a = [10,20,30,40,50,60,70,80,90,100]

# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)
temp = len(a)-1
for i in range(0,len(a)-1//2):
    a[i],a[temp]=a[temp],a[i]
    temp = temp-1
print(a)

