class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance


    def deposite(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Amount Deposited",amount)

        else:
            print("Invalid Amount")

    def withdraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance-=amount
            print("Amount Withdraw:",amount)
        else:
            print("Insufficient balance or invalid amount")

    def check_balance(self):
        print("Available Balance:",self.__balance)


account=BankAccount("Jalal",5000)
account.deposite(2000)
account.withdraw(1000)
account.check_balance()





#Employee Management System
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def get_salary(self):
        return self.salary

    def set_salary(self,new_salary):
        if new_salary>0:
            self.__salary=new_salary

        else:
            print("Print Invalid Salary")


emp=Employee("Amal",500000)
print("Employee:",emp.name)
emp.set_salary(700000)
print("Employee salary:",emp.get_salary())



#Student Management System

class Student:
    def __init__(self,name,roll_no,__marks):
        self.name=name
        self.roll_no=roll_no
        self.__marks=__marks

    def display_student_details(self):
        print("Name",self.name)
        
        print("Roll_no",self.roll_no)
        
        print("Marks",self.__marks)

    def update_marks(self,new_marks):
        if 0<=new_marks<=100:
            self.__marks=new_marks
            print("Updated marks:",self.__marks)
        else:
            print("Invalid marks")



stud_1=Student("Jalal",45,100)
print("Display Student details")
stud_1.display_student_details()
stud_1.update_marks(99)


            

