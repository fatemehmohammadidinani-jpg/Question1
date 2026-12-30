
class Book:

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.readers = []

    def add_reader(self, name):
        if name not in self.readers:
            self.readers.append(name)
            print(name, "was added successfully.")
        else:
            print("This reader already exists.")

    def get_info(self):
        return {
            "title": self.title,
            "author": self.author,
            "readers_count": len(self.readers)
        }

    def __str__(self):
        return (f"Book title: {self.title}\n"
                f"Author name: {self.author}\n"
                f"Number of readers: {len(self.readers)}")

    def __lt__(self, other):
        return self.pages < other.pages


book1 = Book("The Little Prince", "Antoine de Saint-Exupery", 120)
book2 = Book("The Blind Owl", "Sadegh Hedayat", 180)

book1.add_reader("Ali")
book1.add_reader("Mary")
book1.add_reader("Reza")

book2.add_reader("Sara")
book2.add_reader("Mohammad")

print("\nFirst Book Information:")
print(book1)

print("\nSecond Book Information:")
print(book2)

if book1 < book2:
    print("The first book has fewer pages.")
elif book2 < book1:
    print("The second book has fewer pages.")
else:
    print("Both books have the same number of pages.")

print("\nFirst book information as a dictionary:")
print(book1.get_info())
