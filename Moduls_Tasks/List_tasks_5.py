# TASK 1. Write a Python program to remove duplicates from a list without using the set data
# structure.Your solution should preserve the original order of elements as they appear in the
# input list.

sample=[19,20,45,67,52,20]
unique=[]
for i in sample:
    if i not in unique:
        unique.append(i)

print("Final Unique values",unique)



# TASK 2. Write a Python program to find all pairs of numbers in a list that add up to a given
# target sum.


numbers=[2,4,3,5,7]
target=7
pair=[]
sum=0
for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            pair.append((numbers[i],numbers[j]))
print("After Pairs",pair)

# TASK 3. Write a Python program to flatten a nested list (a list of lists) into a single list. 
list_1=[[1,2],[3,4],[5]]
new_list=[]
for i in list_1:
    for j in i:
        new_list.append(j)

print(new_list)


# TASK 4. Write a Python program to find the second largest element in a list of integers. 
numbers=[10,20,23,110,340,25]
largest=0
second_largest=0
for num in numbers:
    if num>largest:
        second_largest=largest
        largest=num

    else:
        if num!=largest and num>second_largest:
            second_largest=num

print(second_largest)

# TASK 5. Write a Python program to find the common elements between two lists. Avoid using
list_1=[1,2,3]
list_2=[2,3,4]
join=[]
for i in range(0,len(list_1)):
    for j in range(0,len(list_2)):
        if list_1[i]==list_2[j]:
            join.append((list_1[i]))

print(join)

# TASK 6. Write a Python program to replace all negative numbers in a list with 0.
numbers=[1,-2,3,-4]
new_list=[]
for i in numbers:
    if i<0:
        new_list.append(0)
    else:
        new_list.append(i)
print(new_list)

# TASK 7. Write a Python program to count the number of odd numbers, even numbers, and
# zeros in a list. 
list_1=[12,31,10,15,9,0]
even_count=0
odd_count=0
zero_count=0
for num in list_1:
    if  num==0:
        zero_count+=1
    elif num%2==0:
        even_count+=1
   
    else:
        odd_count+=1

print("Even Count",even_count)
print("Odd Count",odd_count)
print("Zero Count",zero_count)
        
# TASK 8. Write a Python program to merge two lists alternately. If one list is longer, append the
# remaining elements to the end.
list_1= ['a', 'b', 'c']
list_2=[1, 2, 3, 4]
result=[]
for i in range(len(list_1)):
    if list_1[i] and list_2:
        result.append(list_1[i])
        result.append(list_2[i])

    for i in range(len(list_1,),len(list_2)):
        result.append(list_2[i])
print(result)
# TASK 9. Write a Python program to find all unique elements in a list.
list_3=[1, 2, 2, 3, 4, 4, 5]
unique=[]
for num in list_3:
    if list_3.count(num)==1:

        unique.append(num)
print(unique)


# TASK 10. Write a Python program to find the longest word in a list of strings.
list_4=['apple', 'banana', 'cherry', 'kiwi']
longest_list=[0]
for num in list_4:
    if len(num)>len(longest_list):
        longest_list=num

print(longest_list)

# TASK 11. Write a Python program to find the first non-repeating element in a list.
list_5=[4, 5, 6, 7, 8, 5, 6]
for num in list_5:
    if list_5.count(num)==1:
        print(num)
        break

# TASK 12. Write a Python program to find the element that occurs an odd number of times in a
# list. 
list_6= [1, 2, 3, 2, 3, 3, 1]
for num in list_6:
    if list_6.count(num)%2!=0:
        print(num)
        break








    




    
 

    
    