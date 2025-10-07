from rest_framework import serializers

from src.infra.database.models.product import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'model',
            'release_date',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_name(self, value):
        if len(value) > 25:
            raise serializers.ValidationError(
                "Product name cannot be longer than 25 characters")
        return value

    def validate_release_date(self, value):
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError(
                "Release date cannot be in the future")
        return value
