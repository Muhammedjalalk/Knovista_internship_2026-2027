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

