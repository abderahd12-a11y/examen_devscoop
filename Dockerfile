FROM python:3.11-slim

RUN useradd -m appuser

WORKDIR /app

COPY app.py .
COPY templates ./templates

RUN pip install --no-cache-dir flask

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
