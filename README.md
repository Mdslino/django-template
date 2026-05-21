# Django Template

This is a Django 5 template for starting a production-minded project with:

- split local/test/production settings
- environment-driven configuration
- django-allauth email login and optional Google OAuth
- Django REST Framework defaults
- structured logging with structlog
- Docker, Gunicorn, and health-check support

## Local Development

```bash
uv sync
uv run manage.py migrate
uv run manage.py runserver
```

For Docker-based development with hot reload:

```bash
make run-docker
```

The Docker Compose app service bind-mounts the project into `/app` and runs
Django's development server, so template and Python changes reload without
rebuilding the image. The container's Linux virtual environment is kept in a
separate named volume at `/app/.venv`.

Local settings default to SQLite and an unsafe development-only secret key so a
fresh checkout can boot. Set `SECRET_KEY`, `DATABASE_URL`, `ALLOWED_HOSTS`, and
`CSRF_TRUSTED_ORIGINS` in real environments.

## Checks

```bash
make pipeline
```

Or run the stages individually:

```bash
uv run manage.py check
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run ty check
```

## Production

Use `core.settings.production` with a long random `SECRET_KEY`, explicit
`ALLOWED_HOSTS`, and HTTPS. Google OAuth is enabled only when both
`GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET` are present.
