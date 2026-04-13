class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def __str__(self):
        return f"{self.name}, {self.age} years old, Email: {self.email}"

#class member rhat inherits from person and has a member id and a list of borrowed books
class Member(Person):
    def __init__(self, name, age, email, member_id):
        super().__init__(name, age, email)
        self.member_id = member_id
        self.borrowed_books = []

    def __str__(self):
        return f"{super().__str__()}, Member ID: {self.member_id}"
    
#class author that inherits from person and has a list of books written
class Author(Person):
    def __init__(self, name, age, email):
        super().__init__(name, age, email)
        self.books_written = []

    def __str__(self):
        return f"{super().__str__()}, Books Written: {self.books_written}"

class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available
    def __str__(self):
        return f"'{self.title}' by {self.author.name}, ISBN: {self.isbn}, Available: {'Yes' if self.available else 'No'}"
    
class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.authors = []

    def add_book(self, book):
        self.books.append(book)
        if book.author not in self.authors:
            self.authors.append(book.author)
            book.author.books_written.append(book.title)
    
    def add_member(self, member):
        self.members.append(member)
        if member in self.members:
            print(f"Member {member.name} already exists in the library.")
    
    def borrow_book(self, member_id, book_title):
        for member in self.members:
            if member.member_id == member_id:
                for book in self.books:
                    if book.title == book_title and book.available:
                        member.borrowed_books.append(book_title)
                        book.available = False
                        print(f"Member {member_id} borrowed '{book_title}'.")
                        return
                    else:
                        print(f"Book '{book_title}' is not available.")
                        return
                print(f"Book '{book_title}' not found in the library.")
                return
        print(f"Member with ID {member_id} not found.") 


    def return_book(self, member_id, book_title):
        for book in self.books:
            if book.title == book_title:
                for member in self.members:
                    if member.member_id == member_id and book_title in member.borrowed_books:
                        member.borrowed_books.remove(book_title)
                        book.available = True
                        print(f"Member {member_id} returned '{book_title}'.")
                        return
                print(f"Member with ID {member_id} not found or did not borrow '{book_title}'.")
                return
            print(f"Book '{book_title}' not found in the library.")

    def __str__(self):
        return f"Library has {len(self.books)} books, {len(self.members)} members, and {len(self.authors)} authors."
    

lib = Library()
author = Author("George Orwell", 46, "orwell@gmail.com")
book = Book("1984", author, "123456")
member = Member("Polly", 25, "polly@gmail.com", "M001")

lib.add_book(book)
lib.add_member(member)

lib.borrow_book("M001", "1984")
lib.borrow_book("M001", "1984")  
lib.return_book("M001", "1984")
lib.borrow_book("M999", "1984")  