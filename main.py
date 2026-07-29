class Book:

    next_id = 1000

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True
        self.book_id = Book.next_id
        Book.next_id += 1

    def search_book(self):
        print("Updated from Github")
        print("2nd update to test pull request")

    def borrow_book(self):
        if self.available == True:
            self.available = False
            print("Book successfully borrowed!.")
            return True
        else:
            print("Book unavailable.")
            return False

    def return_book(self):
        if self.available == False:
            self.available = True
            print("Book successfully returned!.")
            return True
        else:
            print("Book not borrowed")
            return False

    def display_book(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ID: {self.book_id}")
        print(f"Availability: {self.available}")


class LibraryMember:

    next_member_id = 5000

    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.member_id = LibraryMember.next_member_id
        LibraryMember.next_member_id += 1

    def borrow(self, book):
        if book.borrow_book() == True:
            self.borrowed_books.append(book)

    def returnn(self, book):
        if book.return_book() == True:
            self.borrowed_books.remove(book)

    def display_member(self):
        print(f"Name: {self.name}")
        print(f"Borrowed Books: {self.borrowed_books}")
        print(f"Member ID: {self.member_id}")


def main():

    book1 = Book("test", "Edison")
    book2 = Book("exam", "Olivia")

    book_collection = {}
    book_collection[book1.book_id] = book1
    book_collection[book2.book_id] = book2

    person1 = LibraryMember("Selina")
    person2 = LibraryMember("Cindy")

    member_collection = {}
    member_collection[person1.member_id] = person1
    member_collection[person2.member_id] = person2

    is_running = True

    while is_running:
        print("**********Welcome to the Python Library**********")
        member_id = int(input("Enter your member id: "))
        if member_id in member_collection:
            print(f"Welcome {member_collection.get(member_id)}")
            member = member_collection[member_id]
            print(
                "Options: 1.Display Books 2.Borrow Books 3.Return Books 4.Show Borrow History 5.Quit")
            choice = input("Type: ")
            if choice == "1":
                book1.display_book()
                print()
                book2.display_book()

            if choice == "2":
                book_id = int(
                    input("Enter the id of the book you'd like to borrow: "))
                if book_id in book_collection:
                    book = book_collection[book_id]
                    member.borrow(book)

            elif choice == "3":
                book_id = input(
                    "Enter the id of the book you'd like to return: ")
                if book_id in book_collection:
                    book = book_collection[book_id]
                member.returnn(book)

            elif choice == "4":
                print(member.borrowed_books)

            elif choice == "5":
                is_running = False

        else:
            print("Not a member")
            is_running = False


main()

print("You did it again! Good job")
