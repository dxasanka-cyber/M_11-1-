# Base class
class Publication:
    def __init__(self, name):
        self.name = name

# Sub class_Book
class Book(Publication):
    def __init__(self, name, author, pages):
        super().__init__(name)
        self.author = author
        self.pages = pages

    def print_information(self):
        print("Book :",  self.name)
        print("Author :", self.author)
        print("Pages :",  self.pages)

# Sub class_Magazine
class Magazine(Publication):
    def __init__(self, name, chief_editor):
     super().__init__(name)
     self.chief_editor = chief_editor

    def print_information(self):
        print("Magazine:", self.name)
        print("Chief Editor:", self.chief_editor)

#  Main program
magazine = Magazine("Donald Duck", "Aki Hyyppä")
book = Book("Compartment No. 6", "Rosa Liksom", 192)

magazine.print_information()
print()
book.print_information()