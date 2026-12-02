#What is Tuple 
# Tuple is a built-in data type in python that use to Store 
# Multiple item in single varible


my_tuple=(10,20,3,7,"apple",7.9)
print(tuple)


#Using Slicing 
print(my_tuple[2])

#Return last index element usign slicing

print(my_tuple[-1])

#Return specific Index
print(my_tuple[1:3])

#Using count()
my_tuple=(12,30,56)
print("Return Count:",my_tuple.count(30))


#view index()
print("Return specfic value index",my_tuple.index(56))


#Concatenation Two tuple

s1=(1,5,6,7)
print("Concatenation Two tuple",my_tuple+s1)

print("Multiple tuple two times",my_tuple*2)

#print max and min
print("Print max number",max(s1))
print("print min number",min(s1))


#Set is a built-in data type that Store Unique values

#Create set
my_set={10,20,25,40,}
print(my_set)

#Define set Constractor

my_set=set([10,20,50,98])
print(my_set)

#empty set
Empty=set()
print(Empty)
#Add value in a set
my_set.add(19)
print(my_set)


#Update set
my_set={23,40,40,100,300}
my_set.update("w","k")
print("After Updated set :",my_set)


#remove()
sample_set={10,20,25,40,20}
sample_set.remove(25)
print(sample_set) #Remove Sample
# sample_set.remove(2)
# print(sample_set) #Showing Key Error

#Using discard
sample_set.discard(5)
print(sample_set) #Return Set

#Using pop()
a1={10,30,40}
a1.pop()
print(a1)


#using Union (Return two Combine set)
b1={10,34,50}
b2={"apple","banana"}
print(b1.union(b2))

b3={20,56,78,10}
print(b1.union(b3))

#intersection(Return common elements)
print(b1.intersection(b3))



#create Dictionary
#what is dictionary
# A dictionary in python store data in key-value pairs,
# where each key is unique and must be immutable
# Dictionary Create using curly braces {} or dic fuction 

#create a Dictionary
my_dictionary={"name":"Arun","place":"Malappuram","age":"23"}
print(my_dictionary)

#Create a Dictionary using dict Function

my_dict=dict(name="jalal",place="Malappuram",age=20)
print(dict)

print(my_dictionary["name"])
print(my_dict["place"])

print(my_dict.get("addrass","Not Found"))
#Add key value in a dictionary
my_dict["gender"]="Male"
print(my_dict)

#update Dictionary
my_dict["age"]=40
print("After Update Dictionary",my_dict)


#Clear Dictionary
my_dict.clear()
# print("After Clear dict",my_dict)

#Remove specific key-value
my_dictionary.pop("age")
print(my_dictionary)


#del keyword
my_dictionary={"name":"Arun","place":"Malappuram","age":"23"}
# del my_dictionary["name"]
# print("After del keyword using",my_dictionary)
print("Return length",len(my_dictionary))
















