from rest_framework.exceptions import ValidationError

from src.network.app_layer.validators.network_node_validator import \
    NetworkNodeValidator
from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.entities.network_node import NetworkNodeEntity
from src.network.domain.services.network_node_service import NetworkNodeService


class UpdateNetworkNodeUseCase:
    def __init__(self, repository: INetworkNodeRepository,
                 service: NetworkNodeService):
        self._repository = repository
        self._service = service
        self._validator = NetworkNodeValidator()

    def execute(
            self,
            node_id: int,
            name: str | None = None,
            email: str | None = None,
            country: str | None = None,
            city: str | None = None,
            street: str | None = None,
            house_number: str | None = None,
            supplier_id: int | None = None,
    ) -> NetworkNodeEntity:
        existing_node = self._repository.get_by_id(node_id)
        if not existing_node:
            raise ValidationError("Network node not found")

        if name is not None:
            self._validator.validate_name(name)
            existing_node.name = name

        if email is not None:
            self._validator.validate_email(email)
            existing_node.email = email

        if any([country, city, street, house_number]):
            country = country or existing_node.country
            city = city or existing_node.city
            street = street or existing_node.street
            house_number = house_number or existing_node.house_number

            self._validator.validation_address(country, city, street,
                                             house_number)
            existing_node.country = country
            existing_node.city = city
            existing_node.street = street
            existing_node.house_number = house_number

        if supplier_id is not None:
            if not self._service.validate_supplier(existing_node, supplier_id):
                raise ValidationError("Invalid supplier")
            existing_node.supplier_id = supplier_id
            existing_node.hierarchy_level = self._service.calculate_hierarchy_level(
                supplier_id)

        return self._repository.update(existing_node)