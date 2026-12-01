# Stage 1: Build
FROM python:3.13-slim-bookworm AS builder

# Pin uv version
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /bin/uv

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

WORKDIR /app

# Install dependencies
COPY pyproject.toml uv.lock ./
RUN uv sync --no-dev --locked

# Stage 2: Runtime
FROM python:3.13-slim-bookworm

# Create non-root user
RUN apt-get update && apt-get install -y --no-install-recommends wget && rm -rf /var/lib/apt/lists/*
RUN groupadd -r appgroup -g 1001 && useradd -r -u 1001 -g appgroup appuser

WORKDIR /app

# Copy virtual environment and application code
COPY --from=builder --chown=appuser:appgroup /app/.venv /app/.venv
COPY --chown=appuser:appgroup . .

# Fix permissions
RUN chmod +x ./entrypoint.sh

# Switch to non-root user
USER appuser

ENV PYTHON_ENV=production
ENV PORT=5000

EXPOSE 5000

ENTRYPOINT ["./entrypoint.sh"]
CMD [".venv/bin/gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:create_app()"]
