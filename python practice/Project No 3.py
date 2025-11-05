class Library:
    def __init__(self, list_of_books):
        self.books = list_of_books

    def display_books(self):
        print("These books are present in Library")
        for book in self.books:
            print("*",book)

    def borrowbook(self,bookname):
        if bookname in self.books:
            print(f"You have issued a  {bookname} book.please keep it safe and return a book within 30 days")
            self.books.remove(bookname)
        else:
            print("these book already have been issued")

    def returnbook(self,bookname):
        self.books.append(bookname)
        print("Thanks for returning this book")

class Student():
     def requestbook(self):
        self.book=input("enter a book you want to borrow ")
        return self.book

     def purchasebook(self):
        self.book=input("enter a book you want to return ")
        return self.book


central_library = Library(["Algorithm","King Lear","Science","Mathematics"])
student=Student()

while True:
    welcome = '''***** Welcome to Central Library *****
    1 - Available Books
    2 - Request a Book    
    3 - Add/Return a Book
    4 - Exit                         '''
    print(welcome)
    choose=int(input("choose option : "))
    if choose==1:
        central_library.display_books()
    elif choose==2:
        central_library.borrowbook(student.requestbook())
    elif choose==3 :
        central_library.returnbook(student.purchasebook())
    elif choose==4 :
        exit()
    else :
        print("Invalid option")






