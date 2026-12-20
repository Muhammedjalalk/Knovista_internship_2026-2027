students={}
def add_student():
    try:
        student_id=int(input("Enter Student ID:"))
        name=input("Enter Name")
        marks=float(input("Enter the marks:"))
        students[student_id]={
        "name":name,
        "marks":marks

    }
        print("Student Added Successfully")
        print("Marks:",marks)
    
    except ValueError:
        print("Error:Invalid Data type.")


def view_student():
    try:
        student_id=int(input("Enter Student ID:"))
        print("Name",students[student_id]["name"])
        print("Marks",students[student_id]["marks"])

    except ValueError:
        print("Please enter a valid ID.")

    except KeyError:
        print("Student Id not Found.")


def main():
    while True:
            print("\n1.Add student")
            print("2.View Student")
            print("3.Exit")



            try:
                choice=int(input("Choice Options :"))
                if choice==1:
                    add_student()
                elif choice==2:
                    view_student()
                elif choice==3:
                    break

                else:
                    print("Invalid Choice.")


            except ValueError:
                print("Enter numbers only")
               
main()


