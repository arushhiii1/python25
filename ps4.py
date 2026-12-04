# Given a dictionary containing numbers, find the largest value without using max().

# Example:
# d= {'a': 10, 'b': 25, 'c': 15, 'd': 40}
# # Output: 40
# largest = 0
# for key,values in d.items():
#     if values>largest:
#         largest = values
# print(largest)

# Given a dictionary containing numbers, find the smallest value without using min().

# Example:
# d = {'a': 10, 'b': 25, 'c': 5, 'd': 40}
# # Output: 5
# smallest = 99
# for key,values in d.items():
#     if values<smallest:
#         smallest = values
# print(smallest)

# Count Even and Odd Values
# Count how many values in a dictionary are even and how many are odd.

# Example:
# d= {'a': 10, 'b': 15, 'c': 20, 'd': 7}
# even = 0
# odd=0
# for key,values in d.items():
#     if values%2==0:
#         even+=1
        
#     else:
#         odd+=1
# print(even)
# print(odd)


# ind the sum of all even values present in a dictionary.

# Example:
# d= {'a': 10, 'b': 15, 'c': 20, 'd': 7}
# # Output: 30
# sum = 0
# for key,value in d.items():
#     if value%2==0:
#         sum = sum + value
# print(sum)

# Given a dictionary and a value, find the key associated with that value.

# Example:
# d= {'a': 10, 'b': 20, 'c': 30}
# # Value: 20
# # Output: b
# for key,value in d.items():
#     if value == 20:
#         print(key)

# Update All Values
# Increase every value in a dictionary by 5.

# Example:
# d= {'a': 10, 'b': 20, 'c': 30}
# # Output: {'a': 15, 'b': 25, 'c': 35
# for i in d:
#     d[i] = d[i] + 5
# print(d)

# ount Values Greater Than a Number
# Count how many dictionary values are greater than a given number.

# Example:
# d={'a': 10, 'b': 25, 'c': 15, 'd': 40}
# # Number: 20
# # Output: 2
# number = 20
# count = 0
# for key,value in d.items():
#     if value>number:
#         count+=1
# print(count)

# reate a Dictionary from Two Lists
# Given two lists, create a dictionary where the first list contains keys
# and the second list contains values.

# Example:
# Keys: ['a', 'b', 'c']
# Values: [10, 20, 30]

# Output:
# {'a': 10, 'b': 20, 'c': 30}
# d = {}
# keys = ["a","b","c"]
# values = [10,20,30]
# for i in range(len(keys)):
#     d[keys[i]] = values[i]
# print(d)

# Count Values Equal to a Given Number
# Given a dictionary and a number, count how many times that number
# appears as a value in the dictionary.

# Example:
# d= {'a': 10, 'b': 20, 'c': 10, 'd': 30}
# # Number: 10
# # Output: 2
# number = 10
# count = 0
# for key,value in d.items():
#     if value == number:
#         count +=1
# print(count)

# Count Positive and Negative Values
# Given a dictionary containing numbers, count how many values are
# positive and how many are negative.

# Example:
# d= {'a': 10, 'b': -5, 'c': 20, 'd': -8, 'e': 7}

# positive = 0
# negative = 0
# for key,value in d.items():
#     if value > 0:
#         positive+=1
#     else:
#         negative +=1
# print(positive)
# print(negative)

# d ={'a': 10, 'b': 20, 'c': 30}
# sum = 0
# for key,value in d.items():
#     sum = sum + value
# print(sum)

