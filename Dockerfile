FROM python:3.12-slim AS builder

ENV UV_CACHE_DIR=/root/.cache/uv \
    UV_LINK_MODE=copy

COPY --from=ghcr.io/astral-sh/uv:0.6.3 /uv /uvx /bin/

WORKDIR /app

RUN --mount=type=cache,target=$UV_CACHE_DIR \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project --no-editable

ADD . /app

RUN --mount=type=cache,target=$UV_CACHE_DIR \
    uv sync --frozen --no-editable

FROM python:3.12-slim AS runtime

ENV VIRTUAL_ENV=/app/.venv \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/src

WORKDIR /src

COPY --from=builder --chown=app:app ${VIRTUAL_ENV} ${VIRTUAL_ENV}

COPY src ./src