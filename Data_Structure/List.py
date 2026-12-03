
#A list is an orderd Collection used to store  multiple item in av varible
#List is immutable 
#create list and add
my_list=[10,20,30,35,"apple",3,5]
my_list.insert(1,"banana") #insert using position based
print(my_list)

my_list.remove("apple")
print(my_list)


#remove value using pop
my_list.pop(3)
#  if pop using without index when only Remove last elements
print(my_list)

#len using Return length of list
print(len(my_list))



#List Slicing 
second_list=[12,40,50,"banana","Orange"]
d1=second_list[1:3]
print(d1)

#list sorting using sort()
third_list=[12,34,2,4]
third_list.sort()
print(third_list)

#Reverse
re=sorted(third_list,reverse=True)
print(re)

