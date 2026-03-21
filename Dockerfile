FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt
# Install the auto-instrumentation components
RUN opentelemetry-bootstrap -a install

COPY . .

# Use the opentelemetry wrapper to start the app
CMD ["opentelemetry-instrument", "--traces_exporter", "otlp", "--logs_exporter", "otlp", "python", "app.py"]
