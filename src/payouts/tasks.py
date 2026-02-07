import logging
import time

from celery import shared_task
from django.db import transaction

from .models import Payout

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3)
def process_payout_task(self, payout_id):
    logger.info(f"Начало обработки выплаты {payout_id}")
    
    try:
        with transaction.atomic():
            # Блокируем строку в БД, чтобы никто другой не мог изменить статус
            payout = Payout.objects.select_for_update().get(id=payout_id)
            
            if payout.status != Payout.Status.PENDING:
                logger.warning(f"Выплата {payout_id} уже не в статусе PENDING")
                return

            payout.status = Payout.Status.PROCESSING
            payout.save(update_fields=['status', 'updated_at'])

        # Имитация обращения к внешнему API
        time.sleep(5) 
        
        # Финализация
        with transaction.atomic():
            payout = Payout.objects.select_for_update().get(id=payout_id)
            payout.status = Payout.Status.COMPLETED
            payout.save(update_fields=['status', 'updated_at'])
            
        logger.info(f"Выплата {payout_id} успешно завершена")

    except Payout.DoesNotExist:
        logger.error(f"Выплата {payout_id} не найдена")
    except Exception as e:
        logger.error(f"Ошибка при обработке {payout_id}: {e}")
        # Логика отката транзакции или retry
        with transaction.atomic():
             payout = Payout.objects.select_for_update().get(id=payout_id)
             payout.status = Payout.Status.FAILED
             payout.save(update_fields=['status'])
