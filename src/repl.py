from src.services.book_generator_service_V2 import generate_books_json
from src.services.book_generator_bad_data_service import generate_books
from src.domain.book import Book
from src.services.book_service import BookService
from src.services.book_analytics_service import BookAnalyticsService
from src.services.checkout_history_service import CheckoutHistoryService
from src.repositories.book_repository import BookRepository
from src.repositories.checkout_history_repository import CheckoutHistoryRepository
import requests
import json

class BookREPL:
    def __init__(self, book_service, book_analytics_service, checkout_history_service):
        self.running = True
        self.book_service = book_service
        self.book_analytics_service = book_analytics_service
        self.checkout_history_service = checkout_history_service

    def _format_output(self, data):
        """Format data as pretty-printed JSON for display."""
        if isinstance(data, list):
            return json.dumps([item.to_dict() if hasattr(item, 'to_dict') else item for item in data], indent=2)
        elif hasattr(data, 'to_dict'):
            return json.dumps(data.to_dict(), indent=2)
        elif isinstance(data, dict):
            return json.dumps(data, indent=2)
        return str(data)

    def start(self):
        print("Welcome to the book app! Type 'help' for a list of commands!")
        while self.running:
            cmd = input(">>>").strip()
            self.handle_command(cmd)

    def handle_command(self, cmd):
        if cmd == "exit":
            self.running = False
            print("Goodbye!")
        elif cmd == "getAllRecords":
            self.get_all_records()
        elif cmd == "addBook":
            self.add_book()
        elif cmd == "findByName":
            self.find_book_by_name()
        elif cmd == "getBookById":
            self.get_book_by_id()
        elif cmd == "updateBook":
            self.update_book()
        elif cmd == "deleteBook":
            self.delete_book()
        elif cmd == "updateBookByName":
            self.update_book_by_name()
        elif cmd == "deleteBookByName":
            self.delete_book_by_name()
        elif cmd == "getJoke":
            self.get_joke()
        elif cmd == "getAveragePrice":
            self.get_average_price()
        elif cmd == "getTopBooks":
            self.get_top_books()
        elif cmd == "getValueScores":
            self.get_value_scores()
        elif cmd == "getMedianPriceByGenre":
            self.get_median_price_by_genre()
        elif cmd == "getMostPopularGenreByYear":
            self.get_most_popular_genre_by_year()
        elif cmd == "checkOutBook":
            self.check_out_book()
        elif cmd == "checkInBook":
            self.check_in_book()
        elif cmd == "checkoutHistory":
            self.checkout_history()
        elif cmd == "dueDateWarnings":
            self.due_date_warnings()
        elif cmd == "chartGenres":
            self.chart_genres()
        elif cmd == "chartTopRated":
            self.chart_top_rated()
        elif cmd == "chartPriceVsRating":
            self.chart_price_vs_rating()
        elif cmd == "chartBooksByYear":
            self.chart_books_by_year()
        elif cmd == "chartAvailability":
            self.chart_availability()
        elif cmd == "help":
            print("Available commands: addBook, getAllRecords, findByName, getBookById, updateBook, deleteBook, updateBookByName, deleteBookByName, checkOutBook, checkInBook, checkoutHistory, dueDateWarnings, getJoke, getAveragePrice, getTopBooks, getValueScores, getMedianPriceByGenre, getMostPopularGenreByYear, chartGenres, chartTopRated, chartPriceVsRating, chartBooksByYear, chartAvailability, help, exit")
        else:
            print("Please use a valid command!")

    def get_average_price(self):
        books = self.book_service.get_all_books()
        avg_price = self.book_analytics_service.average_price(books)
        print(f"Average price: ${avg_price:.2f}")

    def get_top_books(self):
        books = self.book_service.get_all_books()
        top_rated_books = self.book_analytics_service.top_rated(books)
        print(self._format_output(top_rated_books))
        
    def get_value_scores(self):
        books = self.book_service.get_all_books()
        value_scores = self.book_analytics_service.value_scores(books)
        print(self._format_output(value_scores))

    def get_median_price_by_genre(self):
        books = self.book_service.get_all_books()
        median_price_dict = self.book_analytics_service.median_price_by_genre(books)
        print(self._format_output(median_price_dict))

    def get_most_popular_genre_by_year(self):
        books = self.book_service.get_all_books()
        most_popular = self.book_analytics_service.most_popular_genre_by_year(books)
        print(self._format_output(most_popular))

    def chart_genres(self):
        books = self.book_service.get_all_books()
        self.book_analytics_service.chart_genre_distribution(books)

    def chart_top_rated(self):
        books = self.book_service.get_all_books()
        self.book_analytics_service.chart_top_genres_by_rating(books)

    def chart_price_vs_rating(self):
        books = self.book_service.get_all_books()
        self.book_analytics_service.chart_price_vs_rating(books)

    def chart_books_by_year(self):
        books = self.book_service.get_all_books()
        self.book_analytics_service.chart_books_by_year(books)

    def chart_availability(self):
        books = self.book_service.get_all_books()
        self.book_analytics_service.chart_availability(books)

    def get_joke(self):
        try:
            url = 'https://api.chucknorris.io/jokes/random'
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            print(response.json()['value'])
        except requests.exceptions.Timeout:
            print("Request timed out.")
        except requests.exceptions.HTTPError as e:
            print(f"HTTP error occurred: {e}")
        except requests.exceptions.RequestException as e:
            print(f"Something else went wrong: {e}")

    def find_book_by_name(self):
        query = input("Enter book title to search: ").strip().lower()
        if not query:
            print("Search query cannot be empty.")
            return
        books = self.book_service.find_book_by_name(query)
        print(self._format_output(books))

    def get_all_records(self):
        books = self.book_service.get_all_books()
        print(self._format_output(books))

    def add_book(self):
        try:
            print("Please enter the book details:")
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            if not title or not author:
                print("Title and author are required.")
                return
            book = Book(title=title, author=author)
            new_book_id = self.book_service.add_book(book)
            print(f"Book added with ID: {new_book_id}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def get_book_by_id(self):
        try:
            book_id = input("Enter book ID: ").strip()
            if not book_id:
                print("Book ID cannot be empty.")
                return
            book = self.book_service.get_book_by_id(book_id)
            print(self._format_output(book))
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def update_book(self):
        try:
            book_id = input("Enter book ID to update: ").strip()
            print("Enter new book details (leave blank to keep current value):")
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            
            current_book = self.book_service.get_book_by_id(book_id)
            
            if title:
                current_book.title = title
            if author:
                current_book.author = author
            
            self.book_service.update_book(book_id, current_book)
            print(f"Book {book_id} updated successfully")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def delete_book(self):
        try:
            book_id = input("Enter book ID to delete: ").strip()
            self.book_service.delete_book(book_id)
            print(f"Book {book_id} deleted successfully")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def update_book_by_name(self):
        try:
            title = input("Enter book title to update: ").strip().lower()
            print("Enter new book details (leave blank to keep current value):")
            new_title = input("New Title: ")
            new_author = input("New Author: ")
            
            books = self.book_service.find_book_by_name(title)
            if not books:
                print(f"Book with title '{title}' not found")
                return
            
            current_book = books[0]
            if new_title:
                current_book.title = new_title
            if new_author:
                current_book.author = new_author
            
            self.book_service.update_book_by_name(title, current_book)
            print(f"Book '{title}' updated successfully")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def check_out_book(self):
        try:
            book_id = input("Enter book ID to check out: ").strip()
            if not book_id:
                print("Book ID cannot be empty.")
                return
            email = input("Enter your email: ").strip()
            if not email or "@" not in email:
                print("A valid email address is required.")
                return
            checkout = self.checkout_history_service.check_out_book(book_id, email)
            print(f"Book checked out successfully. Due date: {checkout.due_date}")
            print(self._format_output(checkout))
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def check_in_book(self):
        try:
            book_id = input("Enter book ID to check in: ").strip()
            if not book_id:
                print("Book ID cannot be empty.")
                return
            checkout = self.checkout_history_service.check_in_book(book_id)
            print("Book checked in successfully.")
            print(self._format_output(checkout))
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def checkout_history(self):
        try:
            book_id = input("Enter book ID to view history (leave blank for all): ").strip()
            if book_id:
                history = self.checkout_history_service.get_checkout_history(book_id)
            else:
                history = self.checkout_history_service.get_all_checkouts()
            if not history:
                print("No checkout history found.")
                return
            print(self._format_output(history))
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def due_date_warnings(self):
        try:
            warnings = self.checkout_history_service.get_due_date_warnings()
            if not warnings:
                print("No due date warnings at this time.")
                return
            print(self._format_output(warnings))
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def delete_book_by_name(self):
        try:
            title = input("Enter book title to delete: ").strip().lower()
            if not title:
                print("Book title cannot be empty.")
                return
            self.book_service.delete_book_by_name(title)
            print(f"Book '{title}' deleted successfully")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

if __name__ == '__main__':
    generate_books_json()
    generate_books()
    repo = BookRepository('books.json')
    checkout_repo = CheckoutHistoryRepository('checkout_history.json')
    book_serv = BookService(repo)
    book_analytics_serv = BookAnalyticsService()
    checkout_serv = CheckoutHistoryService(checkout_repo, repo)
    repl = BookREPL(book_serv, book_analytics_serv, checkout_serv)
    repl.start()