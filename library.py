import json, tabulate
from book import Book
from member import Member

def loadData(filename):
    with open(filename, "r") as file:
        data = json.load(file)
    return data

class Library:
    book_file_path = "Library_System/library.json"
    mem_file_path = "Library_System/members.json"

    def __init__(self):
        try:
            self.books, self.members = loadData(Library.book_file_path), loadData(Library.mem_file_path)
        except FileNotFoundError:
            self.books, self.members = [], [] 
    
    def add_book(self, book):
        bk = {'isbn': book.isbn,
              'title': book.title,
              'author': book.author}
        
        try:
            self.books = loadData(Library.book_file_path)
        except FileNotFoundError:
            self.books = []

        self.books.append(bk)
        self.save_books("\nBook added Successfully!!")        

    def borrow_book(self, mem):
        if self.books:
            self.list_books()

            title = input("Enter book title: ")
            author = input("Enter book author: ")
            isbn = int(input("Enter ISBN Number: "))

            b = Book(title, author, isbn)
            is_available = False

            for book in self.books:
                if b == Book(book["title"], book["author"], book["isbn"]):
                    is_available = True
                    b_dict = book
                    self.books.remove(book)
                    break

            if is_available:
                for m in self.members:
                    if mem == Member(m["name"], m["id"], m["borrowed_books"]):
                        m["borrowed_books"].append(b_dict)
                        print("Enjoy your book!!")
            else:
                print("Sorry that book is unaivailable!!")

            self.save_books()
            self.save_members()
        else:
            print("Sorry we are out of books!!")
    
    def return_book(self, mem):
        for m in self.members:
            if mem == Member(m["name"], m["id"], m["borrowed_books"]):
                member = m
                break

        print("Borrowed Books:")
        headers = ["ISBN", "Name", "Author"]
        table = [[b["isbn"], b["title"], b["author"]] for b in member["borrowed_books"]]

        print(tabulate.tabulate(table, headers=headers, tablefmt="grid"))

        title = input("Enter book title: ")
        author = input("Enter book author: ")
        isbn = int(input("Enter ISBN Number: "))

        b = Book(title, author, isbn)
        is_borrowed = False

        for book in member["borrowed_books"]:
            if b == Book(book["title"], book["author"], book["isbn"]):
                is_borrowed = True
                book_dict = book
                break
        
        if is_borrowed:
            member["borrowed_books"].remove(book)
            self.books.append(book_dict)
            print(f"Thank You for returning !!")
        else:
            print("I'm Sorry You didn't borrow that book!!")

        self.save_books()
        self.save_members()

    def add_member(self, member):
        try:
            self.members = loadData(Library.mem_file_path)
        except FileNotFoundError:
            self.members = []
        
        mb = {
            "name": member.name,
            "id": member.id,
            "borrowed_books": member.borrowed_books
        }
        
        self.members.append(mb)
        self.save_members("Member added Successfully!!")       

    def find_book(self, book):
        return book in self.books
    
    def list_books(self):
        headers = ["ISBN", "Name", "Author"]
        table = [[b["isbn"], b["title"], b["author"]] for b in self.books]

        print(tabulate.tabulate(table, headers=headers, tablefmt="grid"))
    
    def save_books(self, message=None):
        try:
            with open(Library.book_file_path, "w") as file:
                json.dump(self.books, file, indent=4)
                if message:
                    print(message)
        except IOError as e:
            print(f"Error while writing to file: {e}")
    
    def save_members(self, message=None):
        try:
            with open(Library.mem_file_path, "w") as file:
                json.dump(self.members, file, indent=4)
            if message:
                print(message)
        except IOError as e:
            print(f"Error while writing to file: {e}")
