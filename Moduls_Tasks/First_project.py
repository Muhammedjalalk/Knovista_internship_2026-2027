import math

def addition(a,b):
    return a+b

def subtraction(a,b)
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b==0:
        print("Division by zero is not allowed in python")

    else:
        return a/b

def square_root(a):
    if a<0:
        # print("Error:Negtive numbers are not allowed ")
        print("Invalid Number")

    else:
        return math.sqrt(a)

def exponetition(a,b):
    return a**b


def sin(angle):
    radian=math.radians(angle)
    return math.sin(radian)

def cosine(angle):
    radain=math.radians(angle)
    return math.cos(radain)


def tangent(angle):
    radian=math.radians(angle)
    return math.tan(radian)

def logarithm(a):
    if a<0:
        print("Invalid Input")

    else:
        return math.log10(a)



while True:
    print("Welcome to Scientfic Calculator")

while True:
    print("=====SCIENTIFIC CALCULATOR======")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Square")
    print("6.Exponentiation")
    print("7.sine")
    print("8.Cosine")
    print("9.Tangent")
    print("10.Logarithm")
    print("0.Exit")
    
    
    choice=int(input("Enter a number:"))

if choice==1:
    a=float(input("Enter first number"))
    b=float(input("Enter second number"))
    result=addition(a,b)
    print("Result",result)

elif choice==2:
    a=float(input("Enter first number"))
    b=float(input("Enter second number"))
    result=subtraction(a,b)
    print("Result :",result)

elif choice==3:
    a=float(input("Enter first number"))
    b=float(input("Enter second number"))

elif choice==4:
    a=float(input("Enter base:"))
    b=float(input("Enter exponent:"))
    result=exponetition(a,b)
    print("Result:",result)

elif choice==7:
    angle=float(int(input("Enter angle in degrees:")))
    result=sin(angle)
    print("Result",result)


elif choice==8:
    angle=float(int(input("Enter angle in degrees:")))
    result=cosine(angle)
    print("Result",result)

elif choice==9:
    angle=float(int(input("Enter angle in degree:")))
    result=tangent(angle)
    print("Result",result)

elif choice==10:
    a=float(int(input("Enter angle in de:")))
    result=sin(a)
    print("Result",result)
    


