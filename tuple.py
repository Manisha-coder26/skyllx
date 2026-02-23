#Creation of tuple

# #Singleton tuple
# a=(0,) #, must be given for it to be tuple
# print(a)
# print(type(a))

# #tuple -packing
# a=10,
# b=10,20,30,40,50
# print(type(a))
# print(b)
# print(type(b))

# #tuple unpacking
# tup1=10,20,30,40,50
# a,b,c,d,e=tup1
# a,_,c,_,e= tup1
# print(a,c,e)

# #accesising elements in a tuple
# a=(10,20,30,40,50)
# print(a[0])
# print(a[-1])
# print(a[2])

# #some functions carried out on a tuple
# b=((10,20),[30,40],{50,60},{1:'a',2:'b'},90) #heterogenous tuple
# print(b[0][0])
# print(b[1][0])
# print(b[2].pop())

# #Accesing elements
# tup=((10,20),(30,40))
# for i in tup:
#     for j in i:
#         print(j)

# # to print index 2 methods
# #method 1 - enumerate
# tup=(10,20,30,40,50)
# for i,j in enumerate(tup):
#     print('index: ',i,' value: ',j)

# #method 2 - range function
# tup=(10,20,30,40,50)
# for i in range(5):
#     print('index: ',i,'value: ',tup[i])

# tuple cannot be updated - whole can be created or deleted

# #concatenation can be done using plus operator
# a=1,2,3
# b=4,5,6
# c=a+b
# print(c)
# print(type(c))

# #TUPLE SLICING
# tup=(10,20,30,40,50,60,70,80,90,100)
# tup1=tup[2:6]
# tup2=tup[:5]
# tup3=tup[-4:]
# tup4=tup[::-1] #printing reverse
# print(tup1,tup2,tup3,tup4)




    