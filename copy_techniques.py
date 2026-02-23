#shallow copy of list
# a=[1,2,3,4,5] #slicing
# b=a[0:]
# print(id(a))
# print(id(b))
# print(a)
# print(b)

# a=[1,2,3,4,5] #typecasting
# b=list(a)
# print(id(a))
# print(id(b))
# print(a)
# print(b)

# #shallow copy of list
# a=[1,2,3,4,5] #slicing
# b=a[:]
# print(id(a))
# print(id(b))
# b.append(99)
# print(b)
# print(a)
# b[2]=33
# print(b)
# print(a)

# a=[[1,2],[3,4]]
# b= a[:]
# print(id(a))
# print(id(b))
# b.append(99) #only b gets updated
# print(b)
# print(a)
# b[1][1]=33 #both a and b gets updated
# print(a)
# print(b)

# #deepcopy
# import copy
# a=[[1,2],[3,4]]
# b=copy.deepcopy(a)
# print(a)
# print(b)
# print(id(a))
# print(id(b))
