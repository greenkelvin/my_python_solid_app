import json
import os
from typing import Optional
from src.domain.checkout_history import CheckoutHistory
from src.repositories.checkout_history_repository_protocol import CheckoutHistoryRepositoryProtocol

class CheckoutHistoryRepository(CheckoutHistoryRepositoryProtocol):
    def __init__(self, filepath: str = "checkout_history.json"):
        self.filepath = filepath
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def get_all_checkouts(self) -> list[CheckoutHistory]:
        with open(self.filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [CheckoutHistory.from_dict(item) for item in data]

    def add_checkout(self, checkout: CheckoutHistory) -> str:
        checkouts = self.get_all_checkouts()
        checkouts.append(checkout)
        self._save(checkouts)
        return checkout.checkout_id

    def get_checkouts_by_book_id(self, book_id: str) -> list[CheckoutHistory]:
        checkouts = self.get_all_checkouts()
        return [c for c in checkouts if c.book_id == book_id]

    def get_active_checkout_by_book_id(self, book_id: str) -> Optional[CheckoutHistory]:
        checkouts = self.get_checkouts_by_book_id(book_id)
        for checkout in checkouts:
            if not checkout.is_returned():
                return checkout
        return None

    def update_checkout(self, checkout_id: str, checkout: CheckoutHistory) -> bool:
        checkouts = self.get_all_checkouts()
        for i, existing in enumerate(checkouts):
            if existing.checkout_id == checkout_id:
                checkout.checkout_id = checkout_id
                checkouts[i] = checkout
                self._save(checkouts)
                return True
        return False

    def _save(self, checkouts: list[CheckoutHistory]):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([c.to_dict() for c in checkouts], f, indent=2)
