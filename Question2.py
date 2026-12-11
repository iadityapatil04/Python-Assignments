#First Example - Integer Variable
a = 10
b = 10
print("First example :")
print("value of a:")
print("value of b:")
print(id(a))
print(id(b))
print("Both objects same?", a is b)

#Second Example: List Variables

a = [10]
b = [10]

print("\nsecond Example:")
print("value of a:")
print("value of b:")
print(id(a))
print(id(b))
print("Both objects same?", a is b)

#Explanation:
#Integer variables may refer to same object
#Two saparately created list are different objects