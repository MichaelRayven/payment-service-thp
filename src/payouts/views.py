from django.db import transaction
from rest_framework.serializers import ModelSerializer
from rest_framework.viewsets import ModelViewSet

from .models import Payout
from .serializers import PayoutSerializer
from .tasks import process_payout_task


class PayoutViewSet(ModelViewSet):
    queryset = Payout.objects.all()
    serializer_class = PayoutSerializer

    def perform_create(self, serializer: ModelSerializer):
        # Создаем заявку в транзакции
        instance = serializer.save()
        
        # Планируем задачу только после успешного коммита транзакции
        transaction.on_commit(lambda: process_payout_task.delay(instance.id))
