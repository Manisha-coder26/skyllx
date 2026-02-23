# lst=[1,2,3,4,5] #cubing elements in list
# cublt=[]
# for i in lst:
#     cublt.append(i**3)
# print(cublt)

# cublt2=[i**3 for i in lst] #optimising code
# print(cublt2)

# #for even numbers
# lst=[1,2,3,4,5,6,7,8,9,10]
# even=[i for i in lst if i%2==0] 
# print(even)

#input=[1,2,'a','b','skyllx']
#output=['a','b'] should be string and length of 1
# input=[1,2,'a','b','skyllx']
# for i in input:
#     if type(i)==str:
#         if len(i)==1:
#             print(i)
            
# input=[1,2,'a','b','skyllx']
# single=[i for i in input if type(i)==str and len(i)==1]
# print(single)

# #list comprehension to square an even number and cube an odd number
# lst=[1,2,3,4,5,6,7,8,9,10]
# a=[i**2 if i%2==0 else i**3 for i in lst]
# print(a)

# #accessing elements of list
# a=[1,2,3,4,5]
# for i in a:
#     print(i)

# #accesing elements and also printing its index
# a=[1,2,3,4,5]
# for i in a:
#      print(i,a.index(i))

# #one more method
# a=[1,2,3,4,5]
# for i,j in enumerate(a):
#     print(i,j)

# #without built in function
# a=[1,2,3,4,5]
# for i in range(len(a)):
#     print('index:',i,'element',a[i])

# #question
# a=[[1,2,],[3,4],[5,6]]
# for i,j in a:
#     print(i)
#     print(j)
    
# #sir approach
# a=[[1,2,],[3,4],[5,6]]
# for i in a:
#     for j in i:
#         print(j)

# #List Comparision #VERY IMPORTANT FROM HERE
# a=[10,20,30,40,50]
# b=[10,20,30,45,50]
# print(a==b)
# print(a>b)
# print(a<b)

# # #Reversing of List
# a=[1,2,3,4,5,6,7,8,9,10]
# b=a[::-1]
# print(b)

# #Sorting of list #HOMEWORK
# a=[10,40,20,70,30,80,50,100]
# for i in a:
#     j=i+1
#     for j in a:
#         if a[i]>a[j]:
#             blank=a[j]
#             a[j]=a[i]
#             a[i]=blank
# print(a)

# # Reversing and doing ascending or descending
# a=[10,40,20,70,30,80,50,100]
# res=sorted(a)
# print(res)
# res1=sorted(a, reverse = True)
# print(res1)

# #memebership check
# a=[10,20,30,40,50]
# for i in a:
#     if i ==20:
#         print(True)
        
#direct checking
a=[10,20,30,40,50]
print(20 in a)
print(10.2 in a)
       
