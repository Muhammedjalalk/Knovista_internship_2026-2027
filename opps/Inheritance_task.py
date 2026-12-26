class Employee:
    def show_name(self):
        print("Employee name:Jalal")

class Developer(Employee):
    def show_role(self):
        print("Role:Python Full Stack Developer")

obj=Developer()
obj.show_name()
obj.show_role()


#Multilevel Inheritance
class Grandfather:
    def house(self):
        print("Grandfather has a house")

class father(Grandfather):
    def car(self):
        print("Father has a car")


class Son(father):
    def bike(self):
        print("Son has a bike")

obj=Son()
obj.car()
obj.bike()
obj.house


#Multiple Inheritance

class Father:
    def father_skill(self):
        print("Father:Driving")


class Mother:
    def mother_skill(self):
        print("Mother:Cooking")


class Child(Father,Mother):
    def child_skill(self):
        print("Child:Programming")


obj_1=Child()
obj_1.father_skill()
obj_1.mother_skill()
obj_1.child_skill()



#Hierarchical Inheritance

class Employee:
    def company(self):
        print("Company:AXS Technology")

class Developer(Employee):
    def coding(self):
        print("Developing Applications")

class Tester(Employee):
    def testing(self):
        print("Testing Applications")

dev=Developer()
test=Tester()
dev.company()

test.company()
test.testing()

class Person:
    def details(self):
        print("Person details")


class Student(Person):
    def study(self):
        print("Study")


class Teacher(Person):
    def teach(self):
        print("Teaching")


class Assistant(Student,Teacher):
    def work(self):
        print("Assistant working")


obj_2=Assistant()
obj_2.work()
obj_2.details()
obj_2.teach()
obj_2.study()


#Example Polymorphism

class Dog:
    def sound(self):
        print("dog Bark")

class Cat:
    def sound(self):
        print("Cat Meows")


dog=Dog()
cat=Cat()
dog.sound()
cat.sound()

#same method sound but showing Different Behaviours



class Animal:
    def sound(self):
        print("Animal make sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat Meows")


animals=[Dog(),Cat()]

for animal in animals:
    animal.sound()





#practice_1
class Payment:
    def pay(self):
        print("Payment processing")

class Gpay(Payment):
    def pay(self):
        print("Google pay payment Sucessfully")


class Phonepe(Payment):
    def pay(self):
        print("Phonepe payment Successfully")


Payment_1=[Gpay(),Phonepe()]
for payment in Payment_1:
    payment.pay()