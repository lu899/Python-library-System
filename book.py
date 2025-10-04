class Book():
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
    
    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, BookISBN: {self.isbn}"

    def __eq__(self, other):
        if isinstance(other, Book):
            return (self.title, self.isbn, self.author) == (other.title, other.isbn, other.author)
        return NotImplemented
    
    def __hash__(self):
        return hash((self.title, self.isbn, self.author))