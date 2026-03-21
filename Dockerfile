FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# This installs the necessary instrumentation libraries
RUN opentelemetry-bootstrap -a install

COPY . .

# Environment variables in K8s will handle the configuration
CMD ["opentelemetry-instrument", "python", "app.py"]
