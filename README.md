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

For Docker-based local development with hot reload:

```bash
make run-docker
```

The Docker Compose file is local-only. Its app service bind-mounts the project
into `/app` and runs Django's development server, so template and Python changes
reload without rebuilding the image. The container's Linux virtual environment
is kept in a separate named volume at `/app/.venv`.

Local settings default to SQLite and an unsafe development-only secret key so a
fresh checkout can boot. `.compose.local.env` is versioned because it is only for
local Docker Compose, and `.tests.env.example` is only a test-settings sample.
Set `SECRET_KEY`, `DATABASE_URL`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS`
explicitly in real environments.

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

The Docker image defaults to collecting static files and starting Gunicorn with
`gunicorn.conf.py`. Run it behind a buffering reverse proxy and serve
`STATIC_ROOT` (`/app/staticfiles`) with your platform, CDN, WhiteNoise, or web
server of choice. Do not use `docker-compose.yaml` for production.
