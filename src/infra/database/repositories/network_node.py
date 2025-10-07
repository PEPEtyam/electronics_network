from decimal import Decimal

from django.db.models import Avg, F, When, Case, DecimalField

from src.infra.database.models.network_node import NetworkNode
from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.entities.network_node import NetworkNodeEntity


class NetworkNodeRepository(INetworkNodeRepository):

    @staticmethod
    def _to_entity(model: NetworkNode) -> NetworkNodeEntity:
        return NetworkNodeEntity(
            id=model.id,
            name=model.name,
            email=model.email,
            country=model.country,
            city=model.city,
            street=model.street,
            house_number=model.house_number,
            supplier_id=model.supplier,
            debt=model.debt,
            created_at=model.created_at,
            hierarchy_level=model.hierarchy_level,
        )

    @staticmethod
    def _to_model(entity: NetworkNodeEntity, model: NetworkNode | None = None) -> NetworkNode:
        model.name = entity.name
        model.email = entity.email
        model.country = entity.country
        model.city = entity.city
        model.street = entity.street
        model.house_number = entity.house_number
        model.supplier_id = entity.supplier_id
        model.debt = entity.debt
        model.hierarchy_level = entity.hierarchy_level

        return model

    def get_by_id(self, node_id: int) -> NetworkNodeEntity | None:
        try:
            model = NetworkNode.objects.get(id=node_id)
            return self._to_entity(model)
        except NetworkNode.DoesNotExist:
            return None

    def get_all(self) -> list[NetworkNodeEntity]:
        models = NetworkNode.objects.all()
        return [self._to_entity(m) for m in models]

    def get_by_country(self, country: str) -> list[NetworkNodeEntity]:
        models = NetworkNode.objects.filter(country=country)
        return [self._to_entity(m) for m in models]

    def get_with_debt_above_average(self) -> list[NetworkNodeEntity]:
        avg_debt = NetworkNode.objects.aggregate(avg_debt=Avg('debt'))[
                       'avg_debt'] or Decimal('0')
        models = NetworkNode.objects.filter(debt__gt=avg_debt)
        return [self._to_entity(m) for m in models]

    def get_by_product_id(self, product_id: int) -> list[NetworkNodeEntity]:
        models = NetworkNode.objects.filter(products__id=product_id)
        return [self._to_entity(m) for m in models]

    def create(self, node: NetworkNodeEntity) -> NetworkNodeEntity:
        model = self._to_model(node)
        model.save()
        return self._to_entity(model)

    def update(self, node: NetworkNodeEntity) -> NetworkNodeEntity:
        try:
            model = NetworkNode.objects.get(id=node.id)
            model = self._to_model(node, model)
            model.save()
            return self._to_entity(model)
        except NetworkNode.DoesNotExist:
            raise ValueError("Network node not found")

    def delete(self, node_id: int) -> None:
        NetworkNode.objects.filter(id=node_id).delete()

    def clear_debt(self, node_id: int) -> None:
        NetworkNode.objects.filter(id=node_id).update(debt=Decimal('0'))

    def bulk_clear_debts(self, node_ids: list[int]) -> None:
        NetworkNode.objects.filter(id__in=node_ids).update(
            debt=Decimal('0'))

    def increase_all_debts(self, amount: Decimal) -> None:
        NetworkNode.objects.update(debt=F('debt') + amount)

    def decrease_all_debts(self, amount: Decimal) -> None:
        NetworkNode.objects.update(
            debt=Case(
                When(debt__lte=amount, then=Decimal('0')),
                default=F('debt') - amount,
                output_field=DecimalField()
            )
        )