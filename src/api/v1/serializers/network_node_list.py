from rest_framework import serializers

from src.api.v1.serializers.product import ProductSerializer
from src.infra.database.models.network_node import NetworkNode


class NetworkNodeListSerializer(serializers.ModelSerializer):
    supplier_name = serializers.CharField(
        source="supplier.name",
        read_only=True,
    )
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = NetworkNode
        fields = [
            "id",
            "name",
            "email",
            "country",
            "city",
            "street",
            "house_number",
            "supplier",
            "supplier_name",
            "debt",
            "hierarchy_level",
            "products",
            "created_at",
        ]
        read_only_fields = ["id", "hierarchy_level", "created_at", "debt"]
