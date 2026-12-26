#Employee management System

class Employee:
    def __init__(self,name,basic_salary):
        self.name=name
        self.salary=basic_salary

class Developer(Employee):
    def Calculate_salary(self):
       
        total_salary = self.salary + (self.salary * 20 / 100)
        print("Total Salary",total_salary)

class Manager(Employee):
    def Calculate_salary(self):
        
        total_salary=self.salary+(self.salary*30/100)
        print("Total Salary",total_salary)


class Tester(Employee):
    def Calculate_salary(self):
         
            total_salary=self.salary+(self.salary*10/100)
            print("Total Salary",total_salary)


dev=Developer("Arun",34000)
test=Tester("Amal",25000)
Manager_1=Manager("Akhil",50000)
Employees=[dev,test,Manager_1]
for emp in Employees:
     print("Employee",emp.name)
     emp.Calculate_salary()
     print()





