from unittest.mock import patch

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITransactionTestCase

from payouts.models import Payout


class PayoutIntegrationTest(APITransactionTestCase):
    def setUp(self):
        self.url = reverse('payouts:payout-list')
        self.valid_payload = {
            "amount": "100.00",
            "currency": "USD",
            "recipient_details": {"account": "123456"}
        }

    @patch('config.celery.app.send_task') 
    def test_create_payout_triggers_celery(self, mock_send_task):
        response = self.client.post(self.url, self.valid_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        payout = Payout.objects.first()
        self.assertIsNotNone(payout)
        self.assertEqual(payout.status, Payout.Status.PENDING) # pyright: ignore[reportOptionalMemberAccess]

        mock_send_task.assert_called_once_with(
            'payouts.tasks.process_payout_task',
            args=[payout.id] # pyright: ignore[reportOptionalMemberAccess]
        )

    def test_validation_error(self):
        """Проверка валидации отрицательной суммы"""
        payload = self.valid_payload.copy()
        payload['amount'] = "-50.00"

        response = self.client.post(self.url, payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        # Убеждаемся, что в базу ничего не записалось
        self.assertEqual(Payout.objects.count(), 0)
