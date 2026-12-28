# Flask REST API з CI

REST API для товарів. GitHub Actions запускає тести,
перевіряє покриття і публікує Docker-образ у GHCR.

## Локальний запуск
    pip install -r requirements-dev.txt
    pytest --cov --cov-report=term-missing
    flask --app app run
