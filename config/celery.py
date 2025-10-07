from __future__ import absolute_import, unicode_literals

import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")

app.conf.update(
    broker_connection_retry_on_startup=True,
)

app.conf.beat_schedule = {
    "increase-debt-every-3-hours": {
        "task": "src.infra.celery.tasks.increase_debt_task",
        "schedule": crontab(minute=0, hour="*/3"),
        "args": (),
    },
    "decrease-debt-daily": {
        "task": "src.infra.celery.tasks.decrease_debt_task",
        "schedule": crontab(minute=30, hour=6),
        "args": (),
    },
}

app.conf.timezone = "UTC"

app.autodiscover_tasks()
