from rest_framework import serializers

from src.api.v1.serializers.product import ProductSerializer
from src.infra.database.models.network_node import NetworkNode
from src.infra.database.models.product import Product


class NetworkNodeDetailSerializer(serializers.ModelSerializer):
    supplier_name = serializers.CharField(
        source='supplier.name',
        read_only=True,
    )
    products = ProductSerializer(many=True, read_only=True)
    product_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        source='products',
        write_only=True,
        required=False
    )

    class Meta:
        model = NetworkNode
        fields = [
            'id',
            'name',
            'email',
            'country',
            'city',
            'street',
            'house_number',
            'supplier',
            'supplier_name',
            'debt',
            'hierarchy_level',
            'products',
            'product_ids',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'hierarchy_level', 'created_at',
                            'updated_at', 'debt']

    def validate_name(self, value):
        if len(value) > 50:
            raise serializers.ValidationError(
                "Name cannot be longer than 50 characters")
        return value

    def validate_supplier(self, value):
        if self.instance and value and value.id == self.instance.id:
            raise serializers.ValidationError(
                "Node cannot be its own supplier")
        return value