s=10
c=12
print(s-c)


#write Python Program to Print "Hello,Knovista"

a="Hello,Knovista"
print(a)


#Write Program that takes your names as input  and "Hello,[name]"

name=input("Please Enter your name: ")
print("Hello",name)
print(f"Hello,{name}")

#Varible Decleration

d=10
x=y=34
print(x)
print(y)
print(d)

#Multi varible assign Example
p,q,r=30,"Hello",40.5
print(q)

#Find data type of a varible
c="Hello"
print(type(c))
k=4.6
print(type(k))


#String Operations
#Concantenation
s="Welcome Friends"
z="Hello"
result=s+" "+z
print(result)
#Multiplication
print(result*3)


#string upper cause
v1="Welcome hi "
print(v1.upper())

#using strip()
#Remove  whitespace
print(v1.strip())    

#string using Replace Fuction
print(v1.replace("hi","friends"))


#split string 
print(v1.split())


#Find a specific String
g1="Welcome to python programe"
print(g1.find("to"))


#Formatting String
name="suhail"
age=34
print(f"My name is {name} and Iam {age} years old.")

#Other method
print("My name is {} and Iam {} years old.".format(name,age))
#find length of string 
print(len(name))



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

























