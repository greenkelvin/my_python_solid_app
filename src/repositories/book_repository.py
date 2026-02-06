import json
from typing import Optional
from src.domain.book import Book
from src.repositories.book_repository_protocol import BookRepositoryProtocol

class BookRepository(BookRepositoryProtocol):
    def __init__(self, filepath: str="books.json"):
        self.filepath = filepath

    def get_all_books(self) -> list[Book]:
        with open(self.filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [Book.from_dict(item) for item in data]
    
    def add_book(self, book: Book) -> str:
        books = self.get_all_books()
        books.append(book)
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([book.to_dict() for book in books], f, indent=2)
        return book.book_id
    
    def find_book_by_name(self, query: str) -> list[Book]:
        books = self.get_all_books()
        return [book for book in books if query in book.title.lower()]
    
    def get_book_by_id(self, book_id: str) -> Optional[Book]:
        books = self.get_all_books()
        for book in books:
            if book.book_id == book_id:
                return book
        return None
    
    def update_book(self, book_id: str, book: Book) -> bool:
        books = self.get_all_books()
        for i, existing_book in enumerate(books):
            if existing_book.book_id == book_id:
                book.book_id = book_id
                books[i] = book
                with open(self.filepath, 'w', encoding='utf-8') as f:
                    json.dump([b.to_dict() for b in books], f, indent=2)
                return True
        return False
    
    def delete_book(self, book_id: str) -> bool:
        books = self.get_all_books()
        initial_count = len(books)
        books = [book for book in books if book.book_id != book_id]
        if len(books) < initial_count:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump([book.to_dict() for book in books], f, indent=2)
            return True
        return False
    
    def update_book_by_name(self, title: str, book: Book) -> bool:
        books = self.get_all_books()
        for i, existing_book in enumerate(books):
            if existing_book.title.lower() == title.lower():
                book.book_id = existing_book.book_id
                books[i] = book
                with open(self.filepath, 'w', encoding='utf-8') as f:
                    json.dump([b.to_dict() for b in books], f, indent=2)
                return True
        return False

    def delete_book_by_name(self, title: str) -> bool:
        books = self.get_all_books()
        initial_count = len(books)
        books = [book for book in books if book.title.lower() != title.lower()]
        if len(books) < initial_count:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump([book.to_dict() for book in books], f, indent=2)
            return True
        return False