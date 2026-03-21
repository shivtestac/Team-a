FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install auto instrumentation
RUN opentelemetry-bootstrap -a install

COPY . .

CMD ["opentelemetry-instrument", \
     "--traces_exporter", "otlp", \
     "--logs_exporter", "otlp", \
     "python", "app.py"]
