from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime, timedelta
import uuid

CHECKOUT_DURATION_DAYS = 30

@dataclass
class CheckoutHistory:
    book_id: str
    email: str
    checkout_date: str = field(default_factory=lambda: datetime.now().isoformat())
    due_date: str = field(default_factory=lambda: (datetime.now() + timedelta(days=CHECKOUT_DURATION_DAYS)).isoformat())
    return_date: Optional[str] = None
    checkout_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def check_in(self):
        self.return_date = datetime.now().isoformat()

    def is_returned(self) -> bool:
        return self.return_date is not None

    def is_overdue(self) -> bool:
        if self.is_returned():
            return False
        return datetime.now() > datetime.fromisoformat(self.due_date)

    def days_until_due(self) -> int:
        if self.is_returned():
            return 0
        delta = datetime.fromisoformat(self.due_date) - datetime.now()
        return delta.days

    @classmethod
    def from_dict(cls, data: dict) -> 'CheckoutHistory':
        return cls(**data)

    def to_dict(self) -> dict:
        return {
            "checkout_id": self.checkout_id,
            "book_id": self.book_id,
            "email": self.email,
            "checkout_date": self.checkout_date,
            "due_date": self.due_date,
            "return_date": self.return_date
        }
