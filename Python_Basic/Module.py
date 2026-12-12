#A module is a single python file (.py) that contain reusable code,such as fuctions,varibles,and
# class

import calculator

result=calculator.add(13,4)
print(result)

result=calculator.subtract(20,8)
print(result)

#math moduls 
import math

print(math.sqrt(25))

print(math.factorial(5))

print(math.pi)

print(math.ceil(6.4)) #Rounds up value

print(math.floor(98.8)) #Round down value


#Random module
import random

print(random.randint(1,100)) #select arandom number between 1 to 100
print(random.choice(["Apple","Banana","Orange","Pinapple","grape"]))


#from module import fuction
from math import sqrt #import particular varible or functions
print(sqrt(64))


#import moduls as alias
import math as m

print(m.sqrt(144))
print(m.pi)


#from module import fuctions
from math import factorial

print(sqrt(64))


#from moduls import *  import all public name from a module
from math  import *
print(sqrt(64))
print(factorial(5))
print(pi)




#Today self-practice_2
#Employee Salary Analyzer
employees={"Arun":25000,"Rahul":18000,"Anu":35000,"John":15000,"Priya":30000,"Ali":22000}

lowest_salary=None
lowest_emp
total=float("-nf")

for names,salary in employees.items():
    
    print(f'Employee {names} : {salary}')

    if salary>25000:
        print(f"employee {names}:{salary}")


    if salary<20000:
        print(f"employee {names}:{salary}")


    if lowest_salary is None and salary>lowest_salary:




