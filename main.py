# Write a program to perform the following operations: 1. Create a tuple with 
# different datatypes 2. Create another tuple of integers 3. Create a new tuple 
# by adding 9 to the previous tuple 
# 4. Count the occurrences of an element in the tuple 
# 5. Perform slicing on the tuple
a=tuple((3,46,"cat",100,False,51))
b=tuple((1,2,-3,4,7,10,-19,2))
c=(b+(9,))
print(c)
print(b.count(2))
print(a[2:5])