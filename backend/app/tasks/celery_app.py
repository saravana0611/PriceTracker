from celery import Celery
from app.config import settings

celery_app = Celery(
    "pricetracker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    beat_schedule={
        'check-prices-every-30-minutes': {
            'task': 'app.tasks.price_checker.check_all_products',
            'schedule': 30.0 * 60.0,  # Every 30 minutes
        },
    },
)


