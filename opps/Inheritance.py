#Simple Example inheritance

class Father:
    def house(self):
        print("Father own a house")


class Son(Father):
    def bike(self):
        print("Son own a bike")



obj=Son()
obj.house()
obj.bike()


#Benefits of Inheritance
# code Reusability
# Reduce code Duplication
# Easy code maintenance
# #supports method and Overriding



class Person:

    def __init__(self,name,age):
        self.name=name
        self.age=age



class Employee(Person):
    def __init__(self,name,age,employee_id):
        super().__init__(name,age)
        self.employee_id=employee_id


    def employee_info(self):
        print("Name :",self.name)
        print("Age :",self.age)
        print("Employye_ID:",self.employee_id)



emp=Employee("Jalal",20,102)
emp.employee_info()




#practice_1

#Student Management System
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Student(Person):
    def __init__(self, name, age,roll_number):
        super().__init__(name, age)
        self.roll_no=roll_number

    def Student_info(self):
        
        print("Name:",self.name)
        print("Age:",self.age)
        print("Student Roll_no:",self.roll_no)


stud1=Student("Suhail",23,13)
stud1.Student_info()


#Practice_2
#Employee Salary Management

class Employee:
    def __init__(self,name,basic_salary):
        self.name=name
        self.basic_salary=basic_salary


class Manager(Employee):
    def __init__(self, name, basic_salary,bonus):
        super().__init__(name, basic_salary)
        self.bonus=bonus

    def Calculate_salary(self):
        total=self.basic_salary+self.bonus
        print("-------Salary Details--------")

        print("Employee_name:",self.name)
        print("Employee_Salary:",self.basic_salary)
        print("Employee_bonus:",self.bonus)
        print("Total_Salary:",total)

emp_info=Manager("Jalal",35000,3500)
emp_info.Calculate_salary()

