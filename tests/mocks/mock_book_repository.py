# from src.domain.book import Book

# class MockBookRepo:
#     def get_all_books(self):
#         return [Book(title="Test", author="Author")]
    
#     def add_book(self, book):
#         return "mock_id"
    
#     def find_book_by_name(self, query):
#         return [Book(title="Test", author="Author")]

from src.domain.book import Book
from typing import Optional

class MockBookRepo:
    def __init__(self):
        self.books = [Book(title="Test", author="Author", book_id="1")]
    
    def get_all_books(self):
        return self.books.copy()
    
    def add_book(self, book):
        self.books.append(book)
        return book.book_id
    
    def find_book_by_name(self, query):
        return [book for book in self.books if query in book.title.lower()]
    
    def get_book_by_id(self, book_id: str) -> Optional[Book]:
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None
    
    def update_book(self, book_id: str, book: Book) -> bool:
        for i, existing_book in enumerate(self.books):
            if existing_book.book_id == book_id:
                book.book_id = book_id
                self.books[i] = book
                return True
        return False
    
    def delete_book(self, book_id: str) -> bool:
        initial_count = len(self.books)
        self.books = [book for book in self.books if book.book_id != book_id]
        return len(self.books) < initial_count
    
    def update_book_by_name(self, title: str, book: Book) -> bool:
        for i, existing_book in enumerate(self.books):
            if existing_book.title.lower() == title.lower():
                book.book_id = existing_book.book_id
                self.books[i] = book
                return True
        return False

    def delete_book_by_name(self, title: str) -> bool:
        initial_count = len(self.books)
        self.books = [book for book in self.books if book.title.lower() != title.lower()]
        return len(self.books) < initial_count