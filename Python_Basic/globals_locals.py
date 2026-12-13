# #1 Global varible Returns all varibles avalible in the current module as a dictionary

name="Arun"
age=22

def student():
    #print(globals())
    print(globals()["name"])

student()


# 2.Locals() function

# Locals() return a dictinary containing the local varibles in the current scope


def student():
    name="Muhammed Suhail"
    age=30

    print(locals())

student



#Both Functions together

name="Jalal"
def employee():
    salary=25000

    print("Global",globals()['name'])
    print("Locals",locals()["salary"])

employee()




#Real world practical Example
company="MicroSoft"

def employee_details():
    employee_name="Muhammed Jalal"
    salary=30000


    print("Company :",globals()['company'])
    print("Employee:",locals()['employee_name'])
    print("Salary:",locals()['salary'])

employee_details()


