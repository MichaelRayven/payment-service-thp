from django.db import transaction
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.serializers import ModelSerializer
from rest_framework.viewsets import ModelViewSet

from config.celery import app as celery_app

from .models import Payout
from .serializers import PayoutSerializer


@extend_schema_view(
    list=extend_schema(summary="Получить список всех выплат"),
    create=extend_schema(summary="Создать новую заявку на выплату"),
    retrieve=extend_schema(summary="Детали конкретной выплаты"),
)
class PayoutViewSet(ModelViewSet):
    queryset = Payout.objects.all()
    serializer_class = PayoutSerializer

    def perform_create(self, serializer: ModelSerializer):
        # Создаем заявку в транзакции
        instance = serializer.save()

        # Планируем задачу только после успешного коммита транзакции
        transaction.on_commit(
            lambda: celery_app.send_task("payouts.tasks.process_payout_task", args=[instance.id])
        )
