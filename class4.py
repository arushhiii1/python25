#comparison operators
#(==, > ,< , >= , <= , !=)
a=12
b= 12
c= 14

print(a==b) #left side and right side must be equal

print(12.5>12) # it can compare two datatype
print("ABC"<"ABD") #strings compare on the basis of unique codes
print(12==12) #true
print(13.4>78) # false
print(bool("")==False)
#string and integer cannot be compared
#when you want to get a single result out of multiple 
# comparisons you must have to use logical operators
#(and, or, not)
print(c>a,c>b) # -> multiple results -> true,true
print (c>a and c>b)
# and logical operators says it all the comparisons mut be true
print(12==12 and 45!=23 and 60>50 and 34!=34) #false

#or logical operators says out of all the comparisons 
# any one must  be true
print (12==45 or 45==67 or 23==23)#true

#not logical operators converts True -> false and 
#  false->true

print(not 12==12)

print((12==45 or 23==45 or not 12!=12) and ((bool(34) and 34==34)))