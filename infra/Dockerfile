# Используем Python 3.13
FROM python:3.13-slim-bookworm as builder

# Копируем uv из официального образа
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Настраиваем переменные окружения для Python
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    # Добавляем src в Python path, чтобы видеть модули
    PYTHONPATH=/app/src

WORKDIR /app

# 1. Сначала копируем только файлы зависимостей (для кэширования слоев)
# Обратите внимание: путь ./ означает /app внутри контейнера
COPY pyproject.toml uv.lock ./

# 2. Устанавливаем зависимости в системный Python внутри контейнера
# Флаг --system позволяет не создавать venv, что удобнее для контейнеров
RUN uv pip install --system --no-cache -r pyproject.toml

# 3. Копируем исходный код
COPY src/ ./src/

# Создаем пользователя для безопасности
RUN adduser --disabled-password --gecos '' appuser
USER appuser

# Команда по умолчанию (будет переопределена в compose, но полезна для отладки)
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
