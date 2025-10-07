from rest_framework import serializers

from src.infra.database.models.network_node import NetworkNode
from src.infra.database.models.product import Product


class NetworkNodeCreateSerializer(serializers.ModelSerializer):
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

    def validate_name(self, value):
        if len(value) > 50:
            raise serializers.ValidationError(
                "Name cannot be longer than 50 characters")
        return value