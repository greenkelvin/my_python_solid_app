from typing import Protocol, Optional
from src.domain.book import Book

class BookRepositoryProtocol(Protocol):
    def get_all_books(self) -> list[Book]:
        ...
    
    def add_book(self, book: Book) -> str:
        ...

    def find_book_by_name(self, query: str) -> list[Book]:
        ...
    
    def get_book_by_id(self, book_id: str) -> Optional[Book]:
        ...
    
    def update_book(self, book_id: str, book: Book) -> bool:
        ...
    
    def delete_book(self, book_id: str) -> bool:
        ...

    def update_book_by_name(self, title: str, book: Book) -> bool:
        ...

    def delete_book_by_name(self, title: str) -> bool:
        ...