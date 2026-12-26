# class BankAccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self.__balance=balance
#     def deposite(self,amount):
#         if amount>0:
#             self.__balance+=amount
#             print("Amount Deposited",amount)

#         else:
#             print("Invalid Deposit Amount")


#     def withdraw(self,amount):
#         if amount<=0:
#             print("Invalid Withdraw Amount")
#         elif amount<=self.__balance:
#             self.__balance-=amount
#             print("Withdraw Sucessfull:",amount)

#         else:
#             print("Insufficient Balance")

#     def check_balance(self):
#         print("Account Holder",self.account_holder)

#         print("Avalible Balance",self.__balance)


# account_1=BankAccount("Jalal",560000)
# account_1.deposite(2000)
# account_1.withdraw(4300)
# account_1.check_balance()


class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.__balance=balance


    def deposite(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Amount Deposite Successfully",amount)

        else:
            print("Invalid Deposite Amount")

    def withdraw_amount(self,amount):
        if amount<=0:
            print("Invalid withdraw Amount")
        elif amount<=self.__balance:
            self.__balance-=amount
            print("Amount Withdraw Successfully",amount)

        else:
            print("Insuffient Balance")


    def check_balance(self):
        print("Account holder:",self.account_holder)
        print("Account Balance",self.__balance)


account_1=BankAccount("Muhammed Jalal k",5000)
account_1.deposite(1000)
account_1.withdraw_amount(345)
account_1.check_balance()





