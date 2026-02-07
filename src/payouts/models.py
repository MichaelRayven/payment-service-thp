import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _


class Payout(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", _("Pending")
        PROCESSING = "PROCESSING", _("Processing")
        COMPLETED = "COMPLETED", _("Completed")
        FAILED = "FAILED", _("Failed")
        CANCELED = "CANCELED", _("Canceled")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    amount = models.DecimalField(max_digits=12, decimal_places=2, help_text="Сумма выплаты")
    currency = models.CharField(max_length=3, default="USD")

    recipient_details = models.JSONField(help_text="Реквизиты: номер карты, счета и т.д.")

    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True
    )

    description = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Заявка на выплату"
        verbose_name_plural = "Заявки на выплату"

    def __str__(self):
        return f"{self.id} - {self.amount} {self.currency} ({self.status})"
