import datetime
from dataclasses import dataclass


@dataclass
class ProductEntity:
    id: int
    name: str
    model: str
    release_date: datetime

    def __post_init__(self):
        if len(self.name) > 25:
            raise ValueError(
                "Product name cannot be longer than 25 characters")