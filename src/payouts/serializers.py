from rest_framework.serializers import ModelSerializer, ValidationError

from .models import Payout


class PayoutSerializer(ModelSerializer):
    class Meta:
        model = Payout
        fields = '__all__'
        read_only_fields = ('id', 'status', 'created_at', 'updated_at')

    def validate_amount(self, value):
        if value <= 0:
            raise ValidationError("Сумма выплаты должна быть положительной.")
        return value

    def validate_currency(self, value):
        if len(value) != 3:
            raise ValidationError("Валюта должна быть в формате ISO 4217 (3 символа).")
        return value.upper()
