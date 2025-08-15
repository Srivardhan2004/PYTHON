class Book:
    def __init__(self,title,author,language,copies):
        self.title=title
        self.author=author
        self.language=language
        self.copies=copies
    
    def __str__(self):
        return f"'{self.title}' written by {self.author} and number of copies {self.copies} are available"

class Library:

    def __init__(self,name):
        self.name=name
        self.books=[]

    def addBook(self,book):
        for b in self.books:
            if b.title==book.title and b.author==book.author:
                b.copies+=book.copies
                return
        self.books.append(book)
        print(f"'{self.title}' has been added to library collection")

    def rentBook(self,title):
        for book in self.books:
            if title==book.title and self.copies>0:
                self.cpoies-=1
                print(f"'{self.title}' has rented succesfully")
                return
        print('Unfortunately the book u are searching for  is not available')

    def returnBook(self,title):
        for book in self.books:
            if book.title==title:
                copies+=1
            print(f"'{self.title}' book returned succesfully ")
            return
        print('This book is not belongs to library')

    def display(self):
        for book in self.books:
            print(f"'{book}")

while True:
    print('Welcome to library management system')
    print("1.ADD BOOK")
    print("2.Rent Book")
    print("3.Return Book")
    print("4.Display")
    print("5.EXIT")

    choice=int(input("Enter your choice"))
    if choice==1:
        title=input("enter title of book")
        author=input("enter author name")
        language=input("enter language")
        copies=int(input('enter number of copies'))
        Library.addBook(title,author,language,copies)
    elif choice==2:
        title=input("enter book name ")
        Library.rentBook(title)
    elif choice==3:
        title=input("enter book name")
        Library.returnBook(title)
    
    elif choice==4:
        Library.display()

    elif choice==5:
        print('Library mangement system exit successfully')
        break
    else:
        print('INVALID CHOICE,SELECT BETWEEN GIVEN RANGE')