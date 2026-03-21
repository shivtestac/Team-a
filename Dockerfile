# syntax=docker/dockerfile:1
ARG PYTHON_VERSION=3.10-slim
FROM python:${PYTHON_VERSION}

WORKDIR /app

# Install system dependencies if needed (for grpc/protobuf)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install the auto-instrumentation components (Flask, etc.)
RUN opentelemetry-bootstrap -a install

COPY . .

# Create a non-privileged user for security
RUN adduser --disabled-password --gecos "" appuser
USER appuser

# Use the full suite of exporters (Traces, Metrics, Logs)
# This matches your OTEL_EXPORTER_OTLP_PROTOCOL=grpc setting
CMD ["opentelemetry-instrument", \
     "--traces_exporter", "otlp", \
     "--metrics_exporter", "otlp", \
     "--logs_exporter", "otlp", \
     "python", "app.py"]
