from django.contrib import admin, messages
from django.utils.html import format_html
from rest_framework.reverse import reverse

from src.infra.database.models.network_node import NetworkNode
from src.infra.database.repositories.network_node import NetworkNodeRepository
from src.network.domain.services.debt_service import DebtService


@admin.action(description='Clear debt for selected nodes')
def clear_debt_action(modeladmin, request, queryset):
    node_ids = list(queryset.values_list('id', flat=True))
    repository = NetworkNodeRepository()
    debt_service = DebtService(repository)

    if not node_ids:
        modeladmin.message_user(request, "Not a single object has been chosen", messages.WARNING)
        return

    try:
        if debt_service.should_execute_async(node_ids):
            from src.infra.celery.tasks import clear_debt_async_task
            clear_debt_async_task.delay(node_ids)
            modeladmin.message_user(
                request,
                f"Asynchronous debt cleaning for {len(node_ids)} objects has been launched."
                f"The operation is performed in the background.",
                messages.SUCCESS,
            )
        else:
            debt_service.clear_debt_bulk(node_ids)
            modeladmin.message_user(
                request,
                f"The debt is cleaned for {len(node_ids)} objects",
                messages.SUCCESS,
            )
    except Exception as e:
        modeladmin.message_user(
            request,
            f"Error when cleaning debt: {str(e)}",
            messages.ERROR,
        )


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'hierarchy_level',
        'city',
        'country',
        'supplier_link',
        'debt',
        'created_at'
    ]

    list_filter = ['city', 'country', 'hierarchy_level']

    search_fields = ['name', 'email', 'city', 'country']

    filter_horizontal = ['products', 'employees']

    readonly_fields = ['hierarchy_level', 'created_at', 'updated_at']

    actions = [clear_debt_action]

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'email')
        }),
        ('Address', {
            'fields': ('country', 'city', 'street', 'house_number')
        }),
        ('Hierarchy', {
            'fields': ('supplier', 'hierarchy_level')
        }),
        ('Financial', {
            'fields': ('debt',)
        }),
        ('Relations', {
            'fields': ('products', 'employees')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def supplier_link(self, obj):
        if obj.supplier:
            url = reverse('admin:network_networknode_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "—"

    supplier_link.short_description = 'Supplier'