from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Debt:
    amount: Decimal

    def increase(self, amount: Decimal) -> "Debt":
        return Debt(self.amount + amount)

    def decrease(self, amount: Decimal) -> "Debt":
        new_amount = max(Decimal("0"), self.amount - amount)
        return Debt(new_amount)

    def __str__(self) -> str:
        return f"{self.amount}"
