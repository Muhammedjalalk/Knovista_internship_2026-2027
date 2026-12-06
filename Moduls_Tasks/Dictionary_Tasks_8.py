# TASK 1: Count the frequency of elements in a list using a dictionary
data=[1,2,2,3,4,4,4,5]
frequency={}
for elements in data:
    if elements in frequency:
        frequency[elements]=frequency[elements]+1

    else:
        frequency[elements]=1

print(frequency)
# TASK 2: Swap keys and values in a dictionary
# Input: original = {'a': 1, 'b': 2, 'c': 3}
original = {'a': 1, 'b': 2, 'c': 3}
new_dict={}
for key,value in original.items():
    new_dict[value]=key
print("After Swaping",new_dict)


# TASK4: Count Unique Elements
# Input: data = [1, 2, 2, 3, 3, 3, 4]
data = [1, 2, 2, 3, 3, 3, 4]
unique={}
for i in data:
    if i not in unique:
        unique[i]=True
print("After Counting :",len(unique))








