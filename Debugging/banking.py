balance=5000
def deposite():
    global balance
    try:
        amount=float(input("Enter the amount"))
        if amount<=0:
            raise ValueError("Amount must be postive")

        balance+=amount
        print("Deposite Successfully")

    except ValueError as e:
        print("Error :",e)

def withdraw():
    global balance
    try:
        amount=float(input("Enter withdraw amount:"))
        if amount<=0:
            raise ValueError("Invalid amount")

        if amount>balance:
            print("Insufficient balance")

        else:
            balance-=amount
            print("Withdraw Successfully")

    except ValueError as e:
        print("Error:",e)

def check_balance():
    account={"balance":balance}

    print("Current Balance:",account["balance"])

while True:
    print("\n1.Deposit 2.Withdraw 3.Balance 4.Exit")
    try:
        choice=int(input("Enter a choice"))
        if choice==1:
            deposite()
        elif choice==2:
            withdraw()

        elif choice==3:
            check_balance()

        elif choice==4:
            break
        else:
            print("Invalid Choice Please try again")


    except ValueError:
        print("Please Enter a valid number")



