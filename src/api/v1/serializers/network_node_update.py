from rest_framework import serializers

from src.infra.database.models.network_node import NetworkNode
from src.infra.database.models.product import Product


class NetworkNodeUpdateSerializer(serializers.ModelSerializer):
    product_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        source='products',
        required=False
    )

    class Meta:
        model = NetworkNode
        fields = [
            'name',
            'email',
            'country',
            'city',
            'street',
            'house_number',
            'supplier',
            'product_ids'
        ]
        extra_kwargs = {
            'name': {'required': False},
            'email': {'required': False},
            'country': {'required': False},
            'city': {'required': False},
            'street': {'required': False},
            'house_number': {'required': False},
            'supplier': {'required': False}
        }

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
