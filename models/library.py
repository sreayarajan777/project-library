class Libraby:

    #add new books
    #display the book
    #book issue
    #return the book
    # attributes-name,collection of books
    def __init__(self,name):
        self.name = name
        self.books=[]#list of books




#function to add new book
    def add_books(self,book):
        self.books.append(book)
     #function to display the book
    def display_books(self):
        print("***********")
        print(f"books in {self.name}")
        print("***********")
        for book in self.books:
            print(f"{book}")
    def issue_book(self,book):
        if book in self.books and not book.is_issued():
            book.issue()
            return True# confirmation for issuing the book
        return False#failed to issue the book
    def return_book(self,book):
        if book in self.books and book.is_issued():
            book.return_the_book()
            return True