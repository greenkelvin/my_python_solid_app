from typing import Protocol, Optional
from src.domain.checkout_history import CheckoutHistory

class CheckoutHistoryRepositoryProtocol(Protocol):
    def get_all_checkouts(self) -> list[CheckoutHistory]:
        ...

    def add_checkout(self, checkout: CheckoutHistory) -> str:
        ...

    def get_checkouts_by_book_id(self, book_id: str) -> list[CheckoutHistory]:
        ...

    def get_active_checkout_by_book_id(self, book_id: str) -> Optional[CheckoutHistory]:
        ...

    def update_checkout(self, checkout_id: str, checkout: CheckoutHistory) -> bool:
        ...
