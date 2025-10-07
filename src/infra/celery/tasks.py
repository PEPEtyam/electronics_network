from celery import shared_task
from decimal import Decimal
import random

from django.apps import apps


@shared_task(bind=True)
def increase_debt_task(self):
    try:
        NetworkNodeRepository = apps.get_model('network',
                                               'NetworkNodeRepository')
        DebtService = apps.get_model('network', 'DebtService')

        repository = NetworkNodeRepository()
        debt_service = DebtService(repository)

        amount = Decimal(str(random.uniform(5, 500))).quantize(Decimal('0.01'))
        debt_service.increase_all_debts(amount)

        return f"Debt increased by {amount} - task {self.request.id}"

    except Exception as e:
        self.retry(exc=e, countdown=60)


@shared_task(bind=True)
def decrease_debt_task(self):
    try:
        NetworkNodeRepository = apps.get_model('network',
                                               'NetworkNodeRepository')
        DebtService = apps.get_model('network', 'DebtService')

        repository = NetworkNodeRepository()
        debt_service = DebtService(repository)

        amount = Decimal(str(random.uniform(100, 10000))).quantize(
            Decimal('0.01'))
        debt_service.decrease_all_debts(amount)

        return f"Debt decreased by {amount} - task {self.request.id}"

    except Exception as e:
        self.retry(exc=e, countdown=60)


@shared_task(bind=True)
def clear_debt_async_task(self, node_ids: list[int]):
    try:
        NetworkNodeRepository = apps.get_model('network',
                                               'NetworkNodeRepository')
        DebtService = apps.get_model('network', 'DebtService')

        repository = NetworkNodeRepository()
        debt_service = DebtService(repository)

        debt_service.clear_debt_bulk(node_ids)

        return f"Debt cleared for {len(node_ids)} nodes - task {self.request.id}"

    except Exception as e:
        self.retry(exc=e, countdown=60)