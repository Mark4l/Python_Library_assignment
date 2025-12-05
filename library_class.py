# Library Class Assignment – Scaffold

class Library:
# Static variable
    total_books = 0
    def __init__(self, genres=('Fiction', 'Non-Fiction','Science', 'Biography')):
         

        """
        Initialize a Library instance.
        books: list of dictionaries
        genres: tuple of allowed genres
        unique_authors: set of authors
        """
        self.books = []
        self.genres = genres
        self.unique_authors = set()


    def add_book(self, book):

        """
        Add a new book to the library.
        Update unique_authors and total_books.
        """
        self.books.append(book)
        self.unique_authors.add(book["author"])
        





    def update_book(self, title, new_info):
        """
        Update an existing book by title.
        """

        
        for book in self.books:
            if book["title"] == title:
                for key, value in new_info.items():
                    book[key] = value
                    print(f" '{title}' updated")
            else:
                print(f"Book {title} not found!")


            


    def search_book(self, title):
        """
        Search for a book by title.
        Return book dictionary or None.
        """
        for book in self.books:
            if book["title"] == title:
                return book
            else:
                return None

    def delete_book(self, title):
        """
        Delete a book by title.
        Update unique_authors and total_books.
        """
        
        for i, book in enumerate(self.books):
            if book["title"] == title:
                self.books.pop(i)

                Library.total_books -= 1
                print(f" Book {title} not found")
                




    def count_books(self):
        """
        Return the number of books in this instance.
        """
        return len(self.books)



    def list_titles(self):
        """
        Print all book titles alphabetically.
        """
        print("\n ALL Book Titles:")
        titles = []
        for book in self.books:
            titles.append(book["title"])

        titles.sort()
        
        for title in titles:
            print(f" - {title}")

            



    def list_authors(self):
        """
        Print all authors sorted alphabetically.
        """
        print("\n ALL AUTHORS")
        authors = sorted(self.unique_authors)

        for author in authors:
            print(f" - {author}")





    # --- Demo code for students to implement ---


if __name__ == "__main__":
            print("\n Step 1 : Creating Library")
            # 1. Instantiate library
            my_library = Library()
            print("Library Created Sucessfully")


            print("\n Step 2: Adding Books")
            # 2. Add books
            # book 1
            book1 = {
                "title" : "1984",
                "author" : "George Orwell",
                "year" : 1949,
                "genre" : "Fiction"
            }
            my_library.add_book(book1)

            book2 = {
                "title" : "Sapiens",
                "author" : ("Yuval Noah Harari"),
                "year" : 2011,
                "genre" : "Non-Fiction"
            }
            my_library.add_book(book2)

            book3 = {
                "title": "A Brief History of Time",
                "author": "Stephen Hawking",
                "year" : 1988,
                "genre" : "Science"

            }
            my_library.add_book(book3)

            book4 = {
                "title" : "Steve Jobs",
                "author" : "Walter Isaacson",
                "year" : 2011,
                "genre" : "Biography"
            }
            my_library.add_book(book4)

            book5 = {
                "title" : "Animal Farm",
                "author" : "George Orwell",
                "year" : 1945,
                "genre" : "Fiction"
           }
            my_library.add_book(book5)

            print(f"\n ALL books added!")

            print("\n Step 3: Updating a Book")
            # 3. Update a book

            my_library.update_book("Sapiens", {"year": 2015})
            updated_book = my_library.search_book("Sapiens")
            print(f" 'Sapiens' now has a new year {updated_book}")


            print("\n Step 4: Delete a Book")
            # 4. Delete a book
            my_library.delete_book("Animal Farm")
            print(f" Books remaining in Library: {my_library.count_books()}")
            print(f" Total books in ALL Libraries: {Library.total_books}")

            print("\n Step 5: Search for a book")
            # 5. Search for a book
            found = my_library.search_book("Sapiens")
            if found:
                print("Found:", found)
            else:
                print("Sapiens is not found")

            
            print("\n Step 6: List titles and authors")
            # 6. List titles and authors

            # Print Author
            my_library.list_authors()
            # Print Titles
            my_library.list_titles()

            print("\n Step 7: Count Books")
            # 7. Count books
            print(f"Books in this Library: {my_library.count_books()}")

            # 1. Why are tuples good for storing allowed genres?
            # They are good because they are immutable, their values cannot be changed
            
            # 2. Why is a set useful for authors
            # It automatically removes duplicates, if there are multiple books share an author, it will only appears once

            #3. Why is it beneficial to have a static variable tracking total books?
            # Allows the program to track the global number of books across all libraries

            # 4. When is using a dictionary for a book better than a list?
            # A dictionary stores data using key-value pairs, It is more descriptive, readable, and less error-prone.