contacts={}
def add_contact():
    name=input("Please Enter your name")
    phone=(input("Enter a phone number"))
    if not phone.isdigit():
         print("Please Enter a valid phone number")
         return

    contacts[name]=phone

    print("Contact saved Successfully")
    print("Total Contacts:",len(contacts))


def search_contact():
    try:
        name=input("Enter name to search :")
        print("phone",contacts[name])
    except KeyError:
        print("Contact Not found ")


def delete_contact():
    try:
        name=input("Enter a name delete :")
        del contacts[name]
        print("Contact Deleted Successfully")

        
    except KeyError:
        print("Contact Not Found")


add_contact()
search_contact()
delete_contact()
