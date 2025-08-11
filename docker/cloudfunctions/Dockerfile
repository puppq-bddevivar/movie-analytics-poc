FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

CMD ["functions-framework", "--target=load_to_duckdb", "--debug"]
