# a={}
# print (type(a)) #by default flower braces =dict in python

# a=set()
# print(a)
# print(type(a))

# we can only add tupule inside set not list/dict/set
#cannot have duplicates

# S1={1,2,3,4}
# S2={3,4,5,6}

# #UNION
# print(S1|S2)
# print(S1.union(S2))

# #COMMON ELEMENTS
# print(S1&S2)
# print(S1.intersection(S2))

# #DIFFERENCE
# print(S1-S2)
# print(S1.difference(S2))

# #SYMMEETRIC DIFFERENCE
# print(S1^S2)
# print(S1.symmetric_difference(S2))

# # SUPERSET AND SUBSET
# S1={1,2,3,4,5,6}
# S2={1,2,3}

# print(S1>=S2) #issuperset
# print(S1.issubset(S2)) #<=

# # set functions
# S={1,2,3,4,5,6}
# S.add(6)
# print(S)

# S.remove(7) #throws error
# print(S)
# S.discard(7) #doesn't throw error

# #making set immutable - frozen set
# S1=frozenset({1,2,3,4,5})
# print(type(S1))

# S={1,2,3,4,5}
# B=set()
# for i in S:
#     B.add(i**2)
# print(B)

# #Lambda functions
# S={1,2,3,4,5}
# sem={i**2 for i in S}
# print(sem)

# S={1,2,3,4,5}
# B=set()
# for i in S:
#     if i%2==0:
#         B.add(i**2)
#     else:
#         B.add(i**3)
# print(B)

# #Lambda functions
# S={1,2,3,4,5}
# hi={i**2 if i%2==0 else i**3 for i in S}
# print(hi)

# S={1,2,3,4,5,6}
# h={i if i%2==0 else '#' for i in S}
# print(h) #only one hash in output because set doesn't allow duplicates

# S1={1,2,3,4,5,6}
# S2={3,4,5,7,8,9 }
# S=S1&S2
# B=set()
# for i in S:
#     B.add(i**2)
# print(B)





