# TASK 1: Write a Python program to filter a list of integers using Lambda. 
num=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
even=list(filter(lambda x:x%2==0,num))
print("Eeven number from list",even)
odd=list(filter(lambda x:x%2!=0,num))
print("Odd number from above list",odd)


# # TASK 2: Write a Python program to find if a given string starts with a given character
# # using Lambda.
word=input("Please Enter a word :")
character=input("Enter a Character")
check=lambda word,character:word.startswith(character)
result=check(word,character)
print(result)

# # TASK 3: Write a Python program to find the intersection of two given arrays using
# # Lambda. 
array_1=[3,5,4,7,6,8,12,]
array_2=[20,3,4,15,306,7,6]
check=lambda x:x in array_2
common=list(filter(check,array_1))
print(common)

# # TASK 4: Write a Python program to find numbers divisible by nineteen or thirteen
# # from a list of numbers using Lambda.
# # Original list: [19, 65, 57, 39, 152, 639, 121, 44, 90, 190]
list_number= [19, 65, 57, 39, 152, 639, 121, 44, 90, 190]
check=lambda x:x%19==0 or x%13==0
result=list(filter(check,list_number))
print(result)



       
#Student Mark Management System (Real time Example1)
students={"Rehul":85,"Arun":32,"Anu":92,"John":25,"Priya":65,"Ali":40}
passed_students=[]
failed_students=[]
highest_mark=0
total_passed=0
total_failed=0
for name,marks in students.items():
    print(f"Student {name}:marks{marks}")
    if marks>=40:
        passed_students.append((name,marks))

    if marks<40:
        failed_students.append((name,marks))

    if marks>highest_mark:
        highest_mark=marks

print("Students name passed",passed_students)
print("Students name failed ",failed_students)
print("Student name Highest mark",highest_mark)

total_passed=len(passed_students)
print(total_passed)
total_failed=len(failed_students)
print(total_failed)



    




