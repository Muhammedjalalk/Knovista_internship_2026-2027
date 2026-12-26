#class is a blueprint or template used to create objects

# class Student:

class Student:
    def __init__(self,name,age,mark):
        self.name=name
        self.age=age
        self.mark=mark

student1=Student("jalal",19,97)
print(student1.name)
print(student1.age)
print(student1.mark)


#Behaviour
#Behaviour mean the action an object can performing

#example
class Car:
    def  car_start(self): #behaviour1
        print("car is start")

    def car_stop(self): #behaviour2
        print("Car is Stop")

student1=Car()
student1.car_start()
student1.car_stop()

#what is Member function with Example
# A member fuction is a fuction defined inside a class.it also Commonly Called a method

class Calculator:

    def add(self,a,b):
        return a+b

    def multiple(self,a,b):
        return a*b

    def divistion(self,a,b):
        return a/b


cal1=Calculator()
print(cal1.add(12,30))
print(cal1.multiple(30,24))
print(cal1.divistion(25,5))

#self Refers to Current object
class Student:

    def display(self):
        print("Hello Student")

student1=Student()
student1.display()

#__init__=> A Constractor is a special method used to initialize an object when it is created

class Employee:
    def __init__(self,salary,name,age,Department):
        self.salary=salary
        self.name=name
        self.age=age
        self.dept=Department

    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Age:",self.age)
        print("Department:",self.dept)


Employee1=Employee(25000,"Arun",23,"Manager")
Employee1.display()
Employee2=Employee("30000","Rahul",28,"Supervioser")
Employee2.display()



#Docstring is a string used to describe the purpose of a module,class and fuctions

class Student:
    """this class that store student details"""


    def display(self):
        """this method display student information"""
        print("Student Details")

s1=Student()
s1.display()
print(Student.display.__doc__)





