import django_filters
from src.infra.database.models.network_node import NetworkNode


class NetworkNodeFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(
        field_name='country',
        lookup_expr='iexact',
        label='Country name'
    )

    city = django_filters.CharFilter(
        field_name='city',
        lookup_expr='iexact',
        label='City name'
    )

    product_id = django_filters.NumberFilter(
        field_name='products__id',
        label='Product ID'
    )

    # Фильтр по диапазону задолженности
    debt_min = django_filters.NumberFilter(
        field_name='debt',
        lookup_expr='gte',
        label='Min debt'
    )

    debt_max = django_filters.NumberFilter(
        field_name='debt',
        lookup_expr='lte',
        label='Max debt'
    )

    hierarchy_level = django_filters.NumberFilter(
        field_name='hierarchy_level',
        label='Hierarchy level'
    )

    class Meta:
        model = NetworkNode
        fields = [
            'country',
            'city',
            'product_id',
            'debt_min',
            'debt_max',
            'hierarchy_level'
        ]