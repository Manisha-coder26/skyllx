#program to filter
list=[1,2,3,4,5,6,7,8,9,10]
even_lst=[]
def filist_arr(lst): #define function and pass list to be filtered
    for i in lst:
        if i%2==0:
            even_lst.append(i) #add elements into list
filist_arr(list)     #function call
print(even_lst)

#write above program in lambda function  REVIEW
list1=[1,2,3,4,5,6,7,8,9,10]
even=list(filter(lambda a:a%2==0,list1))
print (even)

#map function
lst=[1,2,3,4,5,6,7,8,9,10]
res=list(map(lambda i:i**2,lst))
print(res)

#reduce function written in longer form
lst=[1,2,3,4,5]
def red_lst(lst):
    s=0
    for i in lst:
        s=s+i
    return s
res=red_lst(lst)
print(res)

#reduce function
from functools import reduce #import library
lst=[1,2,3,4,5,6]
res =reduce(lambda x,y:x+y,lst) #one variable to store sum and the other to iterate
print(res)
