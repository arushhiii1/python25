name = "Harsh"
# everything inside a string has a unique code and to find that you have to use 
#ord() function
print(ord("B"))

#indexing
#every element inside your string 
#can be accesed using index
# there are two types of indexing
#one is positive starting from 0
#and one is negative starting from -1

s = "Robot 922"

print(s[2],s[-4])

#slicing
#whenever you want to extract a portion
#of your string you can use slicing there
#are 3 points in slicing [start,stop,step]
#and these three points take index value of your string
a = "ROBOT 922"
print(a[6:9:1])
print(a[0:5:1])
#default values of slicing
print (a[::])
#type conversion
#1) int(), float(), str(), bool()