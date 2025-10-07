from django.db.models import Avg
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from src.api.v1.filters.network_node_filters import NetworkNodeFilter
from src.api.v1.permissions.is_active_employee import IsActiveEmployee
from src.api.v1.serializers.network_node_create import \
    NetworkNodeCreateSerializer
from src.api.v1.serializers.network_node_detail import \
    NetworkNodeDetailSerializer
from src.api.v1.serializers.network_node_list import NetworkNodeListSerializer
from src.api.v1.serializers.network_node_update import \
    NetworkNodeUpdateSerializer
from src.infra.database.models.network_node import NetworkNode


class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.select_related('supplier').prefetch_related(
        'products')
    filterset_class = NetworkNodeFilter
    permission_classes = (IsActiveEmployee, IsAuthenticated)

    def get_serializer_class(self):
        if self.action == 'list':
            return NetworkNodeListSerializer
        elif self.action == 'create':
            return NetworkNodeCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return NetworkNodeUpdateSerializer
        return NetworkNodeDetailSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        output_serializer = NetworkNodeDetailSerializer(serializer.instance)
        headers = self.get_success_headers(output_serializer.data)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED,
                        headers=headers)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data,
                                         partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        output_serializer = NetworkNodeDetailSerializer(serializer.instance)
        return Response(output_serializer.data)

    @action(detail=False, methods=['get'], url_path='high-debt')
    def high_debt(self, request):
        avg_debt = NetworkNode.objects.aggregate(avg_debt=Avg('debt'))[
                       'avg_debt'] or 0
        queryset = NetworkNode.objects.filter(debt__gt=avg_debt)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = NetworkNodeListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = NetworkNodeListSerializer(queryset, many=True)
        return Response(serializer.data)
