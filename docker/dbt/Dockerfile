FROM python:3.11-slim

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir dbt-core==1.7.0 dbt-duckdb==1.7.0

WORKDIR /app

CMD ["dbt", "--help"]

