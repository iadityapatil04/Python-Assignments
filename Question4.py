import sys
a = 10
b = 10.5
c = "Hello"
d = [10,20,30]
print("Size of Integer:", sys.getsizeof(a),"byte")
print("Size of Float:", sys.getsizeof(b),"bytes")
print("Size of String:", sys.getsizeof(c),"bytes")
print("Size of List:", sys.getsizeof(d),"bytes")

#Explanation:
#getsizeof() returns the memory size of an object in bytes
#Different Data types Different Memory
#becuase they stoaring and managing data differently