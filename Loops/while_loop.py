# TASK 1. Print numbers from 10 down to 1
count=10
while count>=1:
    print(count)
    count-=1


# TASK 2. Calculate the sum of digits of a number (e.g., 123 → 1 + 2 + 3 = 6)
number=int(input("Enter a number :"))
total=0
while number>0:  
    digit=number%10 
    total+=digit
    number=number//10 
print("Sum of Number :",total)

# TASK 3. Reverse a number (e.g., 456 → 654).
number=int(input("Enter a number or digits:"))
reverse=0
while number>0:
    b=number%10
    reverse=reverse *10+b
    number=number//10
print(reverse)

# TASK 4. Check if a number is a palindrome. 121
number_1=int(input("Enter a number :"))
reverse_number=0
original=number_1
while number_1>0:
    d=number_1%10
    reverse_number=reverse_number*10+d
    number_1=number_1//10

    if original==reverse_number:
        print("Number is Palidrome")
    else:
        print("Number Not Palidrome")



# TASK 5. Create a simple login system that keeps asking until correct credentials are given.
original_username='MuhammedJalalk'
original_password="Jalal12@"
user_name=(input("Please Enter user name"))
password=(input("Please Enter your password"))

while user_name !=original_username or password!=original_password:
    print("Incorrect credentials. Please try again.")

    user_name=(input("Please Enter user name :"))
    password=(input("Please Enter your password :"))

    print("Login Sucessfully")


# TASK 6. Count the number of digits in an integer.
number=int(input("Enter a numbers :"))
count=0
while number>0:
    number=number//10
    count+=1
print(count)

# TASK 7. Find the largest digit in a number.
number=int(input("Enter a numbers :"))
largest=0
while number>0:
    q=number%10
    number=number//10

    if q>largest:
        largest=q
print("largest number",largest)


# TASK 8. Print the Fibonacci series up to n terms
number=int(input("Enter a numbers :"))
a=0
b=1
count=0
c=a+b
while count<number:
    print(a,end=" ")

    c=a+b
    a=b
    b=c

    count+=1




    


    








    



