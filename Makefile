.PHONY: install migrate run test test-unit test-integration test-functional coverage lint format docker-build docker-up docker-down shell superuser clean help

help:
	@echo "Reddit Clone Admin - Makefile Commands"
	@echo "========================================"
	@echo "install          - Install dependencies with Poetry"
	@echo "migrate          - Run database migrations"
	@echo "makemigrations   - Create new migrations"
	@echo "run              - Start development server"
	@echo "test             - Run all tests"
	@echo "test-unit        - Run unit tests only"
	@echo "test-integration - Run integration tests only"
	@echo "test-functional  - Run functional tests only"
	@echo "coverage         - Generate coverage report"
	@echo "lint             - Run code quality checks"
	@echo "format           - Format code with black and isort"
	@echo "docker-build     - Build Docker image"
	@echo "docker-up        - Start Docker Compose services"
	@echo "docker-down      - Stop Docker Compose services"
	@echo "docker-logs      - View Docker logs"
	@echo "shell            - Open Django shell"
	@echo "superuser        - Create superuser"
	@echo "clean            - Clean temporary files"

install:
	poetry install

migrate:
	poetry run python manage.py migrate

makemigrations:
	poetry run python manage.py makemigrations

run:
	poetry run python manage.py runserver

test:
	poetry run pytest

test-unit:
	poetry run pytest tests/unit/

test-integration:
	poetry run pytest tests/integration/

test-functional:
	poetry run pytest tests/functional/

coverage:
	poetry run pytest --cov=apps --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	poetry run flake8 apps/ config/
	poetry run mypy apps/ config/
	poetry run isort --check-only apps/ config/
	poetry run black --check apps/ config/

format:
	poetry run isort apps/ config/ tests/
	poetry run black apps/ config/ tests/

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d
	@echo "Services started. Run 'make docker-logs' to view logs"

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

docker-migrate:
	docker-compose exec web python manage.py migrate

docker-makemigrations:
	docker-compose exec web python manage.py makemigrations

docker-shell:
	docker-compose exec web python manage.py shell

docker-superuser:
	docker-compose exec web python manage.py createsuperuser

shell:
	poetry run python manage.py shell

superuser:
	poetry run python manage.py createsuperuser

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete
	@echo "Cleaned temporary files"

# Docker test target
docker-test:
	docker-compose run --rm web poetry run pytest

# List all makefile commands
list-commands:
	@grep -E '^[a-zA-Z_-]+:' Makefile | cut -d: -f1
