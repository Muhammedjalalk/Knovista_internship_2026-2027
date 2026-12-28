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




class BankAccount:
    def __init__(self,account_holder,balance):
         self.account_holder=account_holder
         self.__balance=balance

    def Deposte_amount(self,amount):
         if amount>0:
             self.__balance+=amount
             print("Amount Deposite Sucessfully",amount)
         else:
              print("Invalid deposite amount ")

    def amount_withdraw(self,amount):
         if amount<=0:
            
              print("Invalid withdraw amount")
         elif amount<=self.__balance:
            self.__balance-=amount
            print("Withdraw Successfully",amount)
         else:
              print("Invalid balance")


    def check_balance(self):
         print("Account Holder name:",self.account_holder)
         print("Bank Balance",self.__balance)


bank_1=BankAccount("Muhammed Jalal k",7000)
bank_1.Deposte_amount(1000)
bank_1.amount_withdraw(500)
bank_1.check_balance()



# #Practical Questions
# #Mobile Phone System
# class Mobile:
#      def __init__(self,battery):
#           if 0<=battery<=100:
#                self.__battery=battery
#           else:
#                raise ValueError("Battery must be between 0 and 100")
     
#      def Charge(self):
#           if self.__battery<=100:
#                self.__battery=100
#                print("Mobile phone charging completed") 
            

#      def use_mobile(self):
#           if 0<=self.__battery<=100:
#                print("Charge full",self.__battery)

#      def check_battery(self):
#           print("Status battery",self.__battery)

# ab=Mobile()


#Practice_3
# Laptop battery management
class Laptop:
     def __init__(self,battery):
          if 0<=battery<=100:
               self.__battery=battery

          else:
               self.__battery=0
               print("Invalid battery passentage")

     def charge(self):
          if self.__battery<=80:
               self.__battery+=20
               print("Battery charging  Completed")
          else:
               print("Cannot charge by 20%; battery limit reached")

     def use_laptop(self):
          if self.__battery>=25:
               self.__battery-=25
               print("Laptop is being used")
          else:
               print("Battery is low!")

     def check_battery(self):
          print("Current batter status",self.__battery,"%")

laptop_1=Laptop(60)
laptop_1.use_laptop()
laptop_1.check_battery()
laptop_1.charge()
laptop_1.check_battery()


#practice_3
# ShoppingCart

class ShoppingCart:
     def __init__(self,__total_price):
          self.__total_price=0

     def add_item(self,price):
          if price>0:
               self.__total_price+=price
               print("item Added Successfully")
          else:
               print("Invalid price ")

     def remove_item(self,price):
          if price>0 and price<=self.__total_price:
               self.__total_price-=price
               print("Item Removed")
          else:
               print("Invalid price or Insufficient balance")


     def check_total_price(self):
          print("Total_price:",self.__total_price)


cart=ShoppingCart(0)
cart.add_item(1000)
cart.remove_item(300)
cart.check_total_price()
cart.remove_item(1500)



class Atm:
     def __init__(self,balance):
          if balance>=0:
               self.__balance=balance
          else:
               self.__balance=0
               print("Invalid initial balance or balance set to 0")

     def deposit(self,amount):
          if amount>=0:
               self.__balance+=amount
               print("Amount Deposit Sucessfully",self.__balance)

          else:
               print("Invalid amount ")

     def withdraw(self,amount):
          if amount>0 and amount<=self.__balance:
               self.__balance-=amount
               print("Amount withdraw Successfully:",self.__balance)


     def check_balance(self):
          print("Bank Balance:",self.__balance)

bank_2=Atm(-5000)
bank_2.deposit(1000)
bank_2.withdraw(367)
bank_2.check_balance()

          


