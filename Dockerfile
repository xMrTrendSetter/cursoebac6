FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    POETRY_NO_INTERACTION=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:/opt/poetry/bin:$PATH"

# Poetry e dependências da aplicação ficam em ambientes separados do código.
RUN python -m venv /opt/poetry \
    && /opt/poetry/bin/pip install poetry==2.4.1 \
    && python -m venv /opt/venv

WORKDIR /app

# Reaproveita o cache das dependências quando só o código é alterado.
COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root --no-ansi

COPY main.py catalogo.py pokedex.py ./

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
