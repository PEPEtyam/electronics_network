from django.apps import AppConfig


class NetworkConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "src.network.infra"
    label = "infra"
    verbose_name = "Network Management"
