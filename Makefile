.PHONY: run test migrate makemigrations shell

# Запуск всего стека
run:
	cd infra && docker compose up --build

# Остановка
stop:
	cd infra && docker compose down

# Запуск тестов (в отдельном контейнере)
test:
	cd infra && docker compose run --rm web python src/manage.py test src/

# Генерация миграций
makemigrations:
	docker-compose run --rm web python manage.py makemigrations

# Создание суперпользователя
superuser:
	docker-compose run --rm web python manage.py createsuperuser

# Очистка
clean:
	docker-compose down -v
	find . -type d -name "__pycache__" -exec rm -r {} +
