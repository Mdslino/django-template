FROM python:3.14-slim

ARG ENVIRONMENT=production

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    ENVIRONMENT=$ENVIRONMENT \
    PIP_NO_CACHE_DIR=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH="/app/"

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    make \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip setuptools wheel

COPY --from=ghcr.io/astral-sh/uv:0.11.15 /uv /uvx /bin/

COPY uv.lock pyproject.toml .python-version ./

RUN if [ "$ENVIRONMENT" = "production" ]; then \
    uv sync --frozen --no-dev --no-install-project; \
    else \
    uv sync --frozen --all-extras; \
    fi

COPY . .

RUN groupadd --system app \
    && useradd --system --gid app --home-dir /app app \
    && mkdir -p /app/staticfiles \
    && chown -R app:app /app

USER app

EXPOSE 8000

CMD ["sh", "-c", "python manage.py collectstatic --noinput && gunicorn core.wsgi:application --config gunicorn.conf.py"]
