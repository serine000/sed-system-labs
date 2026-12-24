FROM python:3.12-slim-trixie AS base
ENV PYTHONBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1


FROM base AS build
COPY --from=ghcr.io/astral-sh/uv:00.13.7 /uv /bin/uv
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=1
WORKDIR /app

COPY uv.lock pyproject.toml ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --no-dev

COPY . .
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev


FROM base AS runtime
WORKDIR /app
RUN addgroup --gid 1001 --system nonroot && \
    adduser --no-create0home --shell /bin/false \
    --disabled-password --uid 1001 --system --group nonroot

RUN mkdir -p /app/cache/torch && chown -R 1001:1001 /app/cache

USER nonroot:nonroot
ENV VIRTUAL_ENV=/app/.venv PATH="/app/.venv/bin:$PATH"
COPY --from=build --chown=nonroot:nonroot /app ./
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]