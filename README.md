# Payout Service (Test Task)

Микросервис для управления выплатами с асинхронной обработкой транзакций.
Реализован на **Python 3.13 + Django 5 + DRF**.

## 📋 Особенности реализации
- **Архитектура:** Чистый Django (Model-View-Serializer), бизнес-логика обработки вынесена в Celery tasks.
- **Надежность:**
  - `Decimal` для финансовых вычислений.
  - Блокировки `select_for_update`.
  - Транзакционная целостность (`transaction.atomic`, `on_commit`).
- **Инфраструктура:** Полная докеризация (Web, Worker, DB, Redis с персистентностью).

---

## 🚀 Инструкция по запуску

### Предварительные требования
- Docker & Docker Compose
- Make

### 1. Установка и запуск (Local)

1. **Клонирование и настройка env:**
   ```bash
   git clone <url>
   cd payout_service
   cp .env.example .env
   ```

2. **Запуск через Make (рекомендуется):**
    ```bash
    make run
    ```

    Команда поднимет контейнеры, применит миграции и запустит сервис.

3. **Доступ к сервисам:**
    - API: http://localhost:8000/api/payouts/
    - Swagger Docs: http://localhost:8000/api/docs/

4. **Запуск тестов**
    ```bash
    make test
    ```

Для Production среды (VPS):

- Подготовка сервера:
    - Установить Docker Engine, Docker Compose plugin.
    - Настроить Firewall (открыть только 80/443).
    - git clone репозитория.

- Конфигурация:
    - Переменные окружения (DB_PASSWORD, REDIS_PASSWORD, SECRET_KEY) прокидываются не через файл .env, а через CI/CD (GitLab Variables / GitHub Secrets) или Secrets Manager.

- Запуск сервисов:
    - Web: Gunicorn за Nginx. Nginx терминачит SSL (Let's Encrypt) и проксирует запросы на Gunicorn.
    - Worker: Запускается как отдельный контейнер с флагом --concurrency в зависимости от ядер CPU.
    - БД/Брокер: В реальном проде лучше использовать Managed решения (AWS RDS / ElastiCache) для надежности и бэкапов. Если self-hosted — обязательно настроить Volume backups.

- CI/CD пайплайн:
    - Commit -> Run Tests -> Build Docker Image -> Push to Registry -> SSH to Server -> docker compose pull && docker compose up -d.

🔧 Команды Makefile

- make run - Запуск проекта.
- make stop - Остановка контейнеров.
- make test - Запуск тестов.
- make makemigrations - Создание миграций (если изменили модели).
