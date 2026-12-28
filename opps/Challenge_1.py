class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def deposit_amount(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Amount Deposite Successfully:",self.__balance)

        else:
            print("Invalid deposit Amount")

    def withdraw_amount(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            print("Amount Withdraw Successfully:",self.__balance)
        else:
            print("Invalid withdraw amount ")

    def check_balance(self):
        print("Bank Balance:",self.__balance)


bank_1=BankAccount(1000)
bank_1.deposit_amount(3000)
bank_1.withdraw_amount(867)
bank_1.check_balance()