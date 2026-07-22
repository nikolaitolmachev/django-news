#!/bin/sh
set -eu

if [ "$(id -u)" = "0" ]; then
    chown -R django:django /app/staticfiles /app/media
    exec gosu django /app/entrypoint.sh "$@"
fi

db_wait_attempts="${DB_WAIT_ATTEMPTS:-60}"

case "$db_wait_attempts" in
    ''|*[!0-9]*)
        echo "DB_WAIT_ATTEMPTS must be a positive integer." >&2
        exit 1
        ;;
esac

if [ "$db_wait_attempts" -lt 1 ]; then
    echo "DB_WAIT_ATTEMPTS must be greater than zero." >&2
    exit 1
fi

echo "🔄 Waiting for PostgreSQL at ${DB_HOST}:${DB_PORT:-5432}..."

attempt=1
while ! pg_isready \
    -h "${DB_HOST}" \
    -p "${DB_PORT:-5432}" \
    -U "${DB_USER}" \
    -d "${DB_NAME}" \
    -q
do
    if [ "$attempt" -ge "$db_wait_attempts" ]; then
        echo "❌ PostgreSQL did not become ready after ${db_wait_attempts} seconds." >&2
        exit 1
    fi

    sleep 1
    attempt=$((attempt + 1))
done

echo "✅ PostgreSQL is ready."

echo "🔄 Applying database migrations..."
python manage.py migrate --noinput

# ---- Create initial superuser ----
superuser_username="${DJANGO_SUPERUSER_USERNAME:-}"
superuser_email="${DJANGO_SUPERUSER_EMAIL:-}"
superuser_password="${DJANGO_SUPERUSER_PASSWORD:-}"

if [ -n "$superuser_username" ] \
    && [ -n "$superuser_email" ] \
    && [ -n "$superuser_password" ]; then

    echo "🔄 Checking initial superuser..."

    python manage.py ensure_admin \
        --username "$superuser_username" \
        --email "$superuser_email" \
        --password "$superuser_password"

elif [ -n "$superuser_username" ] \
    || [ -n "$superuser_email" ] \
    || [ -n "$superuser_password" ]; then

    echo "❌ Superuser configuration is incomplete." >&2
    echo "Set all three DJANGO_SUPERUSER_* variables or remove all of them." >&2
    exit 1

else
    echo "ℹ️ Initial superuser variables are not set, skipping."
fi

echo "🔄 Collecting static files..."
python manage.py collectstatic --noinput

echo "🚀 Starting Gunicorn..."

exec gunicorn config.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers "${GUNICORN_WORKERS:-4}" \
    --access-logfile - \
    --error-logfile - \
    --capture-output
