from dataclasses import dataclass


@dataclass(frozen=True)
class Address:
    country: str
    city: str
    street: str
    house_number: str

    @property
    def full_address(self) -> str:
        return f"{self.country}, {self.city}, {self.street}, {self.house_number}"

    def __str__(self) -> str:
        return self.full_address
