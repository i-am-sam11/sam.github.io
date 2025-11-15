
class Book:
    def __init__(self, book_id: int, title: str, author: str, year: int):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.is_issued = False
    
    def __str__(self) -> str:
        status = "Issued" if self.is_issued else "Available"
        return f"ID: {self.book_id} | {self.title} by {self.author} ({self.year}) - {status}"


class Library:
    def __init__(self):
        self.books: list[Book] = []
    
    def add_book(self, book_id: int, title: str, author: str, year: int) -> None:
        # Prevent duplicate IDs
        if any(b.book_id == book_id for b in self.books):
            print(f"Book ID {book_id} already exists. Use a unique ID.")
            return
        book = Book(book_id, title, author, year)
        self.books.append(book)
        print(f"Book added: {title}")
    
    def display_books(self) -> None:
        if not self.books:
            print("No books in library")
            return
        print("\n--- All Books ---")
        for book in self.books:
            print(book)
    
    
    def binary_search_by_id(self, book_id: int) -> Book | None:
        
        sorted_books = sorted(self.books, key=lambda x: x.book_id)
        left, right = 0, len(sorted_books) - 1
        
        while left <= right:
            mid = (left + right) // 2
            mid_id = sorted_books[mid].book_id
            if mid_id == book_id:
                
                for b in self.books:
                    if b.book_id == book_id:
                        return b
                return sorted_books[mid]
            elif mid_id < book_id:
                left = mid + 1
            else:
                right = mid - 1
        return None
  
    def search_by_title(self, title: str) -> list[Book]:
        results: list[Book] = []
        for book in self.books:
            if title.lower() in book.title.lower():
                results.append(book)
        return results
    

    def search_by_author(self, author: str) -> list[Book]:
        results: list[Book] = []
        for book in self.books:
            if author.lower() in book.author.lower():
                results.append(book)
        return results
  
    def sort_by_title(self) -> None:
        self.books.sort(key=lambda x: x.title.lower())
        print("Books sorted by title")

    def sort_by_author(self) -> None:
        self.books.sort(key=lambda x: x.author.lower())
        print("Books sorted by author")
    
  
    def sort_by_year(self) -> None:
        self.books.sort(key=lambda x: x.year)
        print("Books sorted by year")
    
    def issue_book(self, book_id: int) -> None:
        book = self.binary_search_by_id(book_id)
        if book:
            if not book.is_issued:
                book.is_issued = True
                print(f"Book issued: {book.title}")
            else:
                print("Book is already issued")
        else:
            print("Book not found")
    
    def return_book(self, book_id: int) -> None:
        book = self.binary_search_by_id(book_id)
        if book:
            if book.is_issued:
                book.is_issued = False
                print(f"Book returned: {book.title}")
            else:
                print("Book was not issued")
        else:
            print("Book not found")
# ...existing code...
def main():
    library = Library()
    
    library.add_book(101, "The Great Gatsby", "F. Scott Fitzgerald", 1925)
    library.add_book(102, "To Kill a Mockingbird", "Harper Lee", 1960)
    library.add_book(103, "1984", "George Orwell", 1949)
    library.add_book(104, "Pride and Prejudice", "Jane Austen", 1813)
    library.add_book(105, "The Catcher in the Rye", "J.D. Salinger", 1951)
    
    while True:
        print("\n=== Library Management System ===")
        print("1. Display all books")
        print("2. Add a book")
        print("3. Search book by ID")
        print("4. Search books by title")
        print("5. Search books by author")
        print("6. Sort books by title")
        print("7. Sort books by author")
        print("8. Sort books by year")
        print("9. Issue a book")
        print("10. Return a book")
        print("11. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            library.display_books()
        
        elif choice == '2':
            try:
                book_id = int(input("Enter book ID: "))
                title = input("Enter title: ")
                author = input("Enter author: ")
                year = int(input("Enter year: "))
            except ValueError:
                print("Invalid input. ID and year must be integers.")
                continue
            library.add_book(book_id, title, author, year)
        
        elif choice == '3':
            try:
                book_id = int(input("Enter book ID to search: "))
            except ValueError:
                print("Invalid ID.")
                continue
            book = library.binary_search_by_id(book_id)
            if book:
                print(f"\nFound: {book}")
            else:
                print("Book not found")
        
        elif choice == '4':
            title = input("Enter title to search: ")
            results = library.search_by_title(title)
            if results:
                print("\n--- Search Results ---")
                for book in results:
                    print(book)
            else:
                print("No books found")
        
        elif choice == '5':
            author = input("Enter author to search: ")
            results = library.search_by_author(author)
            if results:
                print("\n--- Search Results ---")
                for book in results:
                    print(book)
            else:
                print("No books found")
        
        elif choice == '6':
            library.sort_by_title()
            library.display_books()
        
        elif choice == '7':
            library.sort_by_author()
            library.display_books()
        
        elif choice == '8':
            library.sort_by_year()
            library.display_books()
        
        elif choice == '9':
            try:
                book_id = int(input("Enter book ID to issue: "))
            except ValueError:
                print("Invalid ID.")
                continue
            library.issue_book(book_id)
        
        elif choice == '10':
            try:
                book_id = int(input("Enter book ID to return: "))
            except ValueError:
                print("Invalid ID.")
                continue
            library.return_book(book_id)
        
        elif choice == '11':
            print("Thank you for using the Library Management System!")
            break
        
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()