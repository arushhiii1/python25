# d = {}
# print(type(d))
# dictionary


#1. annoted by {curly braces}
#2. dictionary is combination multiple keys:values
#d = {} #empty dictionary
# dictionary are mutable
# dictionart are hetrogeneous
# dictionary are ordered
# in dictinary keys will always be unique but value can be duplicated.



# d ={1:10, 2:20, 3:30}
# # print(d[1])
# d[3] = 100
# print(d)
# d= {1:10,2:20,3:30,4:40}
# d[5] = 50 # assignment creating a new key and assigning a value
# print(d)
# agr hum direct loop run krte hai dictionary pe toh we will get KEYS
# for i in d:
#     print(i,d[i])

# methods in dictionary.
#1. .keys to print only and only keys from dictionary
#2. .values
# to print values only
#d = {"a":1.0,"b":20, "c":30}
# print(d.keys())
# print(d.values())
# print(d.items())
# for key, value in d.items():
#     print(key,value)
#d.pop("c") # remove key and value from the dictionary
# print(d)

# .get()
# print(d.get("b","not found"))
# print(d.get(4,"not found"))

# .update - to merge two dictionary
# a = {"arushi":89,"sonam":78}
# b = {"harsh":76,"sneha":45}
# a.update(b)
# print(a)

#7. len() -> length of dictionary(total number of keys)
# d  = {1:10,2:20,3:30,4:40}
# print(len(d))

# print each key
d = {"ravi":80,"rohan":33,"devraj":100, "chirag":22,}
# for i in d:
#     print(i)
# print(d.keys())
# for key,value in d.items():
#     print(key)
# sum = 0
# for i in d.values():
#     sum+=i
# print(sum)

# for key,value in d.items():
#     if value>=80:
#         print(key,value)
# find and print the student with the highest marks using for loop
# highest = 0
# top = ""
# for key,value in d.items():
#     if value>highest:
#         highest = value
#         top = key
# print(highest)
# print(top)

# square = {}
# for i in range(1,6):
#     square[i] = i*i
# print(square)

# for i in d:
#     d[i] = d[i] + 5
# print(d)



    
