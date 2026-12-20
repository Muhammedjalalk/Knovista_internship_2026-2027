expenses=[]
def add_expense():
    try:
        amount=float(input("Enter the amount"))
        category=input("Enter the Category")

        if amount<=0:
            raise ValueError("Amount must be postive")

        expenses.append({
            "amount":amount,
            "category":category

        })
        print("Expense added!")

    except ValueError as e:
        print("Error:",e)


def show_expenses():
    for expense in expenses:
        print("Category",expense["category"])
        print("Amount",expense["amount"],"INR")


def total_expense():
    total=sum(item["amount"] for item in expenses)

    if expenses:
        print("last expense",expenses[-1])

    print("Total Expense:",total,"INR")



add_expense()
add_expense()
total_expense()
show_expenses()




    

