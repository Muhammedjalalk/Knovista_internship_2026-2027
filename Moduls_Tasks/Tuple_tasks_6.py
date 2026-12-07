# TASK 1: Write a Python program to replace an element at a specific index in a tuple

tuple_1=(12,3,4,67,23,12)
t1=list(tuple_1)
t1[3]=100
new_tuple=tuple(t1)
print(new_tuple)
tuple_1=(12,3,4,67,23,12)

#without using building fuctions
tuple_1=(12,3,4,67,23,12)
new_tuple=()
for index,num in enumerate(tuple_1):
    if index==3:
        new_tuple=new_tuple+(100,)
    else:
        new_tuple=new_tuple+(num,)
print("After new Tuple :",new_tuple)
    
# TASK 2: Write a python program to find the pairs with the given sum .
# numbers = (1, 3, 5, 2, 4, 6)
# target = 7

numbers = (1, 3, 5, 2, 4, 6)
target = 7
pair=[]
for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[i]+numbers[j]==target:
            pair.append((numbers[i],numbers[j]))

print("Final Pairs",pair)


# TASK 3: Given a tuple of tuples ((1, 'a'), (2, 'b'), (3, 'a')), write a program to filter out all items
# where the second value is 'a'.

tuple_2=((1,'a'),(2,'b'),(3,'a'))
result=[]
for i in tuple_2:
    if i[1]!="a":
        result.append(i)
print(result)
        

#  Remove an element from a tuple at a given index.
list_3=(23,4,78,12,45)
index=3
new_list=list(list_3)
# print(new_list)
new_list.pop(3)
# print(new_list)
new_tuple=tuple(new_list)
print(new_tuple)


