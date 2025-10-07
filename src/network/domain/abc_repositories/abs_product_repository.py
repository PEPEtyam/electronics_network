from abc import abstractmethod, ABC

from src.network.domain.entities.product import ProductEntity


class IProductRepository(ABC):
    @abstractmethod
    def get_by_id(self, product_id: int) -> ProductEntity:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[ProductEntity]:
        raise NotImplementedError

    @abstractmethod
    def create(self, product: ProductEntity) -> ProductEntity:
        raise NotImplementedError

    @abstractmethod
    def update(self, product: ProductEntity) -> ProductEntity:
        raise NotImplementedError

    @abstractmethod
    def delete(self, product_id: int) -> None:
        raise NotImplementedError
