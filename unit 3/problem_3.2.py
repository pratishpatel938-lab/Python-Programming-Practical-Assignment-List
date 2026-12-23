# Pratish patel (RU-25-11002)
from datetime import datetime, timedelta


# Book Class
class Book:

    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13

    def display(self):
        print(self.isbn, self.title, self.author,
              "Available:", self.available)


# Member Class
class Member:

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0

    def display(self):
        print("\nMember ID:", self.member_id)
        print("Name:", self.name)
        print("Borrowed Books:", self.borrowed_books)
        print("Fine Balance:", self.fine_balance)


# Library Class
class Library:

    loan_days = 14
    fine_per_day = 5
    borrow_limit = 3

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    # Class method
    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive")
        cls.loan_days = days

    # Add Book
    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    # Add Member
    def add_member(self, member):
        self.members.append(member)
        print("Member registered successfully!")

    # Search Book
    def search_book(self, keyword):

        found = False

        for book in self.books:
            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):

                book.display()
                found = True

        if not found:
            print("Book not found!")

    # Issue Book
    def issue_book(self, member_id, isbn):

        member = None
        book = None

        for m in self.members:
            if m.member_id == member_id:
                member = m

        for b in self.books:
            if b.isbn == isbn:
                book = b

        if member is None:
            print("Member not found!")
            return

        if book is None:
            print("Book not found!")
            return

        if not book.available:
            print("Book is currently unavailable!")
            return

        if len(member.borrowed_books) >= self.borrow_limit:
            print("Borrowing limit reached!")
            return

        if member.fine_balance > 0:
            print("Please clear your pending fine first!")
            return

        book.available = False

        due_date = datetime.now() + timedelta(days=self.loan_days)

        member.borrowed_books.append((isbn, due_date))

        self.transactions.append(
            "Issued " + isbn + " to " + member.name
        )

        print("Book issued successfully!")
        print("Due Date:", due_date.strftime("%d-%m-%Y"))

    # Return Book
    def return_book(self, member_id, isbn):

        member = None
        book = None

        for m in self.members:
            if m.member_id == member_id:
                member = m

        for b in self.books:
            if b.isbn == isbn:
                book = b

        if member is None or book is None:
            print("Invalid member or book!")
            return

        borrowed = None

        for item in member.borrowed_books:
            if item[0] == isbn:
                borrowed = item
                break

        if borrowed is None:
            print("This book was not borrowed by this member!")
            return

        due_date = borrowed[1]
        today = datetime.now()

        # Late fine calculation
        late_days = max(0, (today.date() - due_date.date()).days)

        fine = late_days * self.fine_per_day

        member.fine_balance += fine

        member.borrowed_books.remove(borrowed)

        book.available = True

        self.transactions.append(
            "Returned " + isbn + " by " + member.name
        )

        print("Book returned successfully!")
        print("Late Days:", late_days)
        print("Fine:", fine)

    # Display Books
    def show_books(self):

        print("\n===== BOOK CATALOG =====")

        for book in self.books:
            book.display()

    # Display Members
    def show_members(self):

        for member in self.members:
            member.display()

    # Transaction History
    def show_transactions(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transactions:
            print(transaction)


# Main Program
library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Search Book")
    print("4. Show All Books")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Show Members")
    print("8. Transaction History")
    print("9. Change Loan Days")
    print("10. Exit")

    try:

        choice = int(input("\nEnter choice: "))

        if choice == 1:

            isbn = input("Enter 13-digit ISBN: ")

            if not Book.validate_isbn(isbn):
                print("Invalid ISBN!")
                continue

            title = input("Enter book title: ")
            author = input("Enter author name: ")

            book = Book(isbn, title, author)
            library.add_book(book)

        elif choice == 2:

            mid = input("Enter member ID: ")
            name = input("Enter member name: ")

            member = Member(mid, name)
            library.add_member(member)

        elif choice == 3:

            keyword = input("Enter title or author: ")
            library.search_book(keyword)

        elif choice == 4:

            library.show_books()

        elif choice == 5:

            mid = input("Enter member ID: ")
            isbn = input("Enter ISBN: ")

            library.issue_book(mid, isbn)

        elif choice == 6:

            mid = input("Enter member ID: ")
            isbn = input("Enter ISBN: ")

            library.return_book(mid, isbn)

        elif choice == 7:

            library.show_members()

        elif choice == 8:

            library.show_transactions()

        elif choice == 9:

            days = int(input("Enter new loan days: "))
            Library.set_loan_days(days)

            print("Loan period updated!")

        elif choice == 10:

            print("Thank you for using Library Management System!")
            break

        else:

            print("Invalid choice!")

    except ValueError as e:
        print("Error:", e)

    except Exception as e:
        print("Something went wrong:", e)