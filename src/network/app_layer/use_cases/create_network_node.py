import datetime
from decimal import Decimal

from src.network.app_layer.validators.network_node_validator import \
    NetworkNodeValidator
from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.entities.network_node import NetworkNodeEntity
from src.network.domain.services.network_node_service import NetworkNodeService


class CreateNetworkNodeUseCase:
    def __init__(self, repository: INetworkNodeRepository,
                 service: NetworkNodeService):
        self._repository = repository
        self._service = service
        self._validator = NetworkNodeValidator()

    def execute(
            self,
            name: str,
            email: str,
            country: str,
            city: str,
            street: str,
            house_number: str,
            supplier_id: int | None = None,
            debt: Decimal = Decimal('0'),
    ) -> NetworkNodeEntity:
        self._validator.validate_name(name)
        self._validator.validate_email(email)
        self._validator.validation_address(country, city, street, house_number)

        hierarchy_level = self._service.calculate_hierarchy_level(supplier_id)

        node = NetworkNodeEntity(
            name=name,
            email=email,
            country=country,
            city=city,
            street=street,
            house_number=house_number,
            supplier_id=supplier_id,
            debt=debt,
            created_at=datetime.datetime.now(),
            hierarchy_level=hierarchy_level,
        )

        return self._repository.create(node)