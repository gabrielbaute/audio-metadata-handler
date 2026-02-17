# --- Etapa 1: Builder ---
FROM ghcr.io/astral-sh/uv:latest AS uv_setup
FROM python:3.14-slim AS builder

# Copiamos uv desde su imagen oficial
COPY --from=uv_setup /uv /usr/bin/uv

WORKDIR /app

# Variable para que uv no cree venv dentro del contenedor (instala en el system python)
ENV UV_SYSTEM_PYTHON=1
# Evitamos que uv descargue versiones de python, usamos la de la imagen base
ENV UV_PYTHON_DOWNLOADS=never 

# Copiamos archivos de dependencias primero para aprovechar la caché de capas
COPY pyproject.toml uv.lock .python-version ./

# Instalamos dependencias (sin el código aún)
RUN uv sync --frozen --no-dev --no-install-project

# --- Etapa 2: Runtime ---
FROM python:3.14-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Configuración de usuario no-root (User ID 1000 para compatibilidad con host)
RUN groupadd -g 1000 appgroup && \
    useradd -u 1000 -g appgroup -m -s /bin/bash appuser

# Copiamos las dependencias instaladas en el sitio de paquetes de Python
COPY --from=builder /usr/local/lib/python3.14/site-packages /usr/local/lib/python3.14/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copiamos el código y el .env
COPY ./app ./app
COPY .env .env

# Permisos para logs
RUN mkdir -p logs && chown -R appuser:appgroup /app

USER appuser
EXPOSE 8000

# Usamos el ejecutable de uvicorn directamente
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]