from library import Library
from book import Book
from member import Member

def main():
    print("Welcome to my library")

    isRunning = True
    lib = Library()

    name = input("\nEnter your name: ")
    id = int(input("Enter your id: "))

    mem = Member(name, id)
    is_member = False
    for member in lib.members:
        og_mem = Member(member["name"], member["id"], member["borrowed_books"])
        if mem == og_mem:
            is_member = True
            break

    if not is_member:
        print("Sorry you aren't a member!!")
        choice = input("Do you want to register (Y/N)? ")
        if choice.upper() == "Y":
            lib.add_member(mem)
            is_member = True
        else:
            return

    while isRunning and is_member:
        print("\n1. Add Book")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. View all books")
        print("5. Add Member")
        print("6. Quit")

        ans = int(input("Enter your choice: "))
        match ans:
            case 1:
                title = input("Enter book title: ")
                author = input("Enter Author: ")
                isbn = int(input("Enter ISBN number: "))

                b = Book(title, author, isbn)
                lib.add_book(b)
            case 2:
                lib.borrow_book(mem)
            case 3:
                lib.return_book(mem)
            case 4:
                lib.list_books()
            case 5:
                mem_name = input("Enter Name: ")
                mem_id = int(input("Enter Id: "))

                lib.add_member(Member(mem_name, mem_id))
            case 6:
                isRunning = False
            case _:
                print("Invalid choice!!")

if __name__ == "__main__":
    main()