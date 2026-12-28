# Flask REST API з CI

REST API для товарів. GitHub Actions запускає тести,
перевіряє покриття і публікує Docker-образ у GHCR.

## Локальний запуск
    pip install -r requirements-dev.txt
    python -m pytest --cov --cov-report=term-missing
    python -m flask --app app run
