from rest_framework import viewsets

from src.api.v1.serializers.product import ProductSerializer
from src.infra.database.models.product import Product


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
