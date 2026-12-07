# 1. Print all even numbers from 1 to 100
for i in range(0,101,2):
    print(i,end=" ")

#2.Print the multiplication table of a given number (e.g., input 5 → 5 × 1 to 5 × 10)
number=int(input("Enter the number : "))
result=0
for i in range(1,11):
    result=i* number
    print(f"{number} x{i} = ",result)

# 3.Calculate the factorial of a number
num=int(input("Enter the number :")) #choice
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print("Factorial :",factorial)


# 4. Print all odd numbers between two given numbers.example 10 to 100
num1=int(input("Please Enter the first number"))
num2=int(input("Please Enter the Ending number"))
for i in range(num1,num2+1):
    if i%2!=0:
        print(i,end=" ")

# 5. Print the squares of numbers from 1 to 10
result=0
for i in range(1,11):
    result=i**2
    print(result)


# 6. Count how many times a specific character appears in a string.
word="High Level Language"
character="e"
count=0
for char in word:
    if char==character:
        count+=1
print("Number of Character Exited :",count)
     
# 7. Find the sum of all elements in a list
numbers=[12,3,4,78,100,342,657]
total=0
for num in numbers:
    total+=num
print("Sum of all elements in a list",sum)

# 8. Print Floyd’s Triangle Pattern:
number=1
num1=5
for i in range(1,num1+1):
    for j in range(i):
        print(number,end=" ")

        number+=1
    print()


# 9. . Right-Aligned Number Triangle
num=5
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")

    for j in range(i):
        print(i,end=" ")
    print()


#10. Pyramid Pattern
num=5
for i in range(1,num+1):
    for j in range(num-i):
        print(" ",end=" ")

    for j in range(1,i+1):
        print(j,end=" ")
    print()