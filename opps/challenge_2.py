class Employee:
    def __init__(self,id,name,salary):
        self.name=name
        self.id=id
        self.salary=salary

    def display_details(self):
        print("---------Employee Details----------")
        print("Employee ID:",self.id)
        print("Employee Name:",self.name)
        print("Employee Salary:",self.salary)

employee_detials=Employee(101,"Muhammed Jalal k",54000)
employee_detials.display_details()