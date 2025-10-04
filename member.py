class Member():
    def __init__(self, name, id, borrowed_books=[]):
        self.id = id
        self.name = name
        self.borrowed_books = borrowed_books
    
    def borrow_book(self, book):
        self.borrowed_books.append(str(book))
    
    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}"
    
    def __repr__(self):
        return f"Member({self.id}, {self.name}, {self.borrowed_books})"

    def __eq__(self, other):
        if isinstance(other, Member):
            return (self.id, self.name) == (other.id, other.name)
        return NotImplemented

    def __hash__(self):
        return hash((self.id, self.name))