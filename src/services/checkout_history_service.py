from src.domain.checkout_history import CheckoutHistory
from src.repositories.checkout_history_repository_protocol import CheckoutHistoryRepositoryProtocol
from src.repositories.book_repository_protocol import BookRepositoryProtocol

class CheckoutHistoryService:
    def __init__(self, checkout_repo: CheckoutHistoryRepositoryProtocol, book_repo: BookRepositoryProtocol):
        self.checkout_repo = checkout_repo
        self.book_repo = book_repo

    def check_out_book(self, book_id: str, email: str) -> CheckoutHistory:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")
        if not isinstance(email, str) or "@" not in email:
            raise ValueError("A valid email address is required")

        book = self.book_repo.get_book_by_id(book_id)
        if book is None:
            raise ValueError(f"Book with ID {book_id} not found")
        
        book.check_out()
        self.book_repo.update_book(book_id, book)

        checkout = CheckoutHistory(book_id=book_id, email=email)
        self.checkout_repo.add_checkout(checkout)
        return checkout

    def check_in_book(self, book_id: str) -> CheckoutHistory:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")

        book = self.book_repo.get_book_by_id(book_id)
        if book is None:
            raise ValueError(f"Book with ID {book_id} not found")

        active_checkout = self.checkout_repo.get_active_checkout_by_book_id(book_id)
        if active_checkout is None:
            raise ValueError(f"No active checkout found for book {book_id}")

        book.check_in()
        self.book_repo.update_book(book_id, book)

        active_checkout.check_in()
        self.checkout_repo.update_checkout(active_checkout.checkout_id, active_checkout)
        return active_checkout

    def get_checkout_history(self, book_id: str) -> list[CheckoutHistory]:
        if not isinstance(book_id, str):
            raise TypeError("Expected str for book_id, got something else")
        return self.checkout_repo.get_checkouts_by_book_id(book_id)

    def get_all_checkouts(self) -> list[CheckoutHistory]:
        return self.checkout_repo.get_all_checkouts()

    def get_due_date_warnings(self, days_warning: int = 7) -> list[dict]:
        """Returns active checkouts that are overdue or due within `days_warning` days."""
        checkouts = self.checkout_repo.get_all_checkouts()
        warnings = []

        for checkout in checkouts:
            if checkout.is_returned():
                continue

            book = self.book_repo.get_book_by_id(checkout.book_id)
            book_title = book.title if book else "Unknown"

            if checkout.is_overdue():
                warnings.append({
                    "book_id": checkout.book_id,
                    "book_title": book_title,
                    "email": checkout.email,
                    "due_date": checkout.due_date,
                    "status": "OVERDUE",
                    "days_overdue": abs(checkout.days_until_due())
                })
            elif checkout.days_until_due() <= days_warning:
                warnings.append({
                    "book_id": checkout.book_id,
                    "book_title": book_title,
                    "email": checkout.email,
                    "due_date": checkout.due_date,
                    "status": "DUE SOON",
                    "days_until_due": checkout.days_until_due()
                })

        return warnings
