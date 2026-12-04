# sets 
#1. Sets are annoted by {} or set()
# empty {} -> dict but {1,2,3,4} -->  set.
# sets are hetrogeneous
# sets is a collection of unique items
# sets are unordered
# as sets dont have indexing we cannot replace any value
# no duplicate values are allowed

"""
s = {1,2,3,4}
#s = set() empty set
print(type(s))

s = [1,2,3,4,3,4,4,5,6,6]
print(set(s))
"""
#METHODS OF SET
#1 .add() -> to add  any element in a set
s = {1,1,2,5}
# s.add(4)
# print(s)

#2 .remove -> remove any element from the set  if element not present in set it will raise key error
# s.remove(1)
# print(s)

#3 .discard() -> if element is not present in the set it will not raise any error.
# s.discard(6)
# print(s)

"""
SET OPERATIONS...
1. UNION -> merge both the sets.
2. INTERSECTION -> common elements
3. DIFFERENCE -> ese elements jo  ek set but dusre mai nhi.
4. SYMMETRIC DIFFERENCE -> common elements remove kr deta hai
"""
# s1 = {1,2,3,4,5}
# s2 = {4,5,6,7,8}
# print(s1.union(s2))
# print(s1.intersection(s2))
# print(s1.difference(s2))
# print(s2.difference(s1))
# print(s1.symmetric_difference(s2))

# print(f"UNION -> {s1|s2}")
# print(f" INTERSECTION -> {s1&s2}") #& AND
# print(f"SYMMETRIC -> {s1^s2}")
# print(f"DIFFERENCE -> {s1-s2}")

# s1 = frozenset([1,2,3,4,5]) # it will freeeze the set and does not add or remove any element inside it

# s1.add(6)
# print(s1)


