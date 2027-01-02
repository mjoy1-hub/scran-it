FROM python:3.13-slim

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_NO_CACHE=1

# Libraries change rarely, so they get their own layer before our code.
COPY pyproject.toml uv.lock ./
RUN --mount=from=ghcr.io/astral-sh/uv:0.14.0,source=/uv,target=/bin/uv \
    uv sync --locked --no-dev

COPY app ./app

# Last, because it changes on every commit and would undo the caching above.
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION

USER nobody
EXPOSE 8000
CMD ["/app/.venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
