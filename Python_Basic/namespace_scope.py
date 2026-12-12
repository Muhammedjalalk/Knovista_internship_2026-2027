#nameSpace
# A namespace is a collections of names(identifiers) and their Corresponding  object value
# or a namespace like a dictionary that store  varible names and their value 

#Example

name="Muhammed Jalal"
age=23
course="Python Fullstack"

print(name)
print(age)
print(course)


#Type of namespace
#1.Built-in Namespace

#Python provides built-in names that  we can use directly

print("Hello")
print("python")
sum=([10,24,40])
max=([100,34,250,623])

#2.Global namespace->Varible create Outside functions belong to the globalspace.
name="Suhail"
def display():
    print(name)


display()



# 3.Localnamespace=>Varibles created outside a fuction belong to its local namespace.

def student():
    name="Arun"
    age=20
    place="Malappuram"

    print(name)
    print(age)
    print(place)

student()

#4. Enclosed Namespace->One Fuction inside the another function 
#the outer fuction creates a enclosing namespace for inner fuction 

def outer():
    name="Muhammed Jalal k"

    def inner():
        print(name)


    inner()


outer()

#Scope in python
#Scope define where a varible can accessed in a python program
#Example ->Global Scope
name="Arun"

def display():
    print(name)


display()
print(name)

#local-Scope

def display():
    age=23
    print(age)

display()
print(age)


#LEGB Rule in python
#L->Local
# Varible Declared inside the Current Function
def test():
    x=10

#E-Enclosed
# Varible Declared an outer function

def outer():
    x=10
    def inner():
        print(x)


#G-Global
# Varible declared at the module level

x=10

#B-Built-in

# Python's predefined names

print(len("Python Progarm"))


# Example LEGB Actions
x="Global"

def outer():
    x="Enclosed"


    def inner():
        x="Local"
        print(x)



    inner()

outer() #Python Find x in  the local scope first, so its print "Local"