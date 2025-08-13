#!/usr/bin/env sh
set -e

host="${DB_HOST:-postgres}"
port="${DB_PORT:-5432}"

# wait for postgres
until nc -z "$host" "$port"; do
  echo "Waiting for Postgres at $host:$port..."
  sleep 1
done

python manage.py makemigrations
python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec gunicorn docker_django.wsgi:application --bind 0.0.0.0:${APP_PORT:-8080} --workers 3

