# TASK 1: Write a program that takes a number from the user and prints whether it's
# positive, negative, or zero



a=int(input("Please Enter a Number :"))
if a>0:
    print(a," is postive number")

elif a<0:
    print(a," is negtive number")

else:
    print(a,"  is zero")


# TASK 2: Check whether a number is divisible by both 5 and 11
b=int(input("Enter a number :"))

if b%5==0 and b%11==0:
    print(b,"Divisible by both 5 and 11")

else:
    print(b,"Not Divisible by both 5 and 11 ")
