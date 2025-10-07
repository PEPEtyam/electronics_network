from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.entities.network_node import NetworkNodeEntity


class NetworkNodeService:
    def __init__(self, repository: INetworkNodeRepository):
        self._repository = repository

    def calculate_hierarchy_level(self, supplier_id: int | None) -> int:
        if supplier_id is None:
            return 0

        supplier = self._repository.get_by_id(supplier_id)
        if supplier is None:
            return 0

        return supplier.hierarchy_level + 1

    def validate_supplier(self, node: NetworkNodeEntity,
                          supplier_id: int | None) -> bool:
        if supplier_id is None:
            return True

        supplier = self._repository.get_by_id(supplier_id)
        if supplier is None:
            return False

        if node.id and supplier_id == node.id:
            return False

        return True