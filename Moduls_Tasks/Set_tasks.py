# TASK1: Find Union of Two Sets
a={4,10,34,12,60,36}
b={34,67,90,12,45}
new_set=a.union(b)
print(new_set)

# TASK2: Intersection of Two Sets
set_1={10,45,60,24,17}
set_2={40,90,20,37,26,60,10}
intersection_set=set_1.intersection(set_2)
print(intersection_set)


# TASK3: Remove Duplicates from List using Set
nums=[1,2,2,3,4,4]
new_set=set(nums)
print(new_set)

# TASK4: Count Unique Elements
data=[1,2,2,3,3,3,4]
new_set=set(data)
print(len(new_set))

# TASK5: Common Elements in Multiple Sets
data_1={1,2,3}
data_2={2,3,4}
data_3={3,2,4}
new_data=data_1.intersection(data_2)
data_d=new_data.intersection(data_3)
print(data_d)




