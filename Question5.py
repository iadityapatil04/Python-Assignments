a = 10
b = 10
print(id(a) == id(b))

#output
#true
#Explanation
#Python commonly reuse small integer object
#Both variable may refer to the same
#as a result, id(a) and id(b) are equal so,the comparison returns = True