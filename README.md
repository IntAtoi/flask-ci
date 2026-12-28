# Flask REST API з CI

REST API для товарів. GitHub Actions запускає тести,
перевіряє покриття і публікує Docker-образ у GHCR.

## Локальний запуск
    pip install -r requirements-dev.txt
    python -m pytest --cov --cov-report=term-missing
    python -m flask --app app run

## Звіт

[Репозиторій](https://github.com/IntAtoi/flask-ci) · [Docker-образ у GHCR](https://github.com/users/IntAtoi/packages/container/package/flask-ci) · [Збирання версії 1.0.0](https://github.com/IntAtoi/flask-ci/actions/runs/52334920103)

| Запуск GitHub Actions | Результат |
|---|---|
| [Успішний запуск у main](https://github.com/IntAtoi/flask-ci/actions/runs/52334406637) | Тести та перевірка покриття пройшли. Образ зібрано й опубліковано. |
| [Недостатнє покриття](https://github.com/IntAtoi/flask-ci/actions/runs/52332459009) | Тести пройшли, але покриття нижче 90%. Конвеєр зупинився на Check coverage. |
| [Помилка тесту](https://github.com/IntAtoi/flask-ci/actions/runs/52333628844) | Крок Run unit tests завершився помилкою. Збирання образу пропущено. |

## Запуск опублікованого образу

```sh
docker pull ghcr.io/intatoi/flask-ci:1.0.0
docker run --rm -p 127.0.0.1:8000:8000 ghcr.io/intatoi/flask-ci:1.0.0
```

[Каталог товарів](http://127.0.0.1:8000/items)
