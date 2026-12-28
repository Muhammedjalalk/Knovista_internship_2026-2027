class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    @property

    def balance(self):
        return self.__balance

    @balance.setter

    def new_balance(self,new_balance):
        if new_balance>=0:
            self.__balance=new_balance
            print("New balance Updated Successfully:",self.__balance)

        else:
            print("Invalid Balnce")

Bank_1=BankAccount(1000)
print(Bank_1.balance)
Bank_1.new_balance=4368

    
