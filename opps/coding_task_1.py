#Student Management

class Student:

    def __init__(self,name,age,Course):

        self.name=name
        self.age=age
        self.Course=Course

    def display_details(self):
        print("Student Name :",self.name)
        print("Student Age :",self.age)
        print("Student Course :",self.Course)



student1=Student("Muhammed Jalal k",20,"Python full stack with React")
student1.display_details()

student2=Student("Arun",23,"CyberSecurity")
student2.display_details()


#Employee Salary management System

class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary

    def display_salary(self):
        print("Name:",self.name)
        print("Emploee_id:",self.employee_id)
        print("Salary:",self.salary)


    def display_annual_salary(self):
        total=self.salary*12
        print("Annual Salary:",total)

emp1=Employee("Suhail",101,35000)
emp1.display_salary()
emp1.display_annual_salary()


      
      