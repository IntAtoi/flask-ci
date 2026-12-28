# Flask REST API з CI

REST API для товарів (Flask, Basic Auth). GitHub Actions запускає тести,
перевіряє покриття (не менше 90%) і публікує Docker-образ у GHCR.

## Локальний запуск
    pip install -r requirements-dev.txt
    pytest --cov --cov-report=term-missing
    flask --app app run
