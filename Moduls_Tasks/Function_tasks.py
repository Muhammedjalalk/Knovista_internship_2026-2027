# TASK 1. Write a program to create a function Print even numbers between 1 and 50
def even_number(a):
    return a%2==0

for i in range(1,51):
    if even_number(i):
        print(i,end=" ")

# TASK 2. Print the multiplication table of a number.
def mul_table(a,i):
    return a*i
a=int(input("Enter number"))
for i in range(1,11):
        result=mul_table(a,i)
    
        print(result,)

# TASK 3. Calculate the sum of numbers from 1 to n.
def find_sum(sum,i):
    return sum+i

sum=0
n=int(input("Enter a number"))
for i in range(1,n+1):
     result=find_sum(sum,i)
     sum=result
print("Total sum",sum)

# TASK 4. Count vowels and consonants in a string
def count_letter(word):
    vowels=0
    consonants=0

    for char in word:
        if char in "aeiouAEIOU":
            vowels=vowels+1

        elif char.isalpha():
            consonants=consonants + 1

    return vowels, consonants

word=input("Enter a string: ")
result=count_letter(word)
print(result)


# TASK 5. Check if a string is a palindrome using a loop.
def palindrome(word):
     for i in range(len(word)):
          if word[i]!=word[-1]:
               return False
     return True 
word=input("Enter a string :")
result=palindrome(word)

if result:
     print("Palidrome")
else:
     print("Not palidrome")

# TASK 6. Write a program to create function calculation () such that it can accept two variables and
# calculate addition and subtraction. Also, it must return both addition and subtraction in a single
# return call
def calculation(a,b):
     addition = a + b
     subtraction = a - b
     return addition, subtraction
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
addition, subtraction = calculation(a, b)
print(f"After addition:{addition}, After subtraction:{subtraction}")
     
# TASK 7. Write a program to create a recursive function to calculate the sum of numbers from 0 to 10
def calculate_sum(n):
    if n==0:
        return 0
    else:
        return n+calculate_sum(n - 1)

result=calculate_sum(10)
print("Sum of numbers 0 to 10:",result)



# TASK 8. Write a Python function that accepts a string and counts the number of upper and lower
# case letters. 

def count_letters(text):
    upper=0
    lower=0
    for char in text:
        if char.isupper():
            upper+=1
        elif char.islower():
            lower+=1

    return upper,lower
text=input("Enter a string: ")
upper, lower = count_letters(text)
print(f"Uppercase letters: {upper}, Lowercase letters: {lower}")


# TASK 9. Write a Python function that takes a list and returns a new list with distinct elements from
# the first list
def distinct_elements(data):
    new_list=[]

    for i in data:
        if i not in new_list:
            new_list.append(i)

    return new_list
data=[1,4,4,20,20,12,56,78,20]
result=distinct_elements(data)
print("Original list:",data)
print("Distinct elements:",result)

# TASK 10. Write a Python function that takes a number as a parameter and checks whether the
# number is prime or not.
def check_prime(number):
    if number<= 1:
        return False

    for i in range(2,number):
        if number%i == 0:
            return False

    return True
number=int(input("Enter a number: "))
result=check_prime(number)
if result:
    print(f"{number} is a Prime number")
else:
    print(f"{number} is not a Prime number")