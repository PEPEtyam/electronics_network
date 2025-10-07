import datetime
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class NetworkNodeEntity:
    id: int | None
    name: str
    email: str
    country: str
    city: str
    street: str
    house_number: str
    debt: Decimal
    created_at: datetime
    hierarchy_level: int
    supplier_id: int | None = None

    def __post_init__(self):
        if self.debt < 0:
            raise ValueError("Debt cannot be negative")
        if len(self.name) > 50:
            raise ValueError("Name cannot be longer than 50 characters")
