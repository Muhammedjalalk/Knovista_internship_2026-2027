books = {
    101: {"title": "Python Basics", "available": True},
    102: {"title": "Django", "available": True}
}
def issue_book():
    try:
        book_id = int(input("Enter Book ID: "))

        book = books[book_id]

        if book["available"]:
            book["available"] = False
            print("Book Issued Successfully:",book["title"])
        else:
            print("Book already issued")

    except ValueError:
        print("Enter valid Book ID")
        

    except KeyError:
        print("Book not found")
        

def return_book():
    try:
        book_id = int(input("Enter Book ID: "))

        book = books[book_id]
        if not book["available"]:
            book["available"]=True
            print("Book return  Successfully :",book["title"])
        else:
            print("This book is already avalible")

       

    except ValueError:
        print("Please Enter the valued id")
        

    except KeyError:
        print("Book not found")

def view_books():
    print("\n Liberary Books")

    for book_id,book in books.items():
        if book["available"]:
            status="available"
        else:
            status="Issued"
        print(book_id, "-", book["title"], "-", status)


def main():
    while True:
        print("\n1.Issued Book")
        print("n2.Return book")
        print("3.View Books")
        print("4.Exit")
        try:
            choice=int(input("Choice an option:"))
            if choice==1:
                issue_book()
            elif choice==2:
                return_book()
            elif choice==3:
                view_books()

            elif choice==4:
                print("ok,Thanks")
                break
            else:
                print("Inalid Choice.")

        except  ValueError:
            print("Enter number only.")

main()