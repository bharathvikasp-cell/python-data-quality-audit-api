.PHONY: install dev test docker-build docker-run

install:
	python3 -m pip install -r requirements.txt

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest

docker-build:
	docker build -t python-data-quality-audit-api .

docker-run:
	docker run --env-file .env.example -p 8000:8000 python-data-quality-audit-api
