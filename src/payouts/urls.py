from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import PayoutViewSet

app_name = 'payouts'

# Создаем роутер
router = DefaultRouter()

router.register(r'payouts', PayoutViewSet, basename='payout')

urlpatterns = [
    # Подключаем все сгенерированные роутером пути
    path('', include(router.urls)),
]
