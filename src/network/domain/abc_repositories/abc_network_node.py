from abc import ABC, abstractmethod
from decimal import Decimal

from src.network.domain.entities.network_node import NetworkNodeEntity


class INetworkNodeRepository(ABC):
    @abstractmethod
    def get_by_id(self, node_id: int) -> NetworkNodeEntity | None:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[NetworkNodeEntity]:
        raise NotImplementedError

    @abstractmethod
    def get_by_country(self, country: str) -> list[NetworkNodeEntity]:
        raise NotImplementedError

    @abstractmethod
    def get_by_product_id(self, product_id: int) -> list[NetworkNodeEntity]:
        raise NotImplementedError

    @abstractmethod
    def get_with_debt_above_average(self) -> list[NetworkNodeEntity]:
        raise NotImplementedError

    @abstractmethod
    def create(self, node: NetworkNodeEntity) -> NetworkNodeEntity:
        raise NotImplementedError

    @abstractmethod
    def update(self, node: NetworkNodeEntity) -> NetworkNodeEntity:
        raise NotImplementedError

    @abstractmethod
    def delete(self, node_id: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def clear_debt(self, node_id: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def bulk_clear_debts(self, node_ids: list[int]) -> None:
        raise NotImplementedError

    @abstractmethod
    def increase_all_debts(self, amount: Decimal) -> None:
        raise NotImplementedError

    @abstractmethod
    def decrease_all_debts(self, amount: Decimal) -> None:
        raise NotImplementedError
