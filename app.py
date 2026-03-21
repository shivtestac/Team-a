from flask import Flask, jsonify, request
import logging
from opentelemetry import metrics
from opentelemetry import trace
from opentelemetry.trace.status import Status, StatusCode

# Initialize OTel Meter and Tracer
meter = metrics.get_meter("opentelemetry.instrumentation.custom")
fib_counter = meter.create_counter(
    "fibonacci.invocations", 
    unit="1", 
    description="Measures the number of times the fibonacci method is invoked."
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

@app.route("/")
def health():
    return "Hello Shiv, from Team A! App is healthy."

@app.route("/fibonacci")
@trace.get_tracer("opentelemetry.instrumentation.custom").start_as_current_span("/fibonacci")
def fibonacci():
    n_param = request.args.get("n")
    
    if not n_param:
        return jsonify({"error": "Please provide ?n=XX"}), 400
        
    x = int(n_param)
    error_message = "n must be 1 <= n <= 90."
    trace.get_current_span().set_attribute("fibonacci.n", x)
    
    try:
        assert 1 <= x <= 90
        array = [0, 1]
        for n in range(2, x + 1):
            array.append(array[n - 1] + array[n - 2])

        result = array[x]
        trace.get_current_span().set_attribute("fibonacci.result", result)
        fib_counter.add(1, {"fibonacci.valid.n": "true"})
        
        logger.info(f"Compute fibonacci({x}) = {result}")
        return jsonify(n=x, result=result)

    except AssertionError:
        span = trace.get_current_span()
        span.record_exception(Exception(error_message))
        span.set_status(Status(StatusCode.ERROR, error_message))
        
        fib_counter.add(1, {"fibonacci.valid.n": "false"})
        logger.error(f"Failed to compute fibonacci({x})")
        return jsonify({"message": error_message}), 400

if __name__ == '__main__':
    # Using port 5000 to match your K8s service expectations
    app.run(host='0.0.0.0', port=5000)
