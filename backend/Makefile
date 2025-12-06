.PHONY: up down logs build shell test clean help

help:
	@echo "Available commands:"
	@echo "  make up      - Start services in detached mode"
	@echo "  make down    - Stop services"
	@echo "  make logs    - View logs"
	@echo "  make build   - Build services"
	@echo "  make shell   - Open shell in backend container"
	@echo "  make test        - Run tests in Docker"
	@echo "  make test-local  - Run tests locally (requires venv)"
	@echo "  make clean   - Remove containers and volumes"

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

build:
	docker-compose build

shell:
	docker-compose exec backend /bin/bash

test:
	docker-compose exec backend pytest

test-local:
	@echo "Running tests in local virtual environment"
	@if [ ! -d "venv" ]; then \
		echo "❌ Virtual environment not found. Run: bash setup_tests.sh"; \
		exit 1; \
	fi
	@. venv/bin/activate && pytest

db-shell:
	@docker exec -it $$(docker-compose ps -q db) psql -U echalan -d echalan

clean:
	docker-compose down -v
