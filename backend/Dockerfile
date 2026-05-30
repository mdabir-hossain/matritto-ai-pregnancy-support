FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd --create-home --shell /usr/sbin/nologin matritto

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./alembic.ini

RUN mkdir -p /data /app/exports \
    && chown -R matritto:matritto /app /data

ENV DATABASE_URL=sqlite:////data/matritto.db
ENV RAG_RETRIEVAL_STRATEGY=hybrid
ENV CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
ENV LOCAL_EXPORTS_DIR=/app/exports

USER matritto

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
