# ЛР1 — Контейнерні мережі. Мережева модель Docker

Топологія «proxy (nginx) => app (Flask + gunicorn) => db (Redis)».
Назовні опубліковано лише порт проксі `8080 => 80`.

## Структура

```
app/
  app.py             # Flask-сервіс: на кожний запит INCR лічильника в Redis; /health — PING БД
  requirements.txt   # flask, redis, gunicorn (версії зафіксовано)
  Dockerfile         # python:3.12-alpine, непривілейований користувач, gunicorn :8000
nginx/
  nginx.conf         # reverse proxy -> http://app:8000, resolver 127.0.0.11 (Docker DNS)
docker-compose.yml            # основне завдання: мережа lab1-net 172.28.0.0/24
docker-compose.segmented.yml  # додаткове: frontend/backend, 2 репліки app, healthcheck
docker-compose.fail-db.yml    # override: навмисно зламаний healthcheck БД (демо depends_on)
scripts/cli-up.sh             # пп. 3–4 через Docker CLI
scripts/cli-down.sh           # прибирання CLI-ресурсів
```

## Запуск

```bash
# основне завдання
docker compose up -d --build
curl -s localhost:8080/

# додаткове завдання
docker compose down
docker compose -f docker-compose.segmented.yml up -d --build
docker compose -f docker-compose.segmented.yml ps

# демонстрація depends_on: service_healthy
docker compose -f docker-compose.segmented.yml -f docker-compose.fail-db.yml up -d
```
