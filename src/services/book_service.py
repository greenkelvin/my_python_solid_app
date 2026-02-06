from typing import Optional
from src.repositories.book_repository_protocol import BookRepositoryProtocol
from src.domain.book import Book

class BookService:
    def __init__(self, repo: BookRepositoryProtocol):
        self.repo = repo

    def get_all_books(self) -> list[Book]:
        return self.repo.get_all_books()
    
    def add_book(self, book: Book) -> str:
        return self.repo.add_book(book)
    
    def find_book_by_name(self, query: str) -> list[Book]:
        if not isinstance(query, str):
            raise TypeError("Expected str, got something else")
        return self.repo.find_book_by_name(query)
    
    def get_book_by_id(self, book_id: str) -> Optional[Book]:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")
        book = self.repo.get_book_by_id(book_id)
        if book is None:
            raise ValueError(f"Book with ID {book_id} not found")
        return book
    
    def update_book(self, book_id: str, book: Book) -> bool:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")
        if not isinstance(book, Book):
            raise TypeError("Expected Book object")
        success = self.repo.update_book(book_id, book)
        if not success:
            raise ValueError(f"Book with ID {book_id} not found")
        return success
    
    def delete_book(self, book_id: str) -> bool:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")
        success = self.repo.delete_book(book_id)
        if not success:
            raise ValueError(f"Book with ID {book_id} not found")
        return success
    
    def update_book_by_name(self, title: str, book: Book) -> bool:
        if not isinstance(title, str):
            raise TypeError("Expected str for title, got something else")
        if not isinstance(book, Book):
            raise TypeError("Expected Book object")
        success = self.repo.update_book_by_name(title, book)
        if not success:
            raise ValueError(f"Book with title '{title}' not found")
        return success

    def delete_book_by_name(self, title: str) -> bool:
        if not isinstance(title, str):
            raise TypeError("Expected str for title, got something else")
        success = self.repo.delete_book_by_name(title)
        if not success:
            raise ValueError(f"Book with title '{title}' not found")
        return success