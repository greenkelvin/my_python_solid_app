# from unittest.mock import Mock
# import pytest
# import src.services.book_service as book_service
# from tests.mocks.mock_book_repository import MockBookRepo

# def test_get_all_books_positive():
#     # AAA - Arrange Act Assert
#     repo = MockBookRepo()
#     svc =  book_service.BookService(repo)
#     books = svc.get_all_books()
#     assert len(books) == 1

# def test_book_find_name_negative():
#     name = 3
#     repo = MockBookRepo()
#     svc = book_service.BookService(repo)
    
#     with pytest.raises(TypeError) as e:
#         book = svc.find_book_by_name(name)
#     assert str(e.value) == "Expected str, got something else"

from unittest.mock import Mock
import pytest
import src.services.book_service as book_service
from src.domain.book import Book
from tests.mocks.mock_book_repository import MockBookRepo

def test_get_all_books_positive():
    # AAA - Arrange Act Assert
    repo = MockBookRepo()
    svc =  book_service.BookService(repo)
    books = svc.get_all_books()
    assert len(books) == 1

def test_book_find_name_negative():
    name = 3
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    
    with pytest.raises(TypeError) as e:
        book = svc.find_book_by_name(name)
    assert str(e.value) == "Expected str, got something else"

def test_get_book_by_id_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    book = svc.get_book_by_id("1")
    assert book.title == "Test"
    assert book.author == "Author"

def test_get_book_by_id_not_found():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(ValueError) as e:
        svc.get_book_by_id("nonexistent")
    assert "not found" in str(e.value)

def test_get_book_by_id_invalid_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError):
        svc.get_book_by_id(123)

def test_update_book_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    updated_book = Book(title="Updated Title", author="Updated Author")
    result = svc.update_book("1", updated_book)
    assert result is True
    book = svc.get_book_by_id("1")
    assert book.title == "Updated Title"
    assert book.author == "Updated Author"

def test_update_book_not_found():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    new_book = Book(title="New", author="Author")
    with pytest.raises(ValueError) as e:
        svc.update_book("nonexistent", new_book)
    assert "not found" in str(e.value)

def test_update_book_invalid_book_id_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    new_book = Book(title="New", author="Author")
    with pytest.raises(TypeError):
        svc.update_book(123, new_book)

def test_update_book_invalid_book_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError):
        svc.update_book("1", "not a book")

def test_delete_book_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    result = svc.delete_book("1")
    assert result is True
    with pytest.raises(ValueError):
        svc.get_book_by_id("1")

def test_delete_book_not_found():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(ValueError) as e:
        svc.delete_book("nonexistent")
    assert "not found" in str(e.value)

def test_delete_book_invalid_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError):
        svc.delete_book(123)

def test_update_book_by_name_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    updated_book = Book(title="New Title", author="New Author")
    result = svc.update_book_by_name("Test", updated_book)
    assert result is True
    books = svc.find_book_by_name("new title")
    assert len(books) == 1
    assert books[0].author == "New Author"

def test_update_book_by_name_not_found():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    new_book = Book(title="Different", author="Author")
    with pytest.raises(ValueError) as e:
        svc.update_book_by_name("Nonexistent", new_book)
    assert "not found" in str(e.value)

def test_update_book_by_name_invalid_title_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    new_book = Book(title="New", author="Author")
    with pytest.raises(TypeError):
        svc.update_book_by_name(123, new_book)

def test_update_book_by_name_invalid_book_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError):
        svc.update_book_by_name("Test", "not a book")

def test_delete_book_by_name_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    result = svc.delete_book_by_name("Test")
    assert result is True
    books = svc.find_book_by_name("test")
    assert len(books) == 0

def test_delete_book_by_name_not_found():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(ValueError) as e:
        svc.delete_book_by_name("Nonexistent")
    assert "not found" in str(e.value)

def test_delete_book_by_name_invalid_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError):
        svc.delete_book_by_name(123)