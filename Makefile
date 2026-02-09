.PHONY: run test migrate makemigrations shell

# Запуск всего стека
run:
	cd infra && docker compose --env-file ../.env up --build

# Остановка
stop:
	cd infra && docker compose down

# Запуск тестов (в отдельном контейнере)
test:
	cd infra && docker compose --env-file ../.env run --rm web python src/manage.py test src/

# Генерация миграций
makemigrations:
	cd infra && docker compose --env-file ../.env run --rm web python src/manage.py makemigrations

# Создание суперпользователя
superuser:
	cd infra && docker compose --env-file ../.env run --rm web python src/manage.py createsuperuser
